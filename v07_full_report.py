"""Full Chinese report of a v0.7 llm-mode run, in the layout approved on 2026-11-19 (outputs/v07_smoke/joint_12m_v2/FULL_REPORT_zh.md):

  0. how to read the figures
  1. the five restaurants: philosophy, brand story, owner persona, opening conditions (rent factor, break-even), and the
     opening-hours rules of this world (1.3: time-of-day shares, window parameters, hourly choice, staffing, utilities,
     hourly capacity; under the legacy rule one line)
  2. per month two tables: "提案与裁判" (plan in Chinese, the owner's parameters, specificity check, judge decision and
     reason, engine execution incl. amounts the judge filled in) and "经营数字" (one column per figure; under the v0.7.2
     dayparts hours model also the opening window, staffed hours and utilities, plus a line of meals by hour)
  3. year summary (with the hold baseline and an optional earlier run), store x month matrices, run configuration
  4. my summary (an optional Markdown file appended verbatim)

The owners' plans and the judge's reasons are recorded in English; a translations file ({"actions": {en: zh},
"reasons": {en: zh}}) supplies the Chinese wording, untranslated texts are shown in English and listed at the end so
the file can be completed. Numbers are never typed by hand: everything comes from events.jsonl / initial_world.json.

Usage: python v07_full_report.py RUN_DIR [--translations zh.json] [--summary MY_SUMMARY.md] [--hold hold.json]
                                  [--previous RUN_DIR] [--out RUN_DIR/FULL_REPORT_zh.md]
  --hold: {"MCD-1": 75973, ...} cumulative hold profit per store (e.g. from outputs/v07_baselines_*/BASELINES.md)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIST = {"North": "北区", "East": "东区", "South": "南区", "West": "西区", "Central": "中区", "all": "全镇"}
PERSONA_ZH = {
    "P1_conservative": ("P1 保守型", "先看餐厅是否保持偿付能力和稳定利润，不喜欢花在自己账上看不到回报的钱；偏爱小而可逆的步子，先要证据再承诺，宁可少赚也不冒亏损的风险，但案子清楚时仍会投资。"),
    "P2_analytical": ("P2 分析型", "细读账本：收入、每项成本、产能利用、保本销量、过去每项措施改变了什么；先权衡成本收益再行动，追究结果的原因，数字说某项措施没回报就转向，数字支持时也接受风险。"),
    "P3_long_term": ("P3 长期型", "为长远建设的耐心老板：关心质量、在居民中的地位和持久的赢利能力，接受今天付出合理代价换一年后更强的位置；不追一个月的结果、不对每次波动作反应，但紧盯现金，不让耐心变成破产。"),
    "P4_aggressive": ("P4 激进型", "风险承受力高：寻找增长，机会值得就迅速行动，接受有些动作不会有回报；宁可做点什么也不等待，有效就加码、无效就放弃，只留刚够熬过糟糕一个月的现金。"),
    "P5_competitive": ("P5 竞争型", "紧盯其他餐厅：在小镇报告里追踪它们的价格、人手、时间和动作，以自己在全镇客源中的份额衡量自己，对手的动作能保护或赢得顾客时就以自己的动作回应，避免得不偿失的争斗。"),
}
STORY_ZH = {
    "leader": ("一致性第一：同样的汉堡、同样的服务、同样的价格，改动要谨慎且全店同步",
               "二十二年前作为镇上第一家专门的汉堡店开业，一直占着同一座大转角楼，随着小镇一起长大，加了第二条厨房线和宽敞的餐厅，成了家庭、午休工人和任何想要\"没有意外的一餐\"的人的默认选择。弱点是大店的固定成本和改变的迟缓。去年销售平稳，现金充裕。"),
    "value": ("以量取胜：标准化流程压成本，省下的钱让给价格",
              "九年前由一位前仓库主管创办，他相信汉堡店可以像生产线一样运转：每道工序计时、标准化，菜单砍到最畅销的几样，省下的钱让给价格。顾客是学生、倒班工人、大家庭和算着钱吃饭的人。弱点是每餐利润薄、食物普通、店堂简陋。年年有小利，从没亏过也从没富过。"),
    "premium": ("质量就是产品：好食材、炭火现做、值得多坐一会的店堂",
                "六年前由两位做过餐厅后厨的厨师创办，要证明汉堡可以是一顿正餐：炭火烤架、按质量而非价格挑供应商、让人愿意多坐一会的餐厅。顾客是把汉堡当外出用餐的人、晚间的情侣和朋友。弱点是食材和包装成本高、现做出餐慢、好店堂租金贵。头几年销售增长，利润尚可但随小镇景气起伏。"),
    "efficient": ("用更少做更多：小团队、快出餐、低成本",
                  "五年前在一个紧凑的铺位开业，老板多年设计厨房流程，厨房布局让一个人做别处两个人的活，团队一直很小、出餐一直很快。顾客是短暂休息的工人、通勤者、讨厌排队的人。弱点是本区之外没人认识它、团队小余量少、食物本身没有特色。靠低成本持续盈利，销售增长慢。"),
    "challenger": ("保持轻盈、快速学习：固定成本低，小步试新，留下有效的、扔掉无效的",
                   "十八个月前由三个朋友凑钱开业，租一个不大的铺位，常换特色菜，认真听现有顾客的话。顾客是年轻居民和爱尝新的人，还没赢得全镇。弱点是没人认识、现金垫最薄、小规模成本偏高。十八个月销售从很小的基数逐月增长，大致收支平衡。"),
}
PARAM_ZH = {"price": "价格", "hire": "招人", "layoff": "裁员", "hours_delta": "时间", "quality_investment": "质量投入",
            "promotion": "促销", "advertising": "广告", "spend": "spend（总额）", "attractiveness_adjustment": "吸引力",
            "target_district": "目标区", "district": "区", "employees_delta": "员工", "open_from": "开门", "open_to": "关门",
            "solicitation": "招揽", "contract_bid": "合同投标", "discount": "折扣", "acquisition": "收购"}


def money(v):
    try:
        return f"{float(v):,.0f}"
    except (TypeError, ValueError):
        return "-"


def signed(v):
    try:
        return f"{float(v):+,.0f}"
    except (TypeError, ValueError):
        return "-"


def read_jsonl(p: Path) -> list:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def params_zh(p) -> str:
    if not p:
        return "无"
    parts = []
    for k, v in p.items():
        name = PARAM_ZH.get(k, k)
        if k == "hours_delta" and isinstance(v, (int, float)):
            parts.append(f"{name} {int(v):+d}")
        elif k in ("open_from", "open_to") and isinstance(v, (int, float)):
            parts.append(f"{name} {int(v):02d}:00")
        elif isinstance(v, (int, float)):
            parts.append(f"{name} {v:,}" if abs(v) >= 100 else f"{name} {v}")
        elif isinstance(v, dict):
            parts.append(f"{name} {json.dumps(v, ensure_ascii=False)}")
        else:
            parts.append(f"{name} {DIST.get(str(v), v)}")
    return "，".join(parts)


def effects_zh(e) -> str:
    if not e:
        return "无"
    out = []
    if e.get("price") is not None:
        out.append(f"价格 {e['price']:g}")
    if e.get("one_off_spend"):
        out.append(f"支出 {e['one_off_spend']:,.0f}")
    if e.get("hours_delta"):
        out.append(f"时间 {int(e['hours_delta']):+d} 小时")
    if e.get("open_from") is not None and e.get("open_to") is not None:
        out.append(f"营业窗口 {int(e['open_from']):02d}:00-{int(e['open_to']):02d}:00")
    if e.get("employees_delta"):
        out.append(f"员工 {int(e['employees_delta']):+d}")
    if e.get("quality_delta"):
        out.append(f"质量 +{e['quality_delta']:.4f}")
    if e.get("attractiveness_adjustment"):
        out.append(f"吸引力 +{e['attractiveness_adjustment']:g}（仅当月）")
    for key, label in (("advertising", "广告"), ("solicitation", "招揽")):
        v = e.get(key)
        if isinstance(v, dict) and v.get("spend"):
            out.append(f"{label} {v['spend']:,.0f} 投{DIST.get(v.get('district'), v.get('district'))}")
    if isinstance(e.get("contract_bid"), dict):
        out.append(f"合同投标 {e['contract_bid'].get('institution')} 折扣 {e['contract_bid'].get('discount')}")
    if isinstance(e.get("acquisition"), dict):
        out.append(f"收购出价 {e['acquisition'].get('target')} {money(e['acquisition'].get('price'))}")
    return "，".join(out) or "无"


def spec_zh(p: dict) -> str:
    s = p.get("specificity")
    if not s:
        return "-"
    if not s.get("returned"):
        return "一次通过"
    drafts = [a for a in p.get("attempts", []) if a.get("detail_errors")]
    first = None
    for a in p.get("attempts", []):
        try:
            first = json.loads(a["call"]["attempts"][-1]["raw_text"])
            break
        except Exception:  # noqa: BLE001
            continue
    params_changed = first is not None and (first.get("parameters") or {}) != (p.get("parameters") or {})
    changed = params_changed or (first is not None and first.get("action") != p["action"])
    err = drafts[0]["detail_errors"][0] if drafts else ""
    why = ("广告有名无金额" if "advertising is named" in err else "促销有名无金额" if "a promotion is named" in err
           else "招揽有名无金额" if "solicitation is named" in err else "钱没写用途" if "without a stated purpose" in err
           else "几个用途一笔钱" if "several purposes" in err else "改价没写数" if "price" in err
           else "营业时间没写数" if "opening hours" in err else "人数没写" if "hire" in err
           else "广告没写区" if "district" in err else err[:40])
    tail = ("，改了参数后送审" if params_changed else "，只改了措辞后送审" if changed else "，原样重交") + ("，仍标记含糊" if not s.get("ok") else "")
    return f"退回 {s['returned']} 次（{why}）{tail}"


def build(run: Path, tr: dict, hold: dict | None, previous: dict | None, summary_md: str | None) -> tuple[str, dict]:
    events = read_jsonl(run / "events.jsonl")
    w0 = json.loads((run / "initial_world.json").read_text(encoding="utf-8"))
    meta = json.loads((run / "run_metadata.json").read_text(encoding="utf-8"))
    summ = json.loads((run / "summary.json").read_text(encoding="utf-8")) if (run / "summary.json").exists() else {}
    rules = w0["rules"]
    dayparts = rules.get("hours_model") == "legacy" and False or rules.get("hours_model") == "dayparts"
    days = float(rules.get("operating_days_per_month", 25))
    geo = rules.get("geography") if isinstance(rules.get("geography"), dict) else None     # v0.8 real-place world
    if geo:
        DIST.update({n: (d.get("label_zh") or d.get("label") or n) for n, d in geo.get("districts", {}).items()})
        DIST["all"] = "全区"
    area_zh = (geo.get("name_zh") or geo.get("name")) if geo else "小镇"
    min_staff = int(rules.get("min_staff_on_duty", 2))
    stores = [s["id"] for s in w0["stores"]]
    name_zh = {}
    for s in w0["stores"]:
        b = s.get("brand") or {}
        name_zh[s["id"]] = b.get("name_zh") or STORY_ZH.get(s.get("profile_id", ""), ("", ""))[0][:0] or s.get("name") or s["id"]
    # the profile file carries the Chinese names
    prof_path = meta.get("restaurant_profiles")
    if prof_path and prof_path != "inline":
        pp = Path(prof_path)
        pp = pp if pp.is_absolute() else HERE / pp
        if pp.exists():
            for r in json.loads(pp.read_text(encoding="utf-8")).get("restaurants", []):
                for s in w0["stores"]:
                    if s.get("profile_id") == r.get("profile_id") and r.get("brand", {}).get("name_zh"):
                        name_zh[s["id"]] = r["brand"]["name_zh"]
    ZH = name_zh
    EN = {s["id"]: (s.get("brand") or {}).get("name") or s.get("name") for s in w0["stores"]}
    personas = w0.get("owner_personas") or {}
    untranslated = {"actions": set(), "reasons": set()}

    def t_action(a):
        a = str(a or "").strip()
        if a in tr.get("actions", {}):
            return tr["actions"][a]
        untranslated["actions"].add(a)
        return a

    def t_reason(r):
        r = str(r or "").strip()
        if r in tr.get("reasons", {}):
            return tr["reasons"][r]
        untranslated["reasons"].add(r)
        return r

    L: list[str] = []
    A = L.append
    if geo:
        A(f"# {area_zh} 五家真实快餐店 {len(events)} 个月运行完整报告（{run.name}）")
        A("")
        periods = [str((ev.get("briefing") or {}).get("period") or "") for ev in events if (ev.get("briefing") or {}).get("period")]
        titles = [str((ev.get("briefing") or {}).get("title") or "") for ev in events if (ev.get("briefing") or {}).get("title")]
        when = (f"{periods[0]} 至 {periods[-1]}（第 1 月 = {titles[0]}，第 {len(events)} 月 = {titles[-1]}；每月简报给的是该月的真实数据）"
                if periods else f"{len(events)} 个月（未指定真实日期）")
        A(f"**地点**：{area_zh}，英文 {geo.get('name')}。真实地点，五个片区：" +
          "、".join(f"{DIST.get(n, n)}（{(geo.get('districts', {}).get(n) or {}).get('label', n)}）" for n in geo.get("districts", {})) + "。")
        A(f"**模拟时段**：{when}。")
        A("**五家店（真实门店）**：" + "；".join(f"{ZH[s['id']]} {EN[s['id']]}，{(s.get('facts') or {}).get('address', '地址未记录')}" for s in w0["stores"]) + "。")
        A("")
    else:
        A(f"# 小镇汉堡店 {len(events)} 个月联调完整报告（{run.name}）")
    A("")
    A(f"程序版本 {w0.get('version', '?')}；输出目录 `{run.as_posix()}`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。"
      "老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。")
    A("")
    A("**怎么读数字**：客流 = 当月卖出的份数（一份约等于一位顾客的一餐" + ("，真实世界里即一笔交易，价格 = 客单价" if geo else "") + "）；收入 = 客流 × 价格；"
      + (f"工资 = 按在岗人时付，在岗人数随各小时客流排班（不少于 {min_staff} 人、不多于员工数）；水电 = 每开门小时的费率 × 开门小时 × 营业日；"
         if dayparts else "工资 = 员工数 × 1,250 × 营业小时/12；")
      + "租金 = 站点费 × 区位系数；变动成本 = 食材 + 包装 + 其他经营成本（按收入的固定比例）；投入 = 当月一次性支出（质量投入 + 促销 + 广告，广告另列）；"
      "当月净利 = 收入 − 工资 − 租金" + ("− 水电 " if dayparts else "") + "− 变动成本 − 投入；月末现金 = 月初现金 + 当月净利。质量上限 1.4；知名度是 0 到 1 的指数，按区记录。"
      + (" 营业窗口用 24 小时制，24:00 = 午夜，00:00-24:00 = 全天。" if dayparts else "")
      + (" 金额为美元；\"成本指数\"是裁判按当月真实数据设定的食材包装与工资水平（相对年初 = 1.0），账本按该水平计成本。" if rules.get("env_cost_index_enabled") else ""))
    A("")
    A("## 一、五家店的背景")
    A("")
    A("### 1.1 品牌故事与经营理念")
    A("")
    for s in w0["stores"]:
        sid = s["id"]
        b = s.get("brand") or {}
        phil, story = STORY_ZH.get(s.get("profile_id", ""), (b.get("business_philosophy") or "（档案无中文摘要）", b.get("history", "")))
        per = personas.get(sid) or {}
        pz = PERSONA_ZH.get(per.get("persona_id"), (per.get("persona_id", "无"), per.get("personality_description", "")))
        A(f"**{ZH[sid]} {EN[sid]}（{sid}，{DIST.get(s['district'], s['district'])}）**  ")
        if s.get("facts"):
            A("公开事实：" + "；".join(f"{k}: {v}" for k, v in s["facts"].items()) + "  ")
        A(f"经营理念：{phil}。  ")
        A(f"品牌故事：{story}  ")
        if per:
            A(f"老板人格（{pz[0]}，只告诉老板本人，不公开）：{pz[1]}")
        A("")
    A("### 1.2 开局条件（引擎读取的值）")
    A("")
    cols = ["店", "区", "现金", "价格", "员工", "营业小时" + ("（窗口）" if dayparts else ""), "质量", "口碑", "知名度 本区 / 其他区",
            "站点费 × 区系数 = 月租"] + (["水电/开门小时"] if dayparts else []) + ["固定成本/月", "变动成本率"]
    A("| " + " | ".join(cols) + " |")
    A("|" + "---|" * len(cols))
    factors = rules.get("district_rent_multiplier") or {}
    for s in w0["stores"]:
        ec = s.get("economics") or {}
        d = s["district"]
        rent = float(ec.get("occupancy_cost_per_month", rules.get("rent", 0))) * float(factors.get(d, 1.0))
        wages = s["employees"] * float(ec.get("wage_per_employee", rules.get("wage_per_employee", 1250)))
        util = float(ec.get("utility_cost_per_open_hour", rules.get("utility_cost_per_open_hour", 0))) if dayparts else 0.0
        util_m = util * s.get("opening_hours", 12) * days
        aw = s.get("awareness") or {}
        other = [v for k, v in aw.items() if k != d] or [0]
        vc = sum(float(ec.get(k, 0)) for k in ("food_cost_rate", "packaging_cost_rate", "other_operating_cost_rate")) or float(rules.get("variable_cost_rate", 0))
        window = f"{s.get('opening_hours', 12)}" + (f"（{int(s.get('open_from', 10)):02d}:00-{(int(s.get('open_from', 10)) + int(s.get('opening_hours', 12))) % 24:02d}:00）" if dayparts else "")
        row = [ZH[s["id"]], f"{DIST.get(d, d)}（系数 {factors.get(d, 1.0)}）", money(s["cash"]), f"{s['price']:g}", str(s["employees"]), window,
               f"{s['quality']:.2f}", f"{s['reputation']:.2f}",
               f"{aw.get(d, 0):.2f} / " + (f"{min(other):.2f}" if min(other) == max(other) else f"{min(other):.2f}–{max(other):.2f}"),
               f"{float(ec.get('occupancy_cost_per_month', rules.get('rent', 0))):,.0f} × {factors.get(d, 1.0)} = {money(rent)}"]
        if dayparts:
            row.append(f"{util:g}（{money(util_m)}/月）")
        row += [money(wages + rent + util_m), f"{vc:.0%}"]
        A("| " + " | ".join(row) + " |")
    A("")
    if factors:
        A(f"区位租金系数：{', '.join(f'{DIST.get(k, k)} {v}' for k, v in factors.items())}。")
    A("")
    A("### 1.3 营业时间规则（本轮世界实际使用的参数）")
    A("")
    if dayparts:
        prof = [float(x) for x in rules.get("hourly_demand_profile", [])]
        tot = sum(prof) or 1.0
        bands = (("夜间 0–5 点", range(0, 6)), ("早餐 6–9 点", range(6, 10)), ("上午 10–11 点", range(10, 12)), ("午餐 12–14 点", range(12, 15)),
                 ("下午 15–17 点", range(15, 18)), ("晚餐 18–21 点", range(18, 22)), ("深夜 22–23 点", range(22, 24)))
        start, n0 = int(rules.get("open_from_default", 10)) % 24, int(rules.get("opening_hours_default", 12))
        hmin, hmax = int(rules.get("dayparts_hours_min", 4)), int(rules.get("dayparts_hours_max", 24))
        peak = max(range(24), key=lambda h: prof[h])
        ref = sum(prof[(start + i) % 24] for i in range(n0)) / n0
        util_list = "、".join(f"{ZH[s['id']]} {float((s.get('economics') or {}).get('utility_cost_per_open_hour', rules.get('utility_cost_per_open_hour', 0))):g}"
                             for s in w0["stores"])
        A(f"1. **一天 24 小时，各时段客流份额**：" + "，".join(f"{lab} {100 * sum(prof[h] for h in hrs) / tot:.1f}%" for lab, hrs in bands)
          + f"。最忙的一小时是 {peak} 点（{100 * prof[peak] / tot:.1f}%）。")
        A(f"2. **店自己选窗口**：参数写 `open_from` 和 `open_to`（24 小时制，{hmin} 到 {hmax} 小时，{hmax} = 全天，`open_to` 24 = 午夜），"
          f"也可以用 `hours_delta` 在关门时间上加减（每月最多 ±{rules.get('hours_delta_max', 4)}）。旧的 {n0} 小时对应 {start:02d}:00–{(start + n0) % 24:02d}:00，旧规则的 18 小时上限取消。")
        A("3. **顾客按小时选店**：每个小时居民只在当时开门的店和\"别处吃\"之间按相对吸引力选择，没开门的店一分客流也拿不到；居民预算覆盖全天，"
          f"默认窗口只占其中约 {100 * ref * n0 / tot:.0f}%，其余是早餐、深夜和夜间的客流。")
        A(f"4. **排班跟客流**：某小时在岗人数 = 员工数 × 该小时客流 / 参考客流（参考客流 = 默认窗口的平均小时客流），不少于 {int(rules.get('min_staff_on_duty', 2))} 人、"
          "不多于员工数；午晚高峰全员在岗，下午和夜里只留最少人手。工资按在岗人时付，默认窗口加全员时的工资与旧规则分文不差。")
        A(f"5. **水电按开门小时算**：每家店自己的费率（每开门小时、每营业日）：{util_list}；月水电 = 费率 × 每天开门小时 × {int(days)} 个营业日。")
        A(f"6. **每小时产能** = 在岗人数 × 每人时出餐；每小时最多服务该小时产能的 {1 + float(rules.get('capacity_overload_max', 0.25)):.2f} 倍，"
          "超出的顾客被拒、钱留在居民手里，所以午餐 12 点、晚餐 18 点先满；被拒的顾客按小时记在\"每小时客流\"一行的括号里。")
    else:
        A(f"旧规则（legacy）：每天营业 {rules.get('opening_hours_min', 8)} 到 {rules.get('opening_hours_max', 18)} 小时，每月最多改 ±{rules.get('hours_delta_max', 4)} 小时；"
          "工资和产能随小时数线性变化，吸引力随小时数略增；顾客不分时段。")
    A("")
    if geo:                                          # v0.8 real-place worlds: what the judge sees and where the start figures come from
        A("### 1.4 环境 LLM（裁判）每月看到什么、能动什么")
        A("")
        env_rec, payload = None, None
        pl = run / "prompts.jsonl"
        if pl.exists():
            for rec in read_jsonl(pl):
                if rec.get("role") == "environment" and rec.get("status") == "ok" and len(rec.get("messages") or []) >= 2:
                    env_rec = rec
                    break
        if env_rec:
            try:
                payload = json.loads(env_rec["messages"][1]["content"])
            except (ValueError, TypeError, KeyError):
                payload = None
        if payload:
            snap = payload.get("snapshot") or {}
            A(f"每月一次调用：一条系统提示（约 {len(env_rec['messages'][0]['content']):,} 字符）加一个 JSON 包（第 {env_rec.get('month')} 月约 "
              f"{len(env_rec['messages'][1]['content']):,} 字符，{(env_rec.get('usage') or {}).get('prompt_tokens', 0):,} 个输入 token）。"
              f"JSON 包有 {len(payload)} 个顶层部分：{', '.join(f'`{k}`' for k in payload)}。原文逐月保存在 `prompts.jsonl`。")
            A("")
            A("| 部分 | 字段 | 内容 |")
            A("|---|---|---|")
            store_fields = ", ".join(f"`{k}`" for k in (snap.get("stores") or [{}])[0].keys())
            A(f"| `snapshot` 月初区情报告 | {', '.join(f'`{k}`' for k in snap if k != 'snapshot_hash')} | 五个片区的人口与景气指数；五家店的公开状态（{store_fields}），"
              f"不含成本结构、私人账本和月报；过去 {len(snap.get('public_history') or [])} 个月每家店的价格、员工、收入、客流、净利、现金、质量、口碑、动作与裁决；"
              f"裁判自己上月的公告；各片区按年龄段的人数和月预算；规则与限额；裁判上月定的成本指数{'；当月简报' if 'briefing' in snap else ''} |")
            if payload.get("proposals"):
                A(f"| `proposals` 五家店当月计划 | {', '.join(f'`{k}`' for k in payload['proposals'][0])} | 老板写的正文、参数、理由和预期效果，整份原样送达；提示词要求裁判只按正文和参数翻译效果 |")
            if payload.get("briefing"):
                A(f"| `briefing` 当月真实数据简报 | {', '.join(f'`{k}`' for k in payload['briefing'])} | 当月已发布的物价与食材价格、就业与工资、消费者信心、餐饮零售额、连锁同店客流、"
                  f"地铁客流、学期日历、天气、事件、施工、行业动作；一段文字加 {len(payload['briefing'].get('data') or {})} 个数值字段；未发布的项写 null 并说明 |")
            A(f"| `env_kind` | | `{payload.get('env_kind')}`，审核者角色 |")
            A("")
        step = float(rules.get("econ_index_step", 0.2)); dstep = float(rules.get("district_demand_step", 0.1)); pct = float(rules.get("district_shock_pct", 0.02))
        fr = rules.get("food_cost_index_range") or [0.85, 1.25]; wr = rules.get("wage_index_range") or [0.9, 1.2]
        A("裁判能动的量和边界（引擎只卡边界，判断由裁判做；每条判断附理由，见第二部分每月的\"环境调控\"栏）：")
        A("")
        A(f"1. 全区需求乘数 {1 - step:g}–{1 + step:g}，相对上月：依据消费者信心、就业、旅游、天气、假日、全市活动。")
        A(f"2. 片区需求乘数 {1 - dstep:g}–{1 + dstep:g}，相对上月：依据办公出勤、学期日历、施工、关店、街头活动。")
        A(f"3. 人口迁移，每片区每月不超过 ±{100 * pct:g}%：\"人口\"指在此吃饭的人，含居民、上班族和学生；临时休假、访客不算。")
        if rules.get("env_cost_index_enabled"):
            A(f"4. 成本指数：食材包装 {fr[0]:g}–{fr[1]:g}、工资 {wr[0]:g}–{wr[1]:g}，是相对年初的水平而不是变化量；未给新值沿用上月；账本按该水平计食材包装成本和工资。")
        A("")
        A("乘数逐月累乘，持续的状况设一次后回到 1.0，结束时反向设回。裁判不写收入、利润、现金数字，那些由引擎按效果结算。")
        A("")
        briefs = [ev.get("briefing") for ev in events if ev.get("briefing")]
        # the scenario file carries the meaning and source of every briefing field
        scenario_cfg = None
        for f in sorted((HERE / "scenarios").glob("*.json")):
            try:
                cfg = json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                continue
            if cfg.get("name") == meta.get("scenario") or f.stem == meta.get("scenario"):
                scenario_cfg = cfg
                break
        src = (scenario_cfg or {}).get("data_sources") or {}
        if briefs and src:
            used = []
            for b in briefs:
                for k in (b.get("data") or {}):
                    if k not in used:
                        used.append(k)
            A("**简报里的真实数据是什么、从哪里来**（裁判每月据此设定上面四个量；字段按出现顺序）：")
            A("")
            A("| 字段 | 含义 | 来源 | 口径 / 缺口 | 1 月值 | 10 月值 |")
            A("|---|---|---|---|---|---|")
            d1 = next((b.get("data") or {} for b in briefs if b.get("month") == 1), {})
            d10 = next((b.get("data") or {} for b in briefs if b.get("month") == 10), {})

            def cell(v):
                return "—" if v is None else str(v)
            for k in used:
                meaning, source, scope = (src.get(k) or [k, "（未登记）", ""])[:3] if isinstance(src.get(k), list) else (k, str(src.get(k, "（未登记）")), "")
                A(f"| `{k}` | {meaning} | {source} | {scope} | {cell(d1.get(k, '')) if k in d1 else ''} | {cell(d10.get(k, '')) if k in d10 else ''} |")
            A("")
            if src.get("_text_only_items"):
                A(f"文字部分另含的事实与来源：{src['_text_only_items']}")
                A("")
            if src.get("_full_tables"):
                A(f"完整数值表与来源链接：{src['_full_tables']}")
                A("")
            first = briefs[0]
            A(f"**简报原文示例（第 1 月，{first.get('title', '')}）**：")
            A("")
            A("> " + str(first.get("text", "")).replace("\n", " "))
            A("")
        if briefs:
            A("各月简报的关键数值（完整文字和全部字段见 `events.jsonl` 每月的 `briefing`）：")
            A("")
            A("| 月 | 简报 | 外出就餐 CPI 同比 | DC 联邦就业（千人） | 消费者信心 | 地铁工作日平均（同比） | 校园 | 事件 |")
            A("|---|---|---|---|---|---|---|---|")

            def fv(v, suffix=""):
                return "未发布" if v is None else f"{v}{suffix}"
            for b in briefs:
                dd = b.get("data") or {}
                A(f"| {b['month']} | {b.get('title', b.get('period', ''))} | {fv(dd.get('cpi_food_away_yoy'), '%')} | {fv(dd.get('dc_federal_k'))} | "
                  f"{fv(dd.get('umich_sentiment'))} | {fv(dd.get('metrorail_weekday_avg'))}（{fv(dd.get('metrorail_weekday_yoy_pct'), '%')}） | "
                  f"{dd.get('campus', '-')} | {dd.get('events', '-')} |")
            A("")
        A("### 1.5 起点数字的来源：财报披露值、门店页、估算、标定")
        A("")
        A("四类来源。**财报** = 各连锁 2024 财年 10-K（直营店口径）或 2025 年 FDD 第 19 项（加盟店 2024 日历年），都是连锁的**单店平均值**，不是这家门店自己的账，门店级经营数据不公开；"
          "**门店页** = 官方门店页与本地媒体；**估算** = 公开资料没有、按说明推算；**标定** = 用 `calibrate_real.py` 调整，使第 1 个月五家店全部不动时的收入正好等于财报月收入。")
        A("")
        prof_by_id = {}
        if prof_path and prof_path != "inline":
            pp2 = Path(prof_path)
            pp2 = pp2 if pp2.is_absolute() else HERE / pp2
            if pp2.exists():
                prof_by_id = {r.get("profile_id"): r for r in json.loads(pp2.read_text(encoding="utf-8")).get("restaurants", [])}
        cols = ["店", "月收入目标（财报）", "食材+包装率（财报）", "其他经营率（财报拆出）", "占用/月（财报占比×收入）", "人工占比（财报）", "员工 FTE（标定）",
                "每 FTE 月成本（最低工资推算）", "水电/开门小时/天（估算拆出）", "客单价（估算）", "营业窗口（门店页）", "初始现金（假设）", "品牌拉力（标定）"]
        A("| " + " | ".join(cols) + " |")
        A("|" + "---|" * len(cols))
        for s in w0["stores"]:
            ec = s.get("economics") or {}
            cal = (prof_by_id.get(s.get("profile_id")) or {}).get("_calibration") or {}
            tgt = float(cal.get("monthly_revenue_target") or 0)
            occ = float(ec.get("occupancy_cost_per_month", rules.get("rent", 0)))
            fp = float(ec.get("food_cost_rate", 0)) + float(ec.get("packaging_cost_rate", 0))
            window = f"{int(s.get('open_from', 10)):02d}:00-{(int(s.get('open_from', 10)) + int(s.get('opening_hours', 12))) % 24:02d}:00"
            if int(s.get("opening_hours", 12)) >= 24:
                window = "全天"
            row = [ZH[s["id"]], money(tgt) if tgt else "-", f"{fp:.1%}", f"{float(ec.get('other_operating_cost_rate', 0)):.1%}",
                   f"{money(occ)}（{occ / tgt:.1%}）" if tgt else money(occ),
                   f"{float(cal.get('labor_share_target', 0)):.1%}" if cal.get("labor_share_target") is not None else "-", str(s["employees"]),
                   money(ec.get("wage_per_employee", rules.get("wage_per_employee", 0))), f"{float(ec.get('utility_cost_per_open_hour', rules.get('utility_cost_per_open_hour', 0))):g}",
                   f"{s['price']:g}", window, money(s["cash"]), f"{float(ec.get('brand_appeal', 1.0)):.4f}"]
            A("| " + " | ".join(row) + " |")
        A("")
        for s in w0["stores"]:
            cal = (prof_by_id.get(s.get("profile_id")) or {}).get("_calibration") or {}
            basis = cal.get("basis_zh") or cal.get("basis")
            if basis:
                A(f"- **{ZH[s['id']]}**：{basis}")
        A("")
        A("其余参数：质量先验（麦当劳 1.00、Chipotle 1.08、Shake Shack 1.25、CAVA 1.18、达美乐 0.95）和知名度先验是按业态定位给的估算，口碑一律从 1.0 起；"
          "每 FTE 每日出餐数由标定决定使起始产能利用率为 85%；全区\"在此吃饭的人口\"= 居民 + 工作日在场上班族与学生的一半（假设），每人每月快餐预算由标定决定使五店合计收入等于财报合计。")
        A("")
    A("## 二、逐月记录")
    A("")
    A("每月两张表。第一张是提案与裁判：老板提了什么、参数是什么、具体性检查器有没有退回、环境 LLM（裁判）怎么判、引擎最终执行了什么。"
      "第二张是经营数字，每项一列。\"知名度变化\"只在有变化时填写。" + ("每小时客流一行给开门时段每小时的份数/天（括号内为被拒份数）。" if dayparts else ""))
    A("")
    net_m = {s: [] for s in stores}; units_m = {s: [] for s in stores}; cash_m = {s: [] for s in stores}; q_m = {s: [] for s in stores}
    hours_m = {s: [] for s in stores}
    tally = {s: {"ok": 0, "rej": 0, "ret": 0, "vague": 0, "inv": 0.0, "ads": 0.0, "rev": 0.0, "net": 0.0, "util": 0.0} for s in stores}
    prev: dict = {}
    for ev in events:
        m = ev["month"]
        raw = {d["agent_id"]: d for d in ((ev.get("adjudication") or {}).get("raw_output") or {}).get("decisions", []) if isinstance(d, dict)}
        dec = (ev.get("adjudication") or {}).get("decisions") or {}
        execd = {x["agent_id"]: x for x in ev["executed_actions"]}
        ledger = {r["store_id"]: r for r in ev["ledger"]}
        settle = (ev.get("settlement") or {}).get("stores") or {}
        props = {p["agent_id"]: p for p in ev["proposals"]}
        hourly = ev.get("hourly") or {}
        A(f"### 第 {m} 月")
        A("")
        exo = ev.get("exogenous_events") or []
        if exo:
            A(f"外生事件：{'；'.join(json.dumps(x, ensure_ascii=False) for x in exo)}")
            A("")
        # v0.8 real-place worlds: what the judge set from the month's briefing
        br, ci = ev.get("briefing"), ev.get("cost_index_applied")
        sh = ev.get("shocks_applied") or {}
        macro = sh.get("macro") or {}
        dshocks = {k: v for k, v in (sh.get("districts") or {}).items()
                   if isinstance(v, dict) and (v.get("demand_multiplier_applied", 1.0) != 1.0 or v.get("population_delta_applied"))}
        adjd = ev.get("adjudication") or {}
        if br or ci or dshocks or macro.get("multiplier_requested", 1.0) != 1.0:
            A("**环境调控**（裁判依据当月简报设定）")
            A("")
            if br:
                A(f"- 简报：{br.get('title') or br.get('period')}（{br.get('period', '')}）")
            if macro:
                mnote = (adjd.get('macro_shock') or {}).get('note', '')
                A(f"- 全区景气乘数 {macro.get('multiplier_requested', 1.0)}（景气指数 {macro.get('economic_index_before')} → {macro.get('economic_index_after', '-')}）"
                  + (f"：{t_reason(mnote)}" if mnote else ""))
            for k, v in dshocks.items():
                note = ((adjd.get("district_shocks") or {}).get(k) or {}).get("note", "")
                A(f"- {DIST.get(k, k)}：需求乘数 {v.get('demand_multiplier_applied', 1.0)}，人口变化 {v.get('population_delta_applied', 0):+d}"
                  + (f"：{t_reason(note)}" if note else ""))
            if ci:
                A(f"- 成本指数：食材包装 {ci.get('food')}，工资 {ci.get('wages')}（{ci.get('source')}）" + (f"：{t_reason(ci.get('note'))}" if ci.get("note") else ""))
            pub = (ev.get("public_explanation_final") or adjd.get("public_explanation") or "").strip()
            if pub:
                A(f"- 裁判公告：{t_reason(pub)}")
            A("")
        A("**提案与裁判**")
        A("")
        A("| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |")
        A("|---|---|---|---|---|---|---|")
        for sid in stores:
            p = props.get(sid)
            if p is None:
                continue
            d = raw.get(sid) or (dec.get(sid) if isinstance(dec, dict) else {}) or {}
            x = execd.get(sid, {})
            approved = d.get("approved")
            decision = "通过" if approved else "拒绝"
            reason = t_reason(d.get("reason", ""))
            check = ((dec.get(sid) or {}).get("environment_check") if isinstance(dec, dict) else None) or d.get("check")
            if check:                                           # v0.9: the judge's step-one admissibility check
                reason = f"审核：{t_reason(str(check))} 理由：{reason}"
            if x.get("status") == "executed":
                eff = effects_zh((x.get("executed_action") or {}).get("effects"))
                spent = float(x.get("cash_spent") or 0)
                exe = f"执行：{eff}" if eff != "无" else "执行：无效果（持有）"
                prm = p.get("parameters") or {}
                stated = sum(float(v) for k, v in prm.items() if k in ("quality_investment", "promotion", "advertising", "solicitation") and isinstance(v, (int, float)))
                if spent > stated + 0.5 and stated > 0:
                    exe += f"。实扣 {money(spent)}，比参数合计 {money(stated)} 多 {money(spent - stated)}（裁判补的金额）"
                elif "spend" in prm and spent + 0.5 < sum(float(v) for v in prm.values() if isinstance(v, (int, float)) and v >= 100):
                    exe += f"。实扣 {money(spent)}（spend 与其他投入被视为同一笔）"
                if x.get("notes"):
                    exe += "。引擎备注：" + "；".join(str(n) for n in x["notes"])[:200]
            elif str(x.get("status", "")).startswith("rejected"):
                exe = "未执行，整份计划作废，没花钱" + (f"（{x.get('reason', '')[:120]}）" if x.get("status") == "rejected_by_engine" else "")
            elif x.get("status") == "no_effect":
                exe = "通过但无可执行的措施，无效果"
            else:
                exe = str(x.get("status", "-"))
            s_ = p.get("specificity") or {}
            tally[sid]["ok" if approved else "rej"] += 1
            tally[sid]["ret"] += 1 if s_.get("returned") else 0
            tally[sid]["vague"] += 1 if (s_ and not s_.get("ok")) else 0
            reads = "".join(f"；读取记录 {', '.join(r.get('returned') or r.get('requested') or [])}" for r in (p.get("reads") or []))   # v0.9.1
            A(f"| {ZH[sid]} | {t_action(p['action'])} | {params_zh(p.get('parameters'))} | {spec_zh(p)}{reads} | {decision} | {reason} | {exe} |")
        A("")
        A("**经营数字**")
        A("")
        cols = ["店", "客流（份）", "收入", "工资", "租金"] + (["水电", "营业窗口", "在岗人时/天"] if dayparts else []) + \
               ["变动成本", "投入", "其中广告", "当月净利", "月末现金", "价格", "员工", "营业小时", "质量", "口碑", "知名度变化"]
        A("| " + " | ".join(cols) + " |")
        A("|" + "---|" * len(cols))
        for sid in stores:
            r = ledger.get(sid)
            if r is None:
                continue
            st = settle.get(sid) or {}
            aw = st.get("awareness") or {}
            ch = [f"{DIST.get(k, k)} {v['before']:.2f}→{v['after']:.2f}" for k, v in aw.items() if isinstance(v, dict) and v.get("before") != v.get("after")]
            pl = prev.get(sid)
            q = f"{r['quality']:.2f}" + ("（到顶）" if r["quality"] >= 1.4 - 1e-9 and (pl is None or pl["quality"] < 1.4 - 1e-9) else "")
            row = [ZH[sid], f"{r['units_sold']:,.0f}" + (f"（拒 {r['units_turned_away']:,.0f}）" if r.get("units_turned_away") else ""),
                   money(r["revenue"]), money(r["wages"]), money(r.get("occupancy_cost", r.get("rent")))]
            if dayparts:
                row += [money(r.get("utilities", 0)),
                        (f"{int(r['open_from']):02d}:00-{int(r['open_to']):02d}:00" if "open_from" in r else "-"),
                        f"{r.get('staffed_hours_per_day', 0):.1f}"]
            row += [money(r["variable_cost"]), money(r["investment"]), money(r.get("advertising_spend", 0)), signed(r["net_profit"]),
                    money(r["ending_cash"]), f"{r['price']:g}", str(r["employees"]), str(r["opening_hours"]), q, f"{r['reputation']:.3f}",
                    "；".join(ch) or "-"]
            A("| " + " | ".join(row) + " |")
            net_m[sid].append(r["net_profit"]); units_m[sid].append(r["units_sold"]); cash_m[sid].append(r["ending_cash"]); q_m[sid].append(r["quality"])
            hours_m[sid].append(r["opening_hours"])
            t = tally[sid]
            t["inv"] += r["investment"]; t["ads"] += r.get("advertising_spend", 0); t["rev"] += r["revenue"]; t["net"] += r["net_profit"]; t["util"] += r.get("utilities", 0)
            prev[sid] = r
        if dayparts and hourly.get("units_served"):
            A("")
            A("每小时客流（份/天，只列开门时段；括号 = 被拒）：")
            A("")
            for sid in stores:
                served = hourly["units_served"].get(sid)
                if not served:
                    continue
                lost = (hourly.get("units_turned_away") or {}).get(sid) or [0] * 24
                cells = [f"{h:02d}时 {served[h] / days:.0f}" + (f"({lost[h] / days:.0f})" if lost[h] else "") for h in range(24) if served[h] or lost[h]]
                A(f"- {ZH[sid]}：" + "，".join(cells))
        tot_rev = sum(r["revenue"] for r in ledger.values()); tot_net = sum(r["net_profit"] for r in ledger.values()); tot_u = sum(r["units_sold"] for r in ledger.values())
        A("")
        A(f"全镇本月：五店客流合计 {tot_u:,.0f} 份，收入合计 {money(tot_rev)}，净利合计 {signed(tot_net)}；居民预算 {money(ev.get('market_total_budget'))}，"
          f"花在别处 {money(ev.get('outside_spending'))}。")
        A("")
        refl = ev.get("reflections") or {}                 # --reflection: the owners' month-end lesson and revised playbook
        if refl:
            card_mode = any(isinstance(r, dict) and "ledger_review" in r for r in refl.values())   # v0.9 memory_mode card
            if card_mode:
                A("**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / "
                  "need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）")
            else:
                A("**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；"
                  "有译文的给译文，其余保留原文，要点见第四部分）")
            A("")
            T = tr.get("reflections", {})
            for sid in stores:
                r = refl.get(sid) or {}
                if r.get("lesson"):
                    A(f"- **{ZH[sid]}** 教训：{T.get(str(r['lesson']).strip(), str(r['lesson']).strip())}")
                    if r.get("playbook"):
                        A(f"  手册：{T.get(str(r['playbook']).strip(), str(r['playbook']).strip())}")
                    for v in r.get("ledger_review") or []:
                        A(f"  台账 {v.get('id')}：{v.get('verdict')}（{T.get(str(v.get('evidence', '')).strip(), str(v.get('evidence', '')).strip())}）")
                    for sec, text in (r.get("sections_written") or {}).items():
                        A(f"  改写栏目 {sec}：{T.get(str(text).strip(), str(text).strip())}")
                elif r:
                    A(f"- **{ZH[sid]}**：反思失败（{r.get('status')}）")
            A("")
    # ---- year
    n = len(events)
    A("## 三、全程结果")
    A("")
    A("### 3.1 汇总")
    A("")
    cols = ["店", "人格", "累计净利", "期末现金", "期初现金", "总收入", "总投入", "其中广告"] + (["总水电"] if dayparts else []) + \
           ["裁判通过", "裁判拒绝", "检查器退回", "仍含糊送审", "期末价格", "期末员工 / 小时", "期末质量"] + \
           (["持有不动能赚"] if hold else []) + (["上一轮累计净利"] if previous else [])
    A("| " + " | ".join(cols) + " |")
    A("|" + "---|" * len(cols))
    for s in w0["stores"]:
        sid = s["id"]; t = tally[sid]; r = prev.get(sid, {})
        per = personas.get(sid) or {}
        row = [ZH[sid], PERSONA_ZH.get(per.get("persona_id"), (per.get("persona_id", "-"),))[0], signed(t["net"]), money(r.get("ending_cash")), money(s["cash"]),
               money(t["rev"]), money(t["inv"]), money(t["ads"])] + ([money(t["util"])] if dayparts else []) + \
              [str(t["ok"]), str(t["rej"]), str(t["ret"]), str(t["vague"]), f"{r.get('price', s['price']):g}",
               f"{r.get('employees', s['employees'])} / {r.get('opening_hours', s.get('opening_hours'))}", f"{r.get('quality', s['quality']):.2f}"]
        if hold:
            row.append(money(hold.get(sid)))
        if previous:
            row.append(signed(previous.get(sid)))
        A("| " + " | ".join(row) + " |")
    town = sum(t["net"] for t in tally.values())
    row = ["**全镇**", "", f"**{signed(town)}**", money(sum(prev[s]["ending_cash"] for s in prev)), money(sum(s["cash"] for s in w0["stores"])),
           money(sum(t["rev"] for t in tally.values())), money(sum(t["inv"] for t in tally.values())), money(sum(t["ads"] for t in tally.values()))] + \
          ([money(sum(t["util"] for t in tally.values()))] if dayparts else []) + \
          [str(sum(t["ok"] for t in tally.values())), str(sum(t["rej"] for t in tally.values())), str(sum(t["ret"] for t in tally.values())),
           str(sum(t["vague"] for t in tally.values())), "", "", ""]
    if hold:
        row.append(money(hold.get("town", sum(float(v) for k, v in hold.items() if k != "town"))))
    if previous:
        row.append(signed(sum(float(v) for v in previous.values())))
    A("| " + " | ".join(row) + " |")
    A("")
    if hold:
        A("\"持有不动能赚\"是 --hold 文件给出的各店累计净利：同一世界、同样的月数、裁判记录的同样年景与成本指数下，五家店都按兵不动时的重放结果（`hold_same_conditions.py`）。")
    A("")

    def matrix(title, data, fmt):
        A(f"### {title}")
        A("")
        A("| 店 | " + " | ".join(f"第 {i} 月" for i in range(1, n + 1)) + " |")
        A("|---|" + "---|" * n)
        for sid in stores:
            A(f"| {ZH[sid]} | " + " | ".join(fmt(v) for v in data[sid]) + " |")
        A("")

    matrix("3.2 当月净利逐月", net_m, signed)
    matrix("3.3 客流（份）逐月", units_m, lambda v: f"{v:,.0f}")
    matrix("3.4 月末现金逐月", cash_m, money)
    matrix("3.5 质量逐月（上限 1.4）", q_m, lambda v: f"{v:.2f}")
    if dayparts:
        matrix("3.6 每日营业小时逐月", hours_m, lambda v: f"{v}")
    A("### 3.7 运行配置")
    A("")
    st = meta.get("llm_stats") or {}
    rm, em = st.get("role_model") or {}, st.get("environment_model") or {}       # mock runs record no model statistics
    A(f"- 命令：`{meta.get('command', '')}`")
    A(f"- 老板模型 {meta.get('role_model')}，{rm.get('calls')} 次调用，{rm.get('failures')} 次失败；裁判 {meta.get('env_model')}（{meta.get('env_api')}，effort {em.get('reasoning_effort')}），"
      f"{em.get('calls')} 次调用，{em.get('failures')} 次失败，实际扣费 {float(em.get('cost_usd_reported') or em.get('cost_usd_estimate') or 0):.3f} 美元；"
      f"用时 {float(meta.get('duration_seconds') or 0) / 60:.0f} 分钟；状态 {meta.get('status')}。")
    A(f"- 规则：plan_detail {meta.get('plan_detail')}；营业时间模型 {meta.get('hours_model', 'legacy')}；质量投入 {meta.get('quality_investment_mode')}；"
      f"区位租金系数 {json.dumps(meta.get('district_rent_multiplier'))}；景气 {meta.get('env_shocks_source')}。")
    if geo:
        parts = [f"{DIST.get(n, n)}（{d.get('label')}，{int(d.get('population', 0)):,} 人）" for n, d in geo.get("districts", {}).items()]
        A(f"- 真实地点：{geo.get('name')}；片区 {', '.join(parts)}；"
          f"简报 {sum(1 for e in events if e.get('briefing'))} 个月；成本指数 {'开' if rules.get('env_cost_index_enabled') else '关'}；"
          f"合同 {'开' if rules.get('contracts_enabled') else '关'}，收购 {'开' if rules.get('acquisitions_enabled') else '关'}。")
    A(f"- 统计：{json.dumps(summ.get('counts'), ensure_ascii=False)}")
    if summary_md:
        A("")
        A(summary_md.rstrip("\n"))
    if untranslated["actions"] or untranslated["reasons"]:
        A("")
        A("## 附：未翻译的原文")
        A("")
        for a in sorted(untranslated["actions"]):
            A(f"- action: {a}")
        for r in sorted(untranslated["reasons"]):
            A(f"- reason: {r}")
    return "\n".join(L) + "\n", untranslated


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir")
    ap.add_argument("--translations", default=None, help='JSON {"actions": {en: zh}, "reasons": {en: zh}}')
    ap.add_argument("--summary", default=None, help="Markdown file appended as section 四 (my summary)")
    ap.add_argument("--hold", default=None, help='JSON {"MCD-1": 75973, ..., "town": 324727}: hold baseline per store')
    ap.add_argument("--previous", default=None, help="an earlier run dir whose cumulative net profit is shown for comparison")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    run = Path(a.run_dir)
    tr = json.loads(Path(a.translations).read_text(encoding="utf-8")) if a.translations else {}
    hold = json.loads(Path(a.hold).read_text(encoding="utf-8")) if a.hold else None
    previous = None
    if a.previous:
        prev_events = read_jsonl(Path(a.previous) / "events.jsonl")
        previous = {}
        for ev in prev_events:
            for r in ev["ledger"]:
                previous[r["store_id"]] = previous.get(r["store_id"], 0.0) + r["net_profit"]
    summary_md = Path(a.summary).read_text(encoding="utf-8") if a.summary else None
    text, untranslated = build(run, tr, hold, previous, summary_md)
    out = Path(a.out) if a.out else run / "FULL_REPORT_zh.md"
    out.write_text(text, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars); untranslated actions {len(untranslated['actions'])}, reasons {len(untranslated['reasons'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
