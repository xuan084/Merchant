"""Month-by-month Chinese report of a v0.7 llm-mode run: the brands and owners first, then for every month what each
restaurant proposed (and how often the plan was returned for detail), what the environment judge decided and on what
basis, what the engine carried out, and how the numbers moved (demand, sales, turned away, revenue, profit, cash,
awareness, quality, reputation). Ends with the twelve-month tally.

Usage: python v07_month_report.py outputs/v07_smoke/joint_12m [--md outputs/v07_smoke/joint_12m/MONTHLY_REPORT_zh.md]
                                 [--profiles profiles/restaurants_v07.json]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERSONA_ZH = {"P1_conservative": "保守型", "P2_analytical": "分析型", "P3_long_term": "长期型",
              "P4_aggressive": "激进型", "P5_competitive": "竞争型"}
DISTRICT_ZH = {"North": "北", "East": "东", "South": "南", "West": "西", "Central": "中", "all": "全镇"}
BRAND_FIELDS = (("archetype", "定位"), ("positioning", "市场位置"), ("public_description", "公开描述"), ("history", "历史"),
                ("business_philosophy", "经营理念"), ("product_positioning", "产品"), ("target_customers", "目标顾客"),
                ("competitive_advantages", "优势"), ("competitive_weaknesses", "弱点"), ("operating_challenges", "经营难题"),
                ("operating_risks", "风险"), ("operating_history", "过往经营"))


def read_jsonl(p: Path) -> list:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def money(x) -> str:
    try:
        return f"{float(x):,.0f}"
    except (TypeError, ValueError):
        return str(x)


def signed(x, digits=0) -> str:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return str(x)
    return f"{v:+,.{digits}f}"


def fx_zh(e: dict | None) -> str:
    """Effects in Chinese: what the engine or the judge turned a plan into."""
    if not e:
        return "无"
    parts = []
    if e.get("price") is not None:
        parts.append(f"价格→{e['price']}")
    if e.get("one_off_spend"):
        parts.append(f"一次性支出 {money(e['one_off_spend'])}")
    if e.get("employees_delta"):
        parts.append(f"员工 {int(e['employees_delta']):+d}")
    if e.get("hours_delta"):
        parts.append(f"营业时间 {int(e['hours_delta']):+d} 小时/天")
    if e.get("open_from") is not None and e.get("open_to") is not None:
        parts.append(f"营业窗口 {int(e['open_from']):02d}:00-{int(e['open_to']):02d}:00")
    if e.get("quality_delta"):
        parts.append(f"质量 +{e['quality_delta']}")
    if e.get("attractiveness_adjustment"):
        parts.append(f"当月吸引力 {float(e['attractiveness_adjustment']):+.2f}")
    if isinstance(e.get("advertising"), dict):
        parts.append(f"广告 {DISTRICT_ZH.get(e['advertising'].get('district'), e['advertising'].get('district'))} {money(e['advertising'].get('spend'))}")
    if isinstance(e.get("solicitation"), dict):
        parts.append(f"招揽 {DISTRICT_ZH.get(e['solicitation'].get('district'), e['solicitation'].get('district'))} {money(e['solicitation'].get('spend'))}")
    if isinstance(e.get("contract_bid"), dict):
        parts.append(f"合同投标 {e['contract_bid']}")
    if isinstance(e.get("acquisition"), dict):
        parts.append(f"收购出价 {e['acquisition']}")
    return "；".join(parts) or "无变化"


def brand_section(world: dict, profiles: dict | None) -> list[str]:
    zh_names = {}
    econ_by_pid = {}
    if profiles:
        for r in profiles.get("restaurants", []):
            zh_names[r["profile_id"]] = r.get("brand", {}).get("name_zh", "")
            econ_by_pid[r["profile_id"]] = r.get("economics", {})
    rules = world["rules"]
    factors = rules.get("district_rent_multiplier") or {}
    personas = world.get("owner_personas") or {}
    out = ["## 1. 五家店：品牌故事、经营理念、老板人格、开局条件", ""]
    for s in world["stores"]:
        b = s.get("brand") or {}
        pid = s.get("profile_id", "")
        name = b.get("name") or s.get("name")
        zh = zh_names.get(pid, "")
        persona = personas.get(s["id"]) or {}
        econ = s.get("economics") or {}
        rent = float(econ.get("occupancy_cost_per_month", rules.get("rent", 0))) * float(factors.get(s["district"], 1.0))
        out.append(f"### {s['id']} {name}{'（' + zh + '）' if zh else ''} — {DISTRICT_ZH.get(s['district'], s['district'])}区，档案 {pid}")
        out.append("")
        if persona:
            out.append(f"- **老板人格**：{persona.get('persona_id')}（{PERSONA_ZH.get(persona.get('persona_id'), '')}）。"
                       f"私下描述（只有这位老板的提示词里有）：{persona.get('personality_description', '')}")
        aw = s.get("awareness_baseline") or s.get("awareness") or {}
        out.append(f"- **开局**：现金 {money(s['cash'])}，价格 {s['price']}，员工 {s['employees']}，营业 {s.get('opening_hours', 12)} 小时/天，"
                   f"质量 {s['quality']}，口碑 {s['reputation']}，本区知名度 {aw.get(s['district'], '')}；"
                   f"食材 {econ.get('food_cost_rate', '')} / 包装 {econ.get('packaging_cost_rate', '')} / 其他 {econ.get('other_operating_cost_rate', '')}，"
                   f"站点费 {money(econ.get('occupancy_cost_per_month', rules.get('rent')))} × 区位系数 {factors.get(s['district'], 1.0)} = 租赁 {money(rent)}/月，"
                   f"出餐 {econ.get('meals_per_employee_per_day', rules.get('meals_per_employee_per_day'))} 餐/人/天")
        for key, label in BRAND_FIELDS:
            v = b.get(key)
            if not v:
                continue
            if isinstance(v, list):
                v = "；".join(str(x) for x in v)
            out.append(f"- **{label}**：{v}")
        out.append("")
    return out


def month_sections(events: list, world0: dict, world: dict) -> list[str]:
    names = {s["id"]: (s.get("brand") or {}).get("name") or s["name"] for s in world["stores"]}
    districts = {s["id"]: s["district"] for s in world["stores"]}
    out = ["## 2. 逐月记录", ""]
    prev_ledger: dict[str, dict] = {}
    for ev in events:
        m = ev["month"]
        adj = ev.get("adjudication") or {}
        out.append(f"### 第 {m} 个月")
        out.append("")
        exo = ev.get("exogenous_events") or []
        out.append(f"- **外生事件**：{'无' if not exo else '；'.join(json.dumps(x, ensure_ascii=False) for x in exo)}")
        pe = ev.get("public_explanation_final") or adj.get("public_explanation") or ""
        out.append(f"- **裁判公告**（{adj.get('source', '')}）：{pe}")
        issues = (adj.get("validation") or {}).get("issues") or []
        if issues:
            out.append(f"- **裁判输出的校验问题**：{'；'.join(str(i) for i in issues)}")
        call = ((adj.get("llm_call") or {}).get("attempts") or [{}])[-1]
        if call:
            u = call.get("usage") or {}
            out.append(f"- **裁判调用**：输入 {u.get('prompt_tokens', '?')} / 输出 {u.get('completion_tokens', '?')}（推理 {u.get('reasoning_tokens', 0)}）词元，"
                       f"{call.get('latency_s', '?')} 秒，扣费 {call.get('cost_usd_reported', call.get('cost_usd_estimate', '?'))} 美元")
        for k in ("entries", "closures", "acquisitions", "contract_awards", "contracts_ended"):
            if ev.get(k):
                out.append(f"- **{k}**：{json.dumps(ev[k], ensure_ascii=False)[:600]}")
        out.append("")
        decisions = adj.get("decisions") or {}
        raw_dec = {d.get("agent_id"): d for d in ((adj.get("raw_output") or {}).get("decisions") or []) if isinstance(d, dict)}
        executed = {x["agent_id"]: x for x in ev.get("executed_actions", [])}
        ledger = {r["store_id"]: r for r in ev.get("ledger", [])}
        settle = (ev.get("settlement") or {}).get("stores") or {}
        for p in ev.get("proposals", []):
            aid = p["agent_id"]
            out.append(f"**{aid} {names.get(aid, '')}（{DISTRICT_ZH.get(districts.get(aid), '')}）**")
            out.append("")
            params = json.dumps(p.get("parameters") or {}, ensure_ascii=False)
            src = p.get("source", "")
            out.append(f"- 提案（{src}）：{p.get('action', '')} 参数 {params}")
            if p.get("reasoning"):
                out.append(f"  - 理由：{p['reasoning']}")
            attempts = p.get("attempts") or []
            spec = p.get("specificity")
            if spec:
                out.append(f"  - 具体性检查：退回 {spec.get('returned', 0)} 次，最终{'合格' if spec.get('ok') else '仍不具体（照原样送审）'}；"
                           f"最后一次要求：{'；'.join(spec.get('errors') or []) or '无'}")
                for a in attempts:
                    if a.get("detail_errors"):
                        raw = ((a.get("call") or {}).get("attempts") or [{}])[-1].get("raw_text", "")
                        try:
                            first = json.loads(raw)
                            out.append(f"  - 第 {a['attempt']} 稿：{first.get('action', '')} 参数 {json.dumps(first.get('parameters') or {}, ensure_ascii=False)}")
                        except (ValueError, TypeError):
                            pass
            elif len(attempts) > 1:
                out.append(f"  - 格式重试 {len(attempts) - 1} 次")
            if p.get("fallback_applied"):
                out.append(f"  - 格式无效，按持有处理：{p.get('validation', {}).get('errors')}")
            d = decisions.get(aid) if isinstance(decisions, dict) else None
            rd = raw_dec.get(aid) or {}
            if d or rd:
                dd = d or rd
                ok = dd.get("approved")
                out.append(f"- 裁判：{'通过' if ok else '拒绝'}。理由：{dd.get('reason', '')}")
                if rd.get("basis"):
                    out.append(f"  - 依据：{rd['basis']}")
                if rd.get("public_summary"):
                    out.append(f"  - 公开摘要：{rd['public_summary']}")
                out.append(f"  - 裁判认定的效果：{fx_zh(dd.get('effects'))}")
            x = executed.get(aid)
            if x:
                eff = (x.get("executed_action") or {}).get("effects")
                line = f"- 引擎：{x.get('status')}（{x.get('reason_code')}）{x.get('reason', '')}；执行效果：{fx_zh(eff)}；实际现金支出 {money(x.get('cash_spent', 0))}"
                if x.get("notes"):
                    line += f"；备注：{'；'.join(x['notes'])}"
                if x.get("modified_by_environment"):
                    line += "；裁判改动了参数"
                out.append(line)
            r = ledger.get(aid)
            if r:
                pr = prev_ledger.get(aid)
                def delta(k, digits=0):
                    if not pr:
                        return ""
                    try:
                        return f"（上月 {float(pr[k]):,.{digits}f}，{signed(float(r[k]) - float(pr[k]), digits)}）"
                    except (KeyError, TypeError, ValueError):
                        return ""
                out.append(f"- 结果：需求 {money(r.get('units_demanded'))} 份{delta('units_demanded')}，售出 {money(r.get('units_sold'))}，"
                           f"被拒 {money(r.get('units_turned_away', 0))}；收入 {money(r['revenue'])}{delta('revenue')}；"
                           f"工资 {money(r.get('wages'))}，租赁 {money(r.get('occupancy_cost', r.get('rent')))}，投入 {money(r.get('investment', 0))}"
                           f"（其中广告 {money(r.get('advertising_spend', 0))}）；净利 {money(r['net_profit'])}{delta('net_profit')}；"
                           f"月末现金 {money(r.get('ending_cash'))}；价格 {r.get('price')}，员工 {r.get('employees')}，营业 {r.get('opening_hours')} 小时"
                           + (f"（{int(r['open_from']):02d}:00-{int(r['open_to']):02d}:00，排班 {r.get('staffed_hours_per_day')} 人时/天，水电 {money(r.get('utilities'))}）"
                              if "open_from" in r else "")
                           + f"，质量 {r.get('quality')}，口碑 {r.get('reputation')}")
                hourly = ev.get("hourly") or {}
                if hourly.get("units_served", {}).get(aid):
                    days = float(world.get("rules", {}).get("operating_days_per_month", 25))
                    served = hourly["units_served"][aid]
                    lost = (hourly.get("units_turned_away") or {}).get(aid) or [0] * 24
                    cells = [f"{h:02d}:{served[h] / days:.0f}" + (f"(拒{lost[h] / days:.0f})" if lost[h] else "") for h in range(24) if served[h] or lost[h]]
                    out.append(f"  - 每小时客流（份/天，开门时段）：{' '.join(cells)}")
                st = settle.get(aid) if isinstance(settle, dict) else None
                if isinstance(st, dict):
                    aw = st.get("awareness") or {}
                    moved = [f"{DISTRICT_ZH.get(k, k)} {v.get('before')}→{v.get('after')}" for k, v in aw.items()
                             if isinstance(v, dict) and v.get("before") != v.get("after")]
                    if moved:
                        out.append(f"  - 知名度变化：{'，'.join(moved)}")
                    rep_ = st.get("reputation") or {}
                    if isinstance(rep_, dict) and rep_.get("delta"):
                        srcs = "；".join(s_.get("rule", s_.get("text", "")) for s_ in rep_.get("sources", []) if isinstance(s_, dict))
                        out.append(f"  - 口碑 {rep_.get('before')}→{rep_.get('after')}：{srcs}")
            out.append("")
        prev_ledger = ledger
    return out


def tally_section(events: list, world: dict, meta: dict, summary: dict) -> list[str]:
    names = {s["id"]: (s.get("brand") or {}).get("name") or s["name"] for s in world["stores"]}
    out = ["## 3. 全程汇总", ""]
    out.append("| 店 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 通过 | 拒绝 | 退回补细节 | 仍含糊送审 | 平均价格 | 期末员工/时长 | 期末质量/口碑 |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s in world["stores"]:
        aid = s["id"]
        rows = [r for ev in events for r in ev.get("ledger", []) if r["store_id"] == aid]
        props = [p for ev in events for p in ev.get("proposals", []) if p["agent_id"] == aid]
        execs = [x for ev in events for x in ev.get("executed_actions", []) if x["agent_id"] == aid]
        ok = sum(1 for x in execs if x.get("status") == "executed")
        rej = sum(1 for x in execs if str(x.get("status", "")).startswith("rejected"))
        returned = sum(1 for p in props if (p.get("specificity") or {}).get("returned"))
        vague = sum(1 for p in props if p.get("specificity") and not p["specificity"].get("ok"))
        prices = [float(r["price"]) for r in rows]
        out.append(f"| {aid} {names[aid]} | {money(sum(float(r['net_profit']) for r in rows))} | {money(rows[-1]['ending_cash'] if rows else s['cash'])} | "
                   f"{money(rows[0]['opening_cash'] if rows else s['cash'])} | {money(sum(float(r['revenue']) for r in rows))} | "
                   f"{money(sum(float(r.get('investment', 0)) for r in rows))} | {money(sum(float(r.get('advertising_spend', 0)) for r in rows))} | "
                   f"{ok} | {rej} | {returned} | {vague} | {sum(prices) / len(prices):.2f} | {s['employees']} / {s.get('opening_hours')} | "
                   f"{s['quality']} / {s['reputation']} |")
    out.append("")
    counts = summary.get("counts") or {}
    env_stats = ((meta.get("llm_stats") or {}).get("environment_model") or {})
    role_stats = ((meta.get("llm_stats") or {}).get("role_model") or {})
    out.append(f"- 运行状态：{meta.get('status')}；月数 {meta.get('months')}；老板模型 {meta.get('role_model')}（{role_stats.get('calls')} 次调用，"
               f"{role_stats.get('failures', 0)} 次失败，平均 {((role_stats.get('latency_seconds') or 0) / max(1, role_stats.get('calls') or 1)):.1f} 秒）；"
               f"裁判 {meta.get('env_model')}（{env_stats.get('calls')} 次，{env_stats.get('failures', 0)} 次失败，"
               f"实际扣费 {env_stats.get('cost_usd_reported', env_stats.get('cost_usd_estimate'))} 美元，回退 {counts.get('environment_fallbacks', 0)} 次）")
    out.append(f"- 提案统计：{counts.get('proposals')} 份，执行 {counts.get('executed', 0)}，无效果 {counts.get('no_effect', 0)}，"
               f"被裁判拒绝 {counts.get('rejected_by_environment', 0)}，被引擎拒绝 {counts.get('rejected_by_engine', 0)}，"
               f"格式回退持有 {counts.get('fallback_holds', 0)}，退回补细节 {counts.get('plans_returned_for_detail', 0)}，仍含糊送审 {counts.get('vague_plans_submitted', 0)}")
    out.append(f"- 规则：plan_detail {meta.get('plan_detail')}；营业时间模型 {meta.get('hours_model', 'legacy')}；区位租金系数 {json.dumps(meta.get('district_rent_multiplier') or {}, ensure_ascii=False)}；"
               f"distance_decay {meta.get('distance_decay')}；质量投入 {meta.get('quality_investment_mode')}；景气来源 {meta.get('env_shocks_source')}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir")
    ap.add_argument("--md", default=None)
    ap.add_argument("--profiles", default=None, help="profile file for the Chinese brand names (default: the run's)")
    a = ap.parse_args()
    run = Path(a.run_dir)
    meta = json.loads((run / "run_metadata.json").read_text(encoding="utf-8"))
    world0 = json.loads((run / "initial_world.json").read_text(encoding="utf-8"))
    world = json.loads((run / "final_world.json").read_text(encoding="utf-8"))
    events = read_jsonl(run / "events.jsonl")
    summary = json.loads((run / "summary.json").read_text(encoding="utf-8")) if (run / "summary.json").exists() else {}
    prof_path = a.profiles or meta.get("restaurant_profiles")
    profiles = None
    if prof_path and prof_path != "inline":
        pp = Path(prof_path)
        if not pp.is_absolute():
            pp = HERE / pp
        if pp.exists():
            profiles = json.loads(pp.read_text(encoding="utf-8"))
    lines = [f"# 逐月报告：{run.name}", "",
             f"运行命令：`{meta.get('command', '')}`", "",
             f"状态 {meta.get('status')}；{meta.get('months')} 个月；老板 {meta.get('role_model')}；裁判 {meta.get('env_model')}（{meta.get('env_api')}）；"
             f"人格分配 {json.dumps((world.get('owner_assignment') or {}).get('assignment'), ensure_ascii=False)}", ""]
    lines += brand_section(world0, profiles)
    lines += month_sections(events, world0, world)
    lines += tally_section(events, world, meta, summary)
    text = "\n".join(lines) + "\n"
    out = Path(a.md) if a.md else run / "MONTHLY_REPORT_zh.md"
    out.write_text(text, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars, {len(events)} months)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
