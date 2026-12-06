"""Monthly revenue / operating cost of each real-place store in a run, against the FY2024 financial-report levels.

    python plot_monthly_pnl.py outputs/v08_dc/run2_bigmodel_reflection --title "大模型店长 + 月末反思（run2）"

Reads financial_ledger.csv of the run and _calibration.monthly_revenue_target of the profile; writes
monthly_pnl_vs_real.png and monthly_pnl_vs_real.csv into the run directory. Static PNG: the CSV is its table view.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                       # noqa: E402
from matplotlib.lines import Line2D                   # noqa: E402
from matplotlib.patches import Patch                  # noqa: E402
from matplotlib.transforms import Bbox                # noqa: E402

# Real figures per chain (sources: docs/REAL_PLACE_DC_2025_zh.md sections 2.2 and 5; data/real_place_dc_2025/fy2024_unit_economics.md).
# margin24: FY2024 restaurant-level margin used for the cost reference line. sss25 / margin25: FY2025 chain-level results.
REAL = {
    "MCD-1": dict(brand="麦当劳", address="1916 M St NW", margin24=0.130, margin24_note="美国直营店口径，含折旧",
                  sss25=0.021, margin25=0.147, sss25_note="美国同店 +2.1%"),
    "MCD-2": dict(brand="Chipotle", address="2000 Pennsylvania Ave NW", margin24=0.267, margin24_note="",
                  sss25=-0.017, margin25=0.254, sss25_note="同店 −1.7%"),
    "MCD-3": dict(brand="Shake Shack", address="1216 18th St NW", margin24=0.214, margin24_note="",
                  sss25=0.023, margin25=0.226, sss25_note="同店 +2.3%"),
    "MCD-4": dict(brand="CAVA", address="1222 Connecticut Ave NW", margin24=0.250, margin24_note="",
                  sss25=0.040, margin25=0.244, sss25_note="同店 +4.0%"),
    "MCD-5": dict(brand="达美乐", address="2029 K St NW", margin24=0.121, margin24_note="加盟店 25–30K/周档 EBITDA",
                  sss25=0.030, margin25=None, sss25_note="美国加盟同店 +3.0%"),
}
ORDER = ["MCD-1", "MCD-2", "MCD-3", "MCD-4", "MCD-5"]

# dataviz reference palette, light surface (slots 1 and 2 validated: CVD dE 24.7, normal dE 33.6)
SURFACE, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
REVENUE, COST = "#2a78d6", "#eb6834"
LABEL_BOX = dict(boxstyle="square,pad=0.18", fc=SURFACE, ec="none", alpha=0.9)


def load_run(run_dir: Path) -> dict[str, list[dict]]:
    with open(run_dir / "financial_ledger.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out: dict[str, list[dict]] = {}
    for r in rows:
        rev, op, inv = float(r["revenue"]), float(r["operating_profit"]), float(r["investment"])
        out.setdefault(r["store_id"], []).append({
            "month": int(r["month"]), "revenue": rev, "operating_cost": rev - op, "investment": inv,
            "net_profit": float(r["net_profit"]), "price": float(r["price"]), "employees": int(r["employees"]),
            "open_from": r.get("open_from", ""), "open_to": r.get("open_to", ""), "status": r["status"]})
    for v in out.values():
        v.sort(key=lambda x: x["month"])
    return out


def load_profile(profile: Path) -> dict[str, dict]:
    p = json.loads(profile.read_text(encoding="utf-8"))
    geo = (p.get("world") or {}).get("geography") or {}
    labels = {}                                        # slot name and real label -> Chinese label
    for slot, d in (geo.get("districts") or {}).items():
        zh = d.get("label_zh") or d.get("label") or slot
        labels[slot] = zh
        labels[d.get("label", slot)] = zh
    out = {}
    for r in p["restaurants"]:
        out[r["restaurant_id"]] = {"target": float(r["_calibration"]["monthly_revenue_target"]),
                                   "district_zh": labels.get(r.get("home_district"), r.get("home_district", ""))}
    return out


def k(x: float) -> str:
    return f"{x / 1000:,.0f}k"


def line_obstacles(ax, xs, ys, pad: float = 5.0) -> list[Bbox]:
    """Small display-space boxes along a polyline (sampled every 1/20 month) so labels can avoid the drawn data."""
    boxes = []
    for i in range(len(xs) - 1):
        for j in range(20):
            t = j / 20
            x, y = xs[i] + (xs[i + 1] - xs[i]) * t, ys[i] + (ys[i + 1] - ys[i]) * t
            px, py = ax.transData.transform((x, y))
            boxes.append(Bbox([[px - pad, py - pad], [px + pad, py + pad]]))
    return boxes


def overlap_area(bb: Bbox, obstacles: list[Bbox]) -> float:
    total = 0.0
    for o in obstacles:
        w = min(bb.x1, o.x1) - max(bb.x0, o.x0)
        h = min(bb.y1, o.y1) - max(bb.y0, o.y0)
        if w > 0 and h > 0:
            total += w * h
    return total


def place_on_line(ax, renderer, y: float, text: str, obstacles: list[Bbox], months_hint: list[int]) -> Bbox:
    """Put a short label on a horizontal reference line where it covers the least data; returns the label's box."""
    axbb = ax.get_window_extent(renderer)
    best, best_score = None, None
    for step in range(0, int((len(months_hint) - 1) * 4) + 1):   # anchors over the plotted months in steps of 0.25
        m = months_hint[0] + step * 0.25
        for va in ("bottom", "top"):
            t = ax.text(m, y, text, fontsize=7.6, color=INK2, ha="center", va=va, bbox=LABEL_BOX, zorder=6)
            bb = t.get_window_extent(renderer).expanded(1.06, 1.25)
            if bb.x0 < axbb.x0 + 2 or bb.x1 > axbb.x1 - 2 or bb.y1 > axbb.y1 or bb.y0 < axbb.y0:
                t.remove()
                continue
            score = overlap_area(bb, obstacles) + 0.01 * abs(m - months_hint[-1] * 0.8)   # tie-break: towards the right
            if best_score is None or score < best_score:
                if best is not None:
                    best.remove()
                best, best_score = t, score
            else:
                t.remove()
    return best.get_window_extent(renderer)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--profile", default="profiles/dc_foggy_dupont_2025.json")
    ap.add_argument("--title", default="")
    ap.add_argument("--out", default="monthly_pnl_vs_real")
    a = ap.parse_args()
    run_dir = Path(a.run_dir)
    data, prof = load_run(run_dir), load_profile(Path(a.profile))

    plt.rcParams.update({"font.family": ["Microsoft YaHei"], "axes.unicode_minus": False,
                         "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE})
    fig, axes = plt.subplots(2, 3, figsize=(17, 9.6), dpi=150)
    axes = axes.ravel()
    months = sorted({r["month"] for rows in data.values() for r in rows})     # 1..N months of the run
    last = months[-1]
    table_rows, pending_labels = [], []

    for ax, sid in zip(axes, ORDER):
        rows, real, pr = data[sid], REAL[sid], prof[sid]
        rev = [r["revenue"] for r in rows]
        opx = [r["operating_cost"] for r in rows]
        tot = [r["operating_cost"] + r["investment"] for r in rows]
        rev24, cost24 = pr["target"], pr["target"] * (1 - real["margin24"])
        rev25 = rev24 * (1 + real["sss25"])
        cost25 = rev25 * (1 - real["margin25"]) if real["margin25"] is not None else None

        ax.axhline(rev24, color=MUTED, lw=1.3, ls=(0, (6, 4)), zorder=1)
        ax.axhline(cost24, color=MUTED, lw=1.3, ls=(0, (2, 3)), zorder=1)
        ax.fill_between(months, opx, tot, color=COST, alpha=0.18, lw=0, zorder=2)
        ax.plot(months, rev, color=REVENUE, lw=2, solid_joinstyle="round", zorder=4)
        ax.plot(months, opx, color=COST, lw=2, solid_joinstyle="round", zorder=4)
        ax.plot(months, rev, "o", color=REVENUE, ms=5.5, mec=SURFACE, mew=1.4, zorder=5)
        ax.plot(months, opx, "o", color=COST, ms=5.5, mec=SURFACE, mew=1.4, zorder=5)

        top = max(max(rev), max(tot), rev24) * 1.22
        ax.set_ylim(0, top)
        ax.set_xlim(0.6, last + 0.4)
        ax.set_xticks(months)
        ax.set_xticklabels([f"{m}月" for m in months], fontsize=8.5, color=INK2)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: "0" if v == 0 else f"{v / 1000:.0f}k"))
        ax.tick_params(axis="y", labelsize=8.5, colors=INK2, length=0)
        ax.tick_params(axis="x", length=0)
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)

        # selective direct labels: the month-12 value of each simulated series (higher one above, lower one below)
        hi, lo = (rev[-1], opx[-1]) if rev[-1] >= opx[-1] else (opx[-1], rev[-1])
        end_labels = [
            ax.annotate(k(hi), (last, hi), xytext=(5, 3), textcoords="offset points", fontsize=8.5, color=INK,
                        ha="left", va="bottom", fontweight="bold"),
            ax.annotate(k(lo), (last, lo), xytext=(5, -3), textcoords="offset points", fontsize=8.5, color=INK,
                        ha="left", va="top", fontweight="bold")]
        pending_labels.append((ax, rev24, cost24, rev, opx, tot, end_labels))

        note24 = f"，{real['margin24_note']}" if real["margin24_note"] else ""
        sub = (f"财报 FY2024：月均收入 {k(rev24)}，店级利润率 {real['margin24'] * 100:.1f}%{note24} → 月均成本 {k(cost24)}\n"
               f"2025 真实（连锁层面，{real['sss25_note']}）≈ 收入 {k(rev25)}/月")
        if cost25 is not None:
            sub += f"，成本 {k(cost25)}/月（利润率 {real['margin25'] * 100:.1f}%）"
        else:
            sub += "；2025 加盟店利润率未披露"
        ax.set_title(f"{real['brand']} · {pr['district_zh']} · {real['address']}", fontsize=11, color=INK, loc="left",
                     pad=28, fontweight="bold")
        ax.text(0, 1.015, sub, transform=ax.transAxes, fontsize=7.6, color=INK2, va="bottom", ha="left", linespacing=1.4)

        for r in rows:
            table_rows.append({"store_id": sid, "brand": real["brand"], "month": r["month"], "sim_revenue": round(r["revenue"], 2),
                               "sim_operating_cost": round(r["operating_cost"], 2), "sim_investment": round(r["investment"], 2),
                               "sim_net_profit": round(r["net_profit"], 2), "price": r["price"], "employees": r["employees"],
                               "open_from": r["open_from"], "open_to": r["open_to"],
                               "real_fy2024_monthly_revenue": round(rev24, 2), "real_fy2024_monthly_cost": round(cost24, 2),
                               "real_fy2024_margin": real["margin24"], "real_2025_chain_sss": real["sss25"],
                               "real_2025_chain_margin": real["margin25"] if real["margin25"] is not None else ""})

    # sixth slot: legend and the definition of every real figure
    ax = axes[5]
    ax.axis("off")
    handles = [Line2D([], [], color=REVENUE, lw=2, marker="o", ms=5.5, mec=SURFACE, mew=1.4, label="模拟月收入"),
               Line2D([], [], color=COST, lw=2, marker="o", ms=5.5, mec=SURFACE, mew=1.4,
                      label="模拟月经营成本（食材、包装、其他经营、占用、工资、水电）"),
               Patch(fc=COST, alpha=0.18, label="当月一次性投入（设备、装修、培训、促销、广告），叠在经营成本之上"),
               Line2D([], [], color=MUTED, lw=1.3, ls=(0, (6, 4)), label="财报 FY2024 月均收入（连锁单店均值 ÷ 12）"),
               Line2D([], [], color=MUTED, lw=1.3, ls=(0, (2, 3)), label="财报 FY2024 月均成本 = 月均收入 × (1 − 店级利润率)")]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(-0.02, 1.0), fontsize=8.6, frameon=False,
              labelcolor=INK, handlelength=2.6)
    notes = (
        "真实数字的口径\n"
        "· 月均收入：麦当劳 美国加盟店均 3,966,000 美元（2025 FDD Item 19，日历 2024）；Chipotle AUV 3,213,000（10-K）；\n"
        "  Shake Shack 76,000/周 × 52（10-K）；CAVA AUV 2,865,000（10-K）；达美乐 AWUS 26,467 × 52（2025 FDD Item 19）。\n"
        "· 店级利润率：麦当劳 13.0%（美国直营，含折旧）；Chipotle 26.7%；Shake Shack 21.4%；CAVA 25.0%；\n"
        "  达美乐 12.1%（加盟店 25–30K/周档 EBITDA）。成本 = 收入 − 店级利润，不含一次性投入。\n"
        "· 每个面板副标题的 2025 数字 = FY2024 月均 × (1 + 该连锁 2025 同店变化)，再按 2025 店级利润率得成本。\n"
        "· 以上都是连锁全国单店均值，不是这五家门店自己的账；门店账不公开。\n"
        "· 模拟按每月 30 个营业日结算；第 1 月持有基线经标定等于 FY2024 月均收入。")
    ax.text(-0.02, 0.56, notes, transform=ax.transAxes, fontsize=8.3, color=INK2, va="top", ha="left", linespacing=1.45)

    title = f"华盛顿雾谷—杜邦环岛五家真实门店 · 2025 年 1–{last} 月模拟：每月收入与经营成本，对照财报数字"
    if a.title:
        title += f"\n{a.title}"
    fig.suptitle(title, fontsize=13.5, color=INK, x=0.012, ha="left", y=0.995, fontweight="bold", linespacing=1.5)
    fig.text(0.988, 0.008, f"数据：{run_dir.as_posix()}/financial_ledger.csv；表格版 {a.out}.csv", fontsize=7.5, color=MUTED, ha="right")
    fig.tight_layout(rect=(0, 0.015, 1, 0.95), h_pad=3.6, w_pad=2.2)

    # reference-line labels go where they cover the least data; measured after the layout is final
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    for ax, rev24, cost24, rev, opx, tot, end_labels in pending_labels:
        obstacles = (line_obstacles(ax, months, rev) + line_obstacles(ax, months, opx) + line_obstacles(ax, months, tot)
                     + [t.get_window_extent(renderer).expanded(1.5, 1.8) for t in end_labels])
        placed = place_on_line(ax, renderer, rev24, f"财报 2024 月均收入 {k(rev24)}", obstacles, months)
        place_on_line(ax, renderer, cost24, f"财报 2024 月均成本 {k(cost24)}", obstacles + [placed], months)

    png = run_dir / f"{a.out}.png"
    fig.savefig(png)
    with open(run_dir / f"{a.out}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(table_rows[0].keys()))
        w.writeheader()
        w.writerows(table_rows)
    print("wrote", png, "and", run_dir / f"{a.out}.csv")


if __name__ == "__main__":
    main()
