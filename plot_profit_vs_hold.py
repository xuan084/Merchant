"""Per-store monthly net profit of a run against the same-conditions hold replay, with each month's executed action
written under the month, plus one panel for the whole area (monthly and cumulative difference).

    python plot_profit_vs_hold.py outputs/v09_dc/run4_card_high_6m [--title "..."]

Needs financial_ledger.csv, events.jsonl and hold_same_conditions_ledger.csv (from hold_same_conditions.py) in the run
directory; writes profit_vs_hold.png and profit_vs_hold.csv there. Same palette and typography as plot_monthly_pnl.py."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SURFACE, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
RUN, HOLD, GAIN, LOSS = "#2a78d6", "#898781", "#2a9d6a", "#eb6834"
NAMES = {"MCD-1": "麦当劳 · 金三角", "MCD-2": "Chipotle · 雾谷", "MCD-3": "Shake Shack · 杜邦环岛",
         "MCD-4": "CAVA · 杜邦环岛", "MCD-5": "达美乐 · 西端"}


def rows(path: Path) -> list[dict]:
    return list(csv.DictReader(open(path, encoding="utf-8")))


def hhmm(h) -> str:
    h = int(h) % 24
    return f"{h:02d}"


def window(r: dict) -> tuple[int, int]:
    return int(float(r["open_from"])) % 24, int(float(r["open_to"])) % 24


def action_label(prev: dict | None, cur: dict, effects: dict) -> str:
    """Short Chinese label of what changed this month (executed settings vs the month before)."""
    parts = []
    if prev is None or float(cur["price"]) != float(prev["price"]):
        parts.append(f"价 {float(cur['price']):g}")
    if prev is None or window(cur) != window(prev):
        parts.append(f"{hhmm(cur['open_from'])}–{hhmm(cur['open_to'])}")
    d = int(effects.get("employees_delta") or 0)
    if d:
        parts.append(f"{d:+d} 人")
    spend = float(effects.get("one_off_spend") or 0)
    if spend:
        parts.append(f"投 {spend / 10000:g} 万" if spend >= 10000 else f"投 {spend / 1000:g} 千")
    ads = (effects.get("advertising") or {}).get("spend") if isinstance(effects.get("advertising"), dict) else None
    if ads:
        parts.append(f"广告 {float(ads) / 1000:g} 千")
    if not parts:
        return "维持"
    if len(parts) <= 3:
        return "\n".join(parts)
    return "\n".join("、".join(parts[i:i + 2]) for i in range(0, len(parts), 2))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--title", default=None)
    a = ap.parse_args()
    run = Path(a.run_dir)
    led = rows(run / "financial_ledger.csv")
    hold = rows(run / "hold_same_conditions_ledger.csv")
    events = [json.loads(l) for l in (run / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    stores = [s for s in NAMES if any(r["store_id"] == s for r in led)]
    months = sorted({int(float(r["month"])) for r in led})

    def pick(table, m, s):
        return next(r for r in table if int(float(r["month"])) == m and r["store_id"] == s)

    world = json.loads((run / "initial_world.json").read_text(encoding="utf-8"))
    wstores = world["stores"] if isinstance(world.get("stores"), list) else list(world.get("stores", {}).values())
    start = {w["id"]: {"price": w["price"], "open_from": int(w.get("open_from") or 0),
                       "open_to": (int(w.get("open_from") or 0) + int(w.get("opening_hours") or 0)) % 24} for w in wstores}
    labels: dict[str, list[str]] = {s: [] for s in stores}
    for s in stores:
        prev = start.get(s)
        for m in months:
            cur = pick(led, m, s)
            ev = next(e for e in events if e["month"] == m)
            eff = ((ev["adjudication"].get("decisions") or {}).get(s) or {}).get("effects") or {}
            labels[s].append(action_label(prev, cur, eff))
            prev = cur

    out_rows = []
    plt.rcParams.update({"font.family": ["Microsoft YaHei"], "axes.unicode_minus": False,
                         "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE})
    ncols = 3 if len(months) <= 8 else 2  # a long run gets two wide columns so the action labels under the months fit
    nrows = -(-(len(stores) + 1) // ncols)
    height = 4.9 * nrows
    fig, axes = plt.subplots(nrows, ncols, figsize=(17, height), dpi=150)
    fig.subplots_adjust(left=0.05, right=0.985, top=1 - 1.37 / height, bottom=1.08 / height,
                        wspace=0.28 if ncols == 3 else 0.16, hspace=0.62)
    town_run, town_hold = [], []
    for ax, s in zip(axes.flat, stores):
        r = [float(pick(led, m, s)["net_profit"]) for m in months]
        h = [float(pick(hold, m, s)["net_profit"]) for m in months]
        for m, rv, hv, lab in zip(months, r, h, labels[s]):
            out_rows.append({"store_id": s, "month": m, "run_net_profit": round(rv, 2), "hold_net_profit": round(hv, 2),
                             "difference": round(rv - hv, 2), "action": lab})
        ax.plot(months, h, color=HOLD, lw=1.6, ls="--", marker="o", ms=3.5, label="同年景持有（五家都按兵不动）", zorder=2)
        ax.plot(months, r, color=RUN, lw=2.2, marker="o", ms=4.5, label="本轮当月净利", zorder=3)
        ax.fill_between(months, r, h, where=[x >= y for x, y in zip(r, h)], color=GAIN, alpha=0.14, interpolate=True, lw=0)
        ax.fill_between(months, r, h, where=[x < y for x, y in zip(r, h)], color=LOSS, alpha=0.16, interpolate=True, lw=0)
        total_r, total_h = sum(r), sum(h)
        ax.set_title(NAMES[s], loc="left", fontsize=11.5, fontweight="bold", color=INK, pad=14)
        ax.text(0, 1.015, f"{len(months)} 个月 {total_r:+,.0f} 对持有 {total_h:,.0f}，差 {total_r - total_h:+,.0f}", transform=ax.transAxes,
                fontsize=8.6, color=INK2, va="bottom")
        ax.set_xticks(months)
        ax.set_xticklabels([f"{m}月\n{lab}" for m, lab in zip(months, labels[s])], fontsize=7.4, color=INK2, linespacing=1.35)
        lo = min(min(r), min(h), 0)
        hi = max(max(r), max(h))
        ax.set_ylim(lo - (hi - lo) * 0.08, hi * 1.18)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1000:,.0f}k" if v else "0"))
        ax.grid(axis="y", color=GRID, lw=0.7)
        ax.tick_params(axis="y", labelsize=8.5, colors=INK2, length=0)
        ax.tick_params(axis="x", length=0)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)
        close = abs(r[-1] - h[-1]) < 0.07 * (hi * 1.18 - (lo - (hi - lo) * 0.08))
        up = 6 if r[-1] >= h[-1] else -6
        ax.annotate(f"{r[-1] / 1000:,.1f}k", (months[-1], r[-1]), xytext=(6, up if close else 0), textcoords="offset points",
                    fontsize=8.5, color=RUN, fontweight="bold", va="center")
        ax.annotate(f"{h[-1] / 1000:,.1f}k", (months[-1], h[-1]), xytext=(6, -up if close else 0), textcoords="offset points",
                    fontsize=8, color=HOLD, va="center")
        town_run.append(r)
        town_hold.append(h)

    # whole-area panel: monthly difference bars and cumulative difference line
    ax = axes.flat[len(stores)]
    diff = [sum(x[i] for x in town_run) - sum(x[i] for x in town_hold) for i in range(len(months))]
    cum, c = [], 0.0
    for d in diff:
        c += d
        cum.append(c)
    ax.bar(months, diff, color=[GAIN if d >= 0 else LOSS for d in diff], width=0.62, alpha=0.85, zorder=2,
           label="全区当月净利 − 持有")
    ax.plot(months, cum, color=INK, lw=1.8, marker="o", ms=4, zorder=3, label="累计差额")
    ax.axhline(0, color=AXIS, lw=0.9)
    for m, d, cv in zip(months, diff, cum):
        ax.annotate(f"{d / 1000:+,.0f}k", (m, d), xytext=(0, 5 if d >= 0 else -11), textcoords="offset points",
                    ha="center", fontsize=8, color=INK2)
    ax.annotate(f"累计 {cum[-1] / 1000:+,.1f}k", (months[-1], cum[-1]), xytext=(0, 9), textcoords="offset points",
                ha="right", fontsize=8.5, color=INK, fontweight="bold", va="bottom")
    tr, th = sum(sum(x) for x in town_run), sum(sum(x) for x in town_hold)
    ax.set_title("全区：本轮 − 同年景持有", loc="left", fontsize=11.5, fontweight="bold", color=INK, pad=14)
    ax.text(0, 1.015, f"{len(months)} 个月 {tr:+,.0f} 对持有 {th:,.0f}，差 {tr - th:+,.0f}（{(tr / th - 1) * 100:+.1f}%）",
            transform=ax.transAxes, fontsize=8.6, color=INK2, va="bottom")
    ax.set_xticks(months)
    ax.set_xticklabels([f"{m}月" for m in months], fontsize=8.5, color=INK2)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1000:+,.0f}k" if v else "0"))
    ax.grid(axis="y", color=GRID, lw=0.7)
    ax.tick_params(axis="y", labelsize=8.5, colors=INK2, length=0)
    ax.tick_params(axis="x", length=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.legend(loc="lower right", fontsize=8.2, frameon=False)

    handles, lbls = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, lbls, loc="upper right", bbox_to_anchor=(0.985, 1 - 0.44 / height), ncol=2, fontsize=9, frameon=False)
    title = "五家店每月净利对照同年景持有，月份下方 = 当月执行的动作（价 = 客单价，时段 = 营业窗口，人 = 员工增减，投 = 一次性投入）"
    fig.suptitle(title, x=0.05, y=1 - 0.245 / height, ha="left", fontsize=13, fontweight="bold", color=INK)
    if a.title:
        fig.text(0.05, 1 - 0.64 / height, a.title, fontsize=11, color=INK2)
    fig.text(0.985, 0.02, f"数据：{run.as_posix()}/financial_ledger.csv 与 hold_same_conditions_ledger.csv；表格版 profit_vs_hold.csv",
             ha="right", fontsize=8, color=MUTED)
    png = run / "profit_vs_hold.png"
    fig.savefig(png)
    with open(run / "profit_vs_hold.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    print("wrote", png.as_posix(), "and", (run / "profit_vs_hold.csv").as_posix())


if __name__ == "__main__":
    main()
