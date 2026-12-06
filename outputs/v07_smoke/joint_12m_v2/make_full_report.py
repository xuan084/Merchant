"""Full Chinese report of outputs/v07_smoke/joint_12m_v2: store backgrounds, month-by-month tables with one column per
figure, year summary. All numbers come from events.jsonl / initial_world.json; the Chinese wording of the owners' plans
and the judge's reasons is a translation of the recorded English text (originals kept in MONTHLY_REPORT_zh.md)."""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype")
RUN = ROOT / "outputs/v07_smoke/joint_12m_v2"
OUT = RUN / "FULL_REPORT_zh.md"

events = [json.loads(l) for l in (RUN / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
w0 = json.loads((RUN / "initial_world.json").read_text(encoding="utf-8"))
meta = json.loads((RUN / "run_metadata.json").read_text(encoding="utf-8"))
summary = json.loads((RUN / "summary.json").read_text(encoding="utf-8"))

STORES = ["MCD-1", "MCD-2", "MCD-3", "MCD-4", "MCD-5"]
ZH = {"MCD-1": "王冠铁板堡", "MCD-2": "便士堡", "MCD-3": "炭橡堡", "MCD-4": "快火堡坊", "MCD-5": "新芽堡"}
EN = {"MCD-1": "Crown & Griddle", "MCD-2": "Penny Patty", "MCD-3": "Ember & Oak Burgers", "MCD-4": "Quickfire Burger Works",
      "MCD-5": "Sprout Burger Collective"}
DIST = {"North": "北区", "East": "东区", "South": "南区", "West": "西区", "Central": "中区"}
PERSONA = {"MCD-1": ("P1 保守型", "先看餐厅是否保持偿付能力和稳定利润，不喜欢花在自己账上看不到回报的钱；偏爱小而可逆的步子，先要证据再承诺，宁可少赚也不冒亏损的风险，但案子清楚时仍会投资。"),
           "MCD-2": ("P2 分析型", "细读账本：收入、每项成本、产能利用、保本销量、过去每项措施改变了什么；先权衡成本收益再行动，追究结果的原因，数字说某项措施没回报就转向，数字支持时也接受风险。"),
           "MCD-3": ("P3 长期型", "为长远建设的耐心老板：关心质量、在居民中的地位和持久的赢利能力，接受今天付出合理代价换一年后更强的位置；不追一个月的结果、不对每次波动作反应，但紧盯现金，不让耐心变成破产。"),
           "MCD-4": ("P4 激进型", "风险承受力高：寻找增长，机会值得就迅速行动，接受有些动作不会有回报；宁可做点什么也不等待，有效就加码、无效就放弃，只留刚够熬过糟糕一个月的现金。"),
           "MCD-5": ("P5 竞争型", "紧盯其他餐厅：在小镇报告里追踪它们的价格、人手、时间和动作，以自己在全镇客源中的份额衡量自己，对手的动作能保护或赢得顾客时就以自己的动作回应，避免得不偿失的争斗。")}
STORY = {
    "MCD-1": "二十二年前作为镇上第一家专门的汉堡店开业，一直占着同一座大转角楼，随着小镇一起长大，加了第二条厨房线和宽敞的餐厅，成了家庭、午休工人和任何想要\"没有意外的一餐\"的人的默认选择。弱点是大店的固定成本和改变的迟缓。去年销售平稳，现金充裕。",
    "MCD-2": "九年前由一位前仓库主管创办，他相信汉堡店可以像生产线一样运转：每道工序计时、标准化，菜单砍到最畅销的几样，省下的钱让给价格。顾客是学生、倒班工人、大家庭和算着钱吃饭的人。弱点是每餐利润薄、食物普通、店堂简陋。年年有小利，从没亏过也从没富过。",
    "MCD-3": "六年前由两位做过餐厅后厨的厨师创办，要证明汉堡可以是一顿正餐：炭火烤架、按质量而非价格挑供应商、让人愿意多坐一会的餐厅。顾客是把汉堡当外出用餐的人、晚间的情侣和朋友。弱点是食材和包装成本高、现做出餐慢、好店堂租金贵。头几年销售增长，利润尚可但随小镇景气起伏。",
    "MCD-4": "五年前在一个紧凑的铺位开业，老板多年设计厨房流程，厨房布局让一个人做别处两个人的活，团队一直很小、出餐一直很快。顾客是短暂休息的工人、通勤者、讨厌排队的人。弱点是本区之外没人认识它、团队小余量少、食物本身没有特色。靠低成本持续盈利，销售增长慢。",
    "MCD-5": "十八个月前由三个朋友凑钱开业，租一个不大的铺位，常换特色菜，认真听现有顾客的话。顾客是年轻居民和爱尝新的人，还没赢得全镇。弱点是没人认识、现金垫最薄、小规模成本偏高。十八个月销售从很小的基数逐月增长，大致收支平衡。"}
PHILOSOPHY = {"MCD-1": "一致性第一：同样的汉堡、同样的服务、同样的价格，改动要谨慎且全店同步",
              "MCD-2": "以量取胜：标准化流程压成本，省下的钱让给价格",
              "MCD-3": "质量就是产品：好食材、炭火现做、值得多坐一会的店堂",
              "MCD-4": "用更少做更多：小团队、快出餐、低成本",
              "MCD-5": "保持轻盈、快速学习：固定成本低，小步试新，留下有效的、扔掉无效的"}
HOLD = {"MCD-1": 75973, "MCD-2": 77425, "MCD-3": 32774, "MCD-4": 77062, "MCD-5": 61494}
RUN1 = {"MCD-1": 22237, "MCD-2": 11428, "MCD-3": -57349, "MCD-4": -26109, "MCD-5": -7305}
BREAKEVEN = {"MCD-1": 1579, "MCD-2": 1617, "MCD-3": 1202, "MCD-4": 1225, "MCD-5": 1345}

ACTION_ZH = {
    "I will increase my restaurant's opening hours to attract more customers and improve my service capacity. I will also invest in quality improvements to enhance our reputation and customer satisfaction.": "延长营业时间以吸引更多顾客、提高接待能力；同时投入质量改进，提升口碑和满意度",
    "I will increase my menu price slightly to improve profitability while maintaining competitiveness, and I will invest in quality improvements to enhance customer satisfaction and reputation.": "小幅提价以改善盈利、同时保持竞争力；投入质量改进",
    "Invest in quality improvements to enhance our reputation and justify our premium pricing, and increase our customer appeal temporarily through a special promotion.": "投入质量以支撑高端定价；用一次特别促销临时提升吸引力",
    "Launch a promotional campaign targeting the Central district and invest in quality improvements to boost our reputation and attract more customers.": "面向中区发起促销活动，并投入质量改进",
    "Launch a limited-time promotion to attract new customers and increase visibility in the Central district.": "限时促销，吸引新客、提高在中区的能见度",
    "Crown & Griddle will maintain its current operations and focus on optimizing customer satisfaction through subtle improvements.": "维持现状，通过\"微调\"优化顾客满意度（所有参数为 0，等于持有）",
    "Penny Patty increases its menu price slightly to improve profitability and invests in quality improvements to enhance customer satisfaction and reputation.": "再次小幅提价，并投入质量改进",
    "Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district.": "进一步提升质量，并在中区做定向促销",
    "Quickfire Burger Works expands its opening hours to attract more customers and invests in quality improvements to enhance its reputation.": "延长营业时间，并投入质量改进",
    "Sprout Burger Collective introduces a new seasonal menu and extends its daily opening hours to attract more customers in the Central district.": "推出新季节菜单，延长每日营业时间，吸引中区更多顾客",
    "Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements.": "维持现状，通过定向促销和质量提升微调顾客满意度",
    "Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts.": "通过定向促销和质量投入提升满意度和口碑，吸引邻区顾客",
    "Ember & Oak Burgers will focus on improving our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers.": "进一步提升质量、中区定向促销，并延长每日营业时间",
    "Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation.": "增加面向中区的广告投放，并投入质量改进",
    "Penny Patty will focus on increasing customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts.": "通过定向促销和质量投入提升满意度和口碑，吸引邻区顾客",
    "Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers.": "进一步提升质量、中区定向促销，并延长每日营业时间",
    "Sprout Burger Collective introduces a new seasonal menu and invests in quality improvements to enhance customer appeal and increase sales.": "推出新季节菜单并投入质量改进，提升吸引力和销量（不再加时间）",
    "Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements.": "继续维持现状，通过定向促销和质量提升微调顾客满意度",
    "Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions.": "维持现状，通过定向促销做小而可逆的质量和吸引力改进",
    "Sprout Burger Collective invests in quality and introduces a new seasonal menu with temporary promotional appeal to attract more customers in the Central district.": "投入质量，推出带临时促销吸引力的新季节菜单，吸引中区顾客",
}
REASON_ZH = {
    "The specified hours increase and quality investment meet operating and spending limits.": "写明的加时和质量投入符合营业与支出上限。",
    "The specified menu price and quality investment satisfy all applicable limits.": "写明的菜单价格和质量投入满足所有适用上限。",
    "The quality investment and modest temporary promotion are affordable and within spending limits.": "质量投入和小额临时促销可负担、在支出上限内。",
    "Quality spending and temporary promotion are permitted; no explicit publicity method supports a separate advertising effect.": "质量支出和临时促销允许；没有写明宣传方式，不另给广告效果。",
    "The limited-time promotion fits spending limits; visibility aspirations alone do not specify advertising.": "限时促销符合支出上限；只说想提高能见度不构成广告。",
    "Maintaining current operations is permitted; unspecified subtle improvements receive no additional effects.": "维持现状允许；未写明的\"微调\"不产生任何效果。",
    "The specified price and quality investment comply with operating and spending limits.": "写明的价格和质量投入符合营业与支出上限。",
    "Quality investment and a modest temporary promotion fit spending limits; no publicity or personal outreach is specified.": "质量投入和小额临时促销符合支出上限；未写宣传或上门招揽。",
    "The two-hour extension and quality investment meet all limits; spend repeats the investment budget rather than adding another measure.": "两小时加时和质量投入符合所有上限；spend 只是重复了投入预算，不是另一项措施。",
    "The opening extension, quality investment, and seasonal promotion comply with operating and spending limits.": "加时、质量投入和季节促销符合营业与支出上限。",
    "The quality investment and modest promotion fit operating and spending limits.": "质量投入和小额促销符合营业与支出上限。",
    "The specified quality investment and promotion meet spending limits; district targeting does not imply publicity.": "写明的质量投入和促销符合支出上限；指定区不等于做宣传。",
    "Quality spending, a small promotion, and a two-hour extension satisfy the applicable limits.": "质量支出、小额促销和两小时加时满足适用上限。",
    "Explicit Central advertising and quality investment fit the spending limits.": "明确的中区广告和质量投入符合支出上限。",
    "The quality investment, seasonal promotion, and extended hours remain within spending and operating limits.": "质量投入、季节促销和延长的营业时间仍在支出与营业上限内。",
    "Quality investment and a modest promotion are affordable and within limits.": "质量投入和小额促销可负担、在上限内。",
    "The specified quality investment and promotion fit spending limits; no publicity or personal canvassing is described.": "写明的质量投入和促销符合支出上限；未描述宣传或上门拉客。",
    "Quality investment, a small promotion, and extension to sixteen daily hours meet the limits.": "质量投入、小额促销和延长到每日 16 小时符合上限。",
    "Explicit Central advertising and quality investment are affordable and within limits.": "明确的中区广告和质量投入可负担、在上限内。",
    "Specified investment and promotion meet spending limits; the two-hour extension brings daily opening to eighteen hours.": "写明的投入和促销符合支出上限；两小时加时使每日营业达到 18 小时。",
    "Quality investment and a modest promotion are within spending limits and consistent with prior treatment.": "质量投入和小额促销在支出上限内，与此前处理一致。",
    "The stated quality investment and promotion fit spending limits.": "所述质量投入和促销符合支出上限。",
    "Spending and the extension to 18 daily hours are permitted; the town determines any investment gain.": "支出和延长到每日 18 小时允许；投入的增益由小镇决定。",
    "Explicit Central advertising and quality investment meet spending limits.": "明确的中区广告和质量投入符合支出上限。",
    "Adding two hours to the current 18 would exceed the 18-hour daily limit; the entire plan is rejected.": "在现有 18 小时上再加两小时会超过每日 18 小时上限；整份计划拒绝。",
    "Quality investment and a modest promotion comply with spending limits and established treatment.": "质量投入和小额促销符合支出上限和既定处理方式。",
    "The specified quality investment and promotion comply with spending and temporary appeal limits.": "写明的质量投入和促销符合支出和临时吸引力上限。",
    "Adding two hours to the current 18 exceeds the 18-hour daily limit; the entire plan is rejected.": "在现有 18 小时上再加两小时超过每日 18 小时上限；整份计划拒绝。",
    "Explicit Central advertising and quality investment comply with spending limits.": "明确的中区广告和质量投入符合支出上限。",
    "Quality investment and a modest promotion meet spending limits and follow previous allocations.": "质量投入和小额促销符合支出上限，沿用此前的额度。",
    "The stated quality investment and promotion fit applicable limits.": "所述质量投入和促销符合适用上限。",
    "Extending the current 18-hour day by two hours exceeds the daily opening limit; the entire plan is rejected.": "在现有 18 小时上再延长两小时超过每日营业上限；整份计划拒绝。",
    "The seasonal menu and quality investment share the stated budget, consistent with previous seasonal-menu plans.": "季节菜单和质量投入共用所述预算，与此前季节菜单计划的处理一致。",
    "Quality investment and a modest promotion fit spending limits and retain the previous promotional allocation.": "质量投入和小额促销符合支出上限，沿用此前的促销额度。",
    "The specified quality investment and temporary promotion are within spending limits.": "写明的质量投入和临时促销在支出上限内。",
    "Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.": "在现有 18 小时上再加两小时超过每日营业上限；整份计划拒绝。",
    "Explicit Central advertising and quality investment fit spending limits.": "明确的中区广告和质量投入符合支出上限。",
    "The seasonal menu and quality investment retain the previous combined-budget treatment and fit spending limits.": "季节菜单和质量投入沿用此前合并预算的处理，符合支出上限。",
    "Quality investment and a modest promotion are affordable and consistent with previous allocations.": "质量投入和小额促销可负担，与此前额度一致。",
    "The stated quality investment and temporary promotion meet spending limits.": "所述质量投入和临时促销符合支出上限。",
    "Adding two hours to the current 18-hour schedule exceeds the daily opening limit; the entire plan is rejected.": "在现有 18 小时排班上再加两小时超过每日营业上限；整份计划拒绝。",
    "The seasonal-menu promotion and quality investment retain the previous combined budget treatment.": "季节菜单促销和质量投入沿用此前的合并预算处理。",
    "Quality investment and a modest promotion are affordable and consistent with the previously approved allocation.": "质量投入和小额促销可负担，与此前批准的额度一致。",
    "The stated quality investment and promotion fit spending limits and available funds.": "所述质量投入和促销符合支出上限和可用资金。",
    "Explicit Central advertising and quality investment are within spending limits.": "明确的中区广告和质量投入在支出上限内。",
    "The combined investment and seasonal promotion retain the previously approved single-budget treatment.": "合并的投入和季节促销沿用此前批准的单一预算处理。",
    "Quality investment and a modest recurring promotion are permitted, retaining the previous promotional allocation.": "质量投入和小额经常性促销允许，沿用此前的促销额度。",
    "The stated quality investment and temporary promotion meet spending and effect limits.": "所述质量投入和临时促销符合支出和效果上限。",
    "Adding two hours to the current 18 would exceed the 18-hour daily opening limit.": "在现有 18 小时上再加两小时会超过每日 18 小时营业上限。",
    "The seasonal-menu promotion and quality investment retain the previous combined budget without duplicating spending.": "季节菜单促销和质量投入沿用此前的合并预算，不重复计算支出。",
    "Quality investment and a modest recurring promotion are within spending limits.": "质量投入和小额经常性促销在支出上限内。",
    "Explicit Central advertising and quality investment fit spending limits; the stated advertising amount controls.": "明确的中区广告和质量投入符合支出上限；以所述广告金额为准。",
    "The seasonal-menu investment and temporary appeal use the stated combined budget without duplicating spending.": "季节菜单投入和临时吸引力使用所述合并预算，不重复计算支出。",
}
PARAM_ZH = {"price": "价格", "hire": "招人", "layoff": "裁员", "hours_delta": "时间", "quality_investment": "质量投入",
            "promotion": "促销", "advertising": "广告", "spend": "spend（总额）", "attractiveness_adjustment": "吸引力",
            "target_district": "目标区", "district": "区", "employees_delta": "员工"}


def money(v):
    return f"{v:,.0f}" if v is not None else "-"


def signed(v):
    return f"{v:+,.0f}" if v is not None else "-"


def params_zh(p):
    if not p:
        return "无"
    parts = []
    for k, v in p.items():
        name = PARAM_ZH.get(k, k)
        if k == "hours_delta":
            parts.append(f"{name} {v:+d}" if isinstance(v, (int, float)) and v else f"{name} {v}")
        elif isinstance(v, (int, float)):
            parts.append(f"{name} {v:,}" if abs(v) >= 100 else f"{name} {v}")
        else:
            parts.append(f"{name} {DIST.get(str(v), v)}")
    return "，".join(parts)


def effects_zh(e):
    if not e:
        return "无"
    out = []
    if e.get("price") is not None:
        out.append(f"价格 {e['price']:g}")
    if e.get("one_off_spend"):
        out.append(f"支出 {e['one_off_spend']:,.0f}")
    if e.get("hours_delta"):
        out.append(f"时间 {e['hours_delta']:+d}")
    if e.get("employees_delta"):
        out.append(f"员工 {e['employees_delta']:+d}")
    if e.get("quality_delta"):
        out.append(f"质量 +{e['quality_delta']:.4f}")
    if e.get("attractiveness_adjustment"):
        out.append(f"吸引力 +{e['attractiveness_adjustment']:g}（仅当月）")
    ad = e.get("advertising")
    if isinstance(ad, dict) and ad.get("spend"):
        out.append(f"广告 {ad['spend']:,.0f} 投{DIST.get(ad.get('district'), ad.get('district'))}")
    return "，".join(out) or "无"


def spec_zh(p):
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
    why = ("把 promotional campaign 当成广告，检查器误判，已修" if "advertising is named" in err and "promotional campaign" in p["action"].lower()
           else "广告有名无金额" if "advertising is named" in err else "促销有名无金额" if "a promotion is named" in err
           else "钱没写用途" if "without a stated purpose" in err else "几个用途一笔钱" if "several purposes" in err
           else "改价没写数" if "price" in err else "加时没写数" if "hours" in err else "人数没写" if "hire" in err else err[:30])
    tail = ("，改了参数后送审" if params_changed else "，只改了措辞后送审" if changed else "，原样重交") + ("，仍标记含糊" if not s.get("ok") else "")
    return f"退回 {s['returned']} 次（{why}）{tail}"


lines = []
A = lines.append
A("# 小镇汉堡店 12 个月联调完整报告（第二轮，joint_12m_v2）")
A("")
A(f"运行日期 2026-11-19；程序版本 {summary.get('version', '0.7.1')}；输出目录 `outputs/v07_smoke/joint_12m_v2`。数据来自 `events.jsonl`、"
  "`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文，原文见同目录 `MONTHLY_REPORT_zh.md`。")
A("")
A("**怎么读数字**：客流 = 当月卖出的份数（一份约等于一位顾客的一餐）；收入 = 客流 × 价格；工资 = 员工数 × 1,250 × 营业小时/12；"
  "租金 = 站点费 × 区位系数；变动成本 = 食材 + 包装 + 其他经营成本（按收入的固定比例）；投入 = 当月一次性支出（质量投入 + 促销 + 广告，广告另列）；"
  "当月净利 = 收入 − 工资 − 租金 − 变动成本 − 投入；月末现金 = 月初现金 + 当月净利。质量上限 1.4；知名度是 0 到 1 的指数，按区记录。")
A("")
A("## 一、五家店的背景")
A("")
A("### 1.1 品牌故事与经营理念")
A("")
for sid in STORES:
    st = next(s for s in w0["stores"] if s["id"] == sid)
    A(f"**{ZH[sid]} {EN[sid]}（{sid}，{DIST[st['district']]}）**  ")
    A(f"经营理念：{PHILOSOPHY[sid]}。  ")
    A(f"品牌故事：{STORY[sid]}  ")
    A(f"老板人格（{PERSONA[sid][0]}，只告诉老板本人，不公开）：{PERSONA[sid][1]}")
    A("")
A("### 1.2 开局条件（引擎读取的值）")
A("")
A("| 店 | 区 | 现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度 本区 / 其他区 | 站点费 × 区系数 = 月租 | 固定成本/月（工资 + 租） | 变动成本率 | 保本销量（份/月） |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
factors = w0["rules"]["district_rent_multiplier"]
for sid in STORES:
    st = next(s for s in w0["stores"] if s["id"] == sid)
    ec = st["economics"]; d = st["district"]
    rent = ec["occupancy_cost_per_month"] * factors[d]
    wages = st["employees"] * 1250
    aw = st["awareness"]; other = [v for k, v in aw.items() if k != d]
    vc = ec["food_cost_rate"] + ec["packaging_cost_rate"] + ec["other_operating_cost_rate"]
    A(f"| {ZH[sid]} | {DIST[d]}（系数 {factors[d]}） | {money(st['cash'])} | {st['price']:g} | {st['employees']} | {st['opening_hours']} | {st['quality']:.2f} | "
      f"{st['reputation']:.2f} | {aw[d]:.2f} / {(f'{min(other):.2f}' if min(other) == max(other) else f'{min(other):.2f}–{max(other):.2f}')} | {ec['occupancy_cost_per_month']:,} × {factors[d]} = {money(rent)} | "
      f"{money(wages + rent)} | {vc:.0%} | {BREAKEVEN[sid]:,} |")
A("")
A("区位租金系数：中 1.25、东 1.05、西 0.95、北 0.90、南 0.85（本版新增）。各店出餐速度（餐/人/天）：王冠 13.2、便士 14.5、炭橡 11.0、快火 16.0、新芽 13.2。")
A("")
A("## 二、逐月记录")
A("")
A("每月两张表。第一张是提案与裁判：老板提了什么、参数是什么、具体性检查器有没有退回、环境 LLM（裁判）怎么判、引擎最终执行了什么。"
  "第二张是经营数字，每项一列。\"知名度变化\"只在有变化时填写。")
A("")
net_matrix = {s: [] for s in STORES}; units_matrix = {s: [] for s in STORES}; cash_matrix = {s: [] for s in STORES}; q_matrix = {s: [] for s in STORES}
tally = {s: {"ok": 0, "rej": 0, "ret": 0, "vague": 0, "inv": 0.0, "ads": 0.0, "rev": 0.0, "net": 0.0} for s in STORES}
prev_ledger = {}
for ev in events:
    m = ev["month"]
    raw = {d["agent_id"]: d for d in ev["adjudication"]["raw_output"]["decisions"]}
    execd = {x["agent_id"]: x for x in ev["executed_actions"]}
    ledger = {r["store_id"]: r for r in ev["ledger"]}
    settle = ev["settlement"]["stores"]
    props = {p["agent_id"]: p for p in ev["proposals"]}
    A(f"### 第 {m} 月")
    A("")
    A("**提案与裁判**")
    A("")
    A("| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |")
    A("|---|---|---|---|---|---|---|")
    for sid in STORES:
        p = props[sid]; d = raw[sid]; x = execd[sid]
        act = ACTION_ZH.get(p["action"], p["action"])
        decision = "通过" if d.get("approved") else "拒绝"
        reason = REASON_ZH.get(d.get("reason", ""), d.get("reason", ""))
        if x["status"] == "executed":
            eff = effects_zh((x.get("executed_action") or {}).get("effects"))
            spent = x.get("cash_spent") or 0
            exe = f"执行：{eff}" if eff != "无" else "执行：无效果（持有）"
            stated = sum(v for k, v in (p.get("parameters") or {}).items() if k in ("quality_investment", "promotion", "advertising") and isinstance(v, (int, float)))
            if spent > stated + 0.5:
                exe += f"。实扣 {money(spent)}，比参数合计 {money(stated)} 多 {money(spent - stated)}（裁判补的促销费）"
            elif "spend" in (p.get("parameters") or {}) and spent < sum(v for v in (p.get("parameters") or {}).values() if isinstance(v, (int, float)) and v >= 100):
                exe += f"。实扣 {money(spent)}（spend 与其他投入被视为同一笔）"
        elif x["status"] == "rejected_by_environment":
            exe = "未执行，整份计划作废，没花钱"
        else:
            exe = x["status"]
        s = p.get("specificity") or {}
        tally[sid]["ok" if d.get("approved") else "rej"] += 1
        tally[sid]["ret"] += 1 if s.get("returned") else 0
        tally[sid]["vague"] += 1 if (s and not s.get("ok")) else 0
        A(f"| {ZH[sid]} | {act} | {params_zh(p.get('parameters'))} | {spec_zh(p)} | {decision} | {reason} | {exe} |")
    A("")
    A("**经营数字**")
    A("")
    A("| 店 | 客流（份） | 收入 | 工资 | 租金 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for sid in STORES:
        r = ledger[sid]; st = settle[sid]
        aw = st.get("awareness") or {}
        ch = [f"{DIST.get(k, k)} {v['before']:.2f}→{v['after']:.2f}" for k, v in aw.items() if isinstance(v, dict) and v.get("before") != v.get("after")]
        pl = prev_ledger.get(sid)
        q = f"{r['quality']:.2f}" + ("（到顶）" if r["quality"] >= 1.4 - 1e-9 and (pl is None or pl["quality"] < 1.4 - 1e-9) else "")
        A(f"| {ZH[sid]} | {r['units_sold']:,.0f} | {money(r['revenue'])} | {money(r['wages'])} | {money(r['occupancy_cost'])} | {money(r['variable_cost'])} | "
          f"{money(r['investment'])} | {money(r['advertising_spend'])} | {signed(r['net_profit'])} | {money(r['ending_cash'])} | {r['price']:g} | {r['employees']} | "
          f"{r['opening_hours']} | {q} | {r['reputation']:.3f} | {'；'.join(ch) or '-'} |")
        net_matrix[sid].append(r["net_profit"]); units_matrix[sid].append(r["units_sold"]); cash_matrix[sid].append(r["ending_cash"]); q_matrix[sid].append(r["quality"])
        tally[sid]["inv"] += r["investment"]; tally[sid]["ads"] += r["advertising_spend"]; tally[sid]["rev"] += r["revenue"]; tally[sid]["net"] += r["net_profit"]
        prev_ledger[sid] = r
    tot_rev = sum(r["revenue"] for r in ledger.values()); tot_net = sum(r["net_profit"] for r in ledger.values()); tot_units = sum(r["units_sold"] for r in ledger.values())
    pub = ev["adjudication"].get("public_explanation") or ""
    A("")
    A(f"全镇本月：五店客流合计 {tot_units:,.0f} 份，收入合计 {money(tot_rev)}，净利合计 {signed(tot_net)}。")
    A("")
A("## 三、全年结果")
A("")
A("### 3.1 汇总")
A("")
A("| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 | 上一轮累计净利 |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for sid in STORES:
    t = tally[sid]; r = prev_ledger[sid]; st0 = next(s for s in w0["stores"] if s["id"] == sid)
    A(f"| {ZH[sid]} | {PERSONA[sid][0]} | {signed(t['net'])} | {money(r['ending_cash'])} | {money(st0['cash'])} | {money(t['rev'])} | {money(t['inv'])} | {money(t['ads'])} | "
      f"{t['ok']} | {t['rej']} | {t['ret']} | {t['vague']} | {r['price']:g} | {r['employees']} / {r['opening_hours']} | {r['quality']:.2f} | {money(HOLD[sid])} | {signed(RUN1[sid])} |")
town = sum(t["net"] for t in tally.values())
A(f"| **全镇** | | **{signed(town)}** | {money(sum(prev_ledger[s]['ending_cash'] for s in STORES))} | {money(sum(s['cash'] for s in w0['stores']))} | "
  f"{money(sum(t['rev'] for t in tally.values()))} | {money(sum(t['inv'] for t in tally.values()))} | {money(sum(t['ads'] for t in tally.values()))} | "
  f"{sum(t['ok'] for t in tally.values())} | {sum(t['rej'] for t in tally.values())} | {sum(t['ret'] for t in tally.values())} | {sum(t['vague'] for t in tally.values())} | | | | "
  f"{money(324727)} | {signed(sum(RUN1.values()))} |")
A("")
A("\"持有不动能赚\"是同一世界里五家店都不采取任何行动时各自 12 个月的累计净利（`outputs/v07_baselines_v071/BASELINES.md`）。"
  "\"上一轮\"是 2026-11-18 用检查器第一版跑的同配置运行（`outputs/v07_smoke/joint_12m`）。")
A("")


def matrix(title, data, fmt):
    A(f"### {title}")
    A("")
    A("| 店 | " + " | ".join(f"第 {i} 月" for i in range(1, 13)) + " |")
    A("|---|" + "---|" * 12)
    for sid in STORES:
        A(f"| {ZH[sid]} | " + " | ".join(fmt(v) for v in data[sid]) + " |")
    A("")


matrix("3.2 当月净利逐月", net_matrix, signed)
matrix("3.3 客流（份）逐月", units_matrix, lambda v: f"{v:,.0f}")
matrix("3.4 月末现金逐月", cash_matrix, money)
matrix("3.5 质量逐月（上限 1.4）", q_matrix, lambda v: f"{v:.2f}")
A("### 3.6 这轮看到的现象")
A("")
A("1. **全镇 +26,541，比持有不动少 298k。** 五家都低于各自的持有值，最好的快火 +33,958 也只有持有值 77,062 的一半。原因和上一轮相同：五家同步把质量投到 1.4 上限，顾客按相对吸引力选店，同步提质互相抵消，各店客流全年几乎不动，但每月投入是真金白银。")
A("2. **快火是唯一逐月改善的店。** 第 3 月起每月中区广告 2,000 + 质量 3,000，员工 6 人、营业 14 小时全年不动，中区知名度 0.45→0.95，客流 2,277→2,498，月净利 1,903→3,612。它也是本轮唯一持续投广告的店。")
A("3. **炭橡连续 7 个月被拒。** 第 5 月营业时间到 18 小时上限后，第 6 到 12 月每月仍要 +2 小时，裁判每月拒绝、整份作废，推理里写\"尽管之前被拒……\"但参数不改。后 7 个月一分钱没投，净利仍从 −1,209 滑到 −2,773：18 小时的工资 13,125 压着，对手质量追平后它的高价失去支撑，客流 1,549→1,377。")
A("4. **王冠被检查器退回 10 次。** 第 3 到 12 月它都写\"定向促销\"但只给了吸引力 0.05、没给促销金额，检查器每月退回两次，它原样重交；裁判每月替它定了 1,000 促销费，所以实扣 4,000 而参数只写了 3,000。")
A("5. **便士提价两次后固定一套。** 11→12→12.5 后每月质量 5,000 + 促销 2,000，客流从 2,001 回升到 2,444，第 8 月起月净利转正，但前 7 个月的亏损让全年 −2,494。")
A("6. **新芽的 spend 5,000 + 质量 5,000。** 裁判认定两者是同一笔 5,000，没有重复扣款。它在中区却全年没投广告（知名度 0.40 全年不变），这和\"竞争型\"人格和上一轮（每月中区广告 3,000）不同，说明单轮采样差异很大。")
A("7. **没有店降价、裁员、缩短时间或招人；没有合同、招揽、收购。** 老板模型 Qwen3-8B 对检查器退回 12 次里 11 次原样重交，对裁判拒绝 9 次全部原样重交。")
A("")
A("### 3.7 运行配置")
A("")
st = meta.get("llm_stats") or {}
rm, em = st.get("role_model", {}), st.get("environment_model", {})
A(f"- 命令：`{meta.get('command', '')}`")
A(f"- 老板模型 {meta.get('role_model')}（本地），{rm.get('calls')} 次调用，{rm.get('failures')} 次失败；裁判 {meta.get('env_model')}（经 OpenRouter，effort {em.get('reasoning_effort')}），"
  f"{em.get('calls')} 次调用，{em.get('failures')} 次失败，实际扣费 {em.get('cost_usd_reported', 0):.3f} 美元；用时 {meta.get('duration_seconds', 0) / 60:.0f} 分钟。")
A(f"- 规则：plan_detail {meta.get('plan_detail')}；质量投入 {meta.get('quality_investment_mode')}；区位租金系数 {json.dumps(meta.get('district_rent_multiplier'))}；景气 {meta.get('env_shocks_source')}（本轮无冲击事件）。")
A(f"- 统计：{json.dumps(summary.get('counts'), ensure_ascii=False)}")
A("")
A("## 四、我的总结")
A("")
A("**发现了什么**")
A("")
A("1. 两轮 12 个月都输给\"什么都不做\"（−57k 和 +27k，对 +325k）。根源不是某家店犯错，而是规则下的集体行为：五家店都把钱投进质量，质量是相对的，大家一起提升等于谁都没提升，投入却是真的。oracle 在同一世界的做法（定价、传单、合同、裁 1 人、不投质量）说明规则本身有赢法，老板模型没找到。")
A("2. 本轮唯一真正起作用的措施是快火的中区广告：知名度是少数不会被对手抵消的变量（广告只提高自己在某区的知名度），所以持续投广告的店是唯一客流和净利同步上升的店。这是一个可以验证的假设：知名度差距比质量差距更能换来客流。")
A("3. 裁判（gpt-6.1-sol）两轮 24 次调用零错误，拒绝理由全部正确，并且会用小镇规则解释自己的决定。它的两处\"越权\"（替王冠定 1,000 促销费、把 spend 和质量投入合成一笔）都是在老板计划含糊时替老板做了决定，方向合理但不在老板授权之内。")
A("4. 老板模型（Qwen3-8B，温度 0.2）几乎不响应反馈：检查器退回 12 次改 1 次，裁判拒绝 9 次改 0 次，连续 7 个月要求同一个被拒的加时。它在推理里承认被拒，但输出的 JSON 参数不变。五家店从第 3 月起计划基本冻结。")
A("5. 人格痕迹两轮一致（保守型小步、激进型固定高投入、长期型\"支撑高端定价\"），但同一人格两轮的具体做法差别很大（新芽上轮每月投广告，本轮一次没投），说明单轮差异主要来自采样，不能据此下结论。")
A("")
A("**值得后续探索**")
A("")
A("1. 把\"相对吸引力\"的后果直接告诉老板：现在的账本只显示自己的质量上升，看不到对手同步上升，所以老板会把\"客流没变\"归因于投入不够而不是互相抵消。小镇公告里加一行各店质量或吸引力的排名，看老板是否停止无效投入。")
A("2. 让反馈真正进入决策：对被拒或被退回的计划，下月提示里把上月的拒绝理由放在最前面并要求老板先说明改了什么，或者在温度上做对照（0.2 对 0.7），看重交率是模型能力问题还是采样问题。")
A("3. 矩阵实验（A–E）才能分离人格、经济条件和区位的作用。两轮单次运行已经把流程和检查器跑通，矩阵的边际成本约每轮 0.36 美元。")
A("4. 营业时间模型太粗：现在只有一个 12 到 18 小时的长度，工资随小时数线性上涨，顾客不分时段。更细的模型（一天中的用餐高峰、按小时排班和付薪、水电随营业时长）会让\"加时\"成为有取舍的决策，而不是现在这样只增加工资。")
A("5. 用大模型当老板做一次对照（同一世界、同一提示词），区分\"规则下没有好策略\"和\"8B 模型找不到好策略\"。")
A("")
A("**问题与风险**")
A("")
A("1. 裁判替老板补金额的行为还在：检查器能退回含糊计划，但老板原样重交后计划照样送审，裁判仍会补数。要么把\"仍含糊\"的计划在送审前改成持有，要么让裁判对没写金额的措施一律不给效果。两种都改变规则，等用户决定。")
A("2. 具体性检查器用词表判断，仍可能误判（本轮 promotional campaign 一例，已修）；每次新运行后要复查退回记录。")
A("3. 质量到顶后的无效投入（王冠、便士、新芽第 11、12 月，上轮炭橡 8 个月）说明老板不理解上限；提示词里没有写明质量上限 1.4，是否该告诉老板是规则披露问题，等用户决定。")
A("4. 两轮之间同时改了检查器规则和裁判提示词措辞，并且老板采样不固定，所以两轮的经济结果差异（+84k）不能归因于任何一个改动。")
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
missing_a = {p["action"] for ev in events for p in ev["proposals"]} - set(ACTION_ZH)
missing_r = {d.get("reason") for ev in events for d in ev["adjudication"]["raw_output"]["decisions"]} - set(REASON_ZH)
print("wrote", OUT, len("\n".join(lines)), "chars; untranslated actions", len(missing_a), "reasons", len(missing_r))
