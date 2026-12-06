"""Compact analysis dump of a run (judge conditions, store-month table, M1 reasoning, reads, verdicts, totals)."""
import csv, json, sys
from pathlib import Path
run = Path(sys.argv[1]); part = sys.argv[2] if len(sys.argv) > 2 else "A"
ev = [json.loads(l) for l in (run/"events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
led = list(csv.DictReader(open(run/"financial_ledger.csv", encoding="utf-8")))
hold = list(csv.DictReader(open(run/"hold_same_conditions_ledger.csv", encoding="utf-8")))
S = ["MCD-1", "MCD-2", "MCD-3", "MCD-4", "MCD-5"]
def pick(t, m, s): return next(r for r in t if int(float(r["month"])) == m and r["store_id"] == s)
def f(x): return float(x or 0)
def cut(s, n): s = str(s or "").replace("\n", " "); return s if len(s) <= n else s[:n] + "…"
out = []
P = out.append
if part == "A":
    P("== A. judge conditions per month ==")
    for e in ev:
        a = e["adjudication"]; m = e["month"]
        ms = a.get("macro_shock") or {}; ds = a.get("district_shocks") or {}; ci = a.get("cost_index") or {}
        P(f"M{m} macro x{ms.get('economic_index_multiplier')} | districts " + ", ".join(f"{k}:{v.get('demand_multiplier')}" for k, v in ds.items())
          + f" | cost food {ci.get('food')} wages {ci.get('wages')} | market {f(e.get('market_total_budget')):,.0f} rev {f(e.get('total_revenue')):,.0f} turned_away {json.dumps(e.get('turned_away'))[:80]}")
        P("  macro note: " + cut(ms.get("note"), 260))
        P("  cost note: " + cut(ci.get("note"), 200))
        P("  public: " + cut(a.get("public_explanation"), 420))
        P("  briefing: " + cut((e.get("briefing") or {}).get("text"), 300))
    P("")
    P("== B. store-month table: price emp hours window | units rev wages invest ads net | hold_net diff | load turned_away quality cash ==")
    for s in S:
        P(f"-- {s}")
        for m in range(1, 13):
            r = pick(led, m, s); h = pick(hold, m, s)
            P(f"M{m:2d} p{f(r['price']):5.2f} e{int(f(r['employees'])):2d} h{int(f(r['opening_hours'])):2d} {int(f(r['open_from'])):02d}-{int(f(r['open_to'])):02d} | u{f(r['units_sold']):8,.0f} rev{f(r['revenue']):9,.0f} w{f(r['wages']):8,.0f} inv{f(r['investment']):7,.0f} ads{f(r['advertising_spend']):6,.0f} net{f(r['net_profit']):9,.0f} | hold{f(h['net_profit']):9,.0f} d{f(r['net_profit'])-f(h['net_profit']):+9,.0f} | load {f(r['service_load']):.2f} ta{f(r['units_turned_away']):6,.0f} q{f(r['quality']):.3f} cash{f(r['ending_cash']):10,.0f}")
    P("")
    P("== F. totals ==")
    for s in S:
        rr = [f(pick(led, m, s)["net_profit"]) for m in range(1, 13)]; hh = [f(pick(hold, m, s)["net_profit"]) for m in range(1, 13)]
        P(f"{s} 12m {sum(rr):+,.0f} hold {sum(hh):,.0f} diff {sum(rr)-sum(hh):+,.0f} | H1 diff {sum(rr[:6])-sum(hh[:6]):+,.0f} H2 diff {sum(rr[6:])-sum(hh[6:]):+,.0f} | invest {sum(f(pick(led,m,s)['investment']) for m in range(1,13)):,.0f} ads {sum(f(pick(led,m,s)['advertising_spend']) for m in range(1,13)):,.0f} turned_away {sum(f(pick(led,m,s)['units_turned_away']) for m in range(1,13)):,.0f} wages {sum(f(pick(led,m,s)['wages']) for m in range(1,13)):,.0f} hold_wages {sum(f(pick(hold,m,s)['wages']) for m in range(1,13)):,.0f} rev {sum(f(pick(led,m,s)['revenue']) for m in range(1,13)):,.0f} hold_rev {sum(f(pick(hold,m,s)['revenue']) for m in range(1,13)):,.0f}")
    tr = [sum(f(pick(led, m, s)["net_profit"]) for s in S) for m in range(1, 13)]
    th = [sum(f(pick(hold, m, s)["net_profit"]) for s in S) for m in range(1, 13)]
    P("town monthly diff: " + ", ".join(f"M{m}:{a-b:+,.0f}" for m, a, b in zip(range(1, 13), tr, th)))
    c = 0; cs = []
    for a, b in zip(tr, th): c += a - b; cs.append(c)
    P("town cumulative: " + ", ".join(f"M{m}:{v:+,.0f}" for m, v in zip(range(1, 13), cs)))
    P(f"town run {sum(tr):,.0f} hold {sum(th):,.0f} diff {sum(tr)-sum(th):+,.0f} ({(sum(tr)/sum(th)-1)*100:+.1f}%) | H1 {sum(tr[:6])-sum(th[:6]):+,.0f} ({(sum(tr[:6])/sum(th[:6])-1)*100:+.1f}%) H2 {sum(tr[6:])-sum(th[6:]):+,.0f} ({(sum(tr[6:])/sum(th[6:])-1)*100:+.1f}%)")
    P("town hold monthly: " + ", ".join(f"M{m}:{v:,.0f}" for m, v in zip(range(1, 13), th)))
    P("town run monthly: " + ", ".join(f"M{m}:{v:,.0f}" for m, v in zip(range(1, 13), tr)))
    # token / cost stats per month from llm_call usage
    md = json.load(open(run/"run_metadata.json", encoding="utf-8"))
    P("llm_stats: " + json.dumps(md.get("llm_stats"), ensure_ascii=False))
    for e in ev:
        lc = (e["adjudication"].get("llm_call") or {})
        att = (lc.get("attempts") or [{}])[0]
        inner = (att.get("attempts") or [{}])[0] if isinstance(att, dict) else {}
        P(f"judge M{e['month']} usage {json.dumps(inner.get('usage'))} latency {inner.get('latency_seconds') or inner.get('latency')}")
elif part == "C":
    P("== C. month-1 proposals (action + reasoning) and judge reasons ==")
    e = ev[0]
    for p in e["proposals"]:
        P(f"-- {p['agent_id']} action: {cut(p.get('action'), 700)}")
        P(f"   params: {json.dumps(p.get('parameters'), ensure_ascii=False)[:300]}")
        P(f"   reasoning: {cut(p.get('reasoning'), 900)}")
        d = e["adjudication"]["decisions"][p["agent_id"]]
        P(f"   judge: {cut(d.get('reason'), 500)}")
        P(f"   effects: {json.dumps(d.get('effects'), ensure_ascii=False)[:300]}")
    P("")
    P("== D. read rounds ==")
    for e in ev:
        for s, r in (e.get("reflections") or {}).items():
            for stage in ("review", "update", "plan"):
                blk = r.get(stage) or {}
                rr = blk.get("read_round") or blk.get("reads") or blk.get("_requested_reads")
                if rr: P(f"M{e['month']} {s} {stage}: {json.dumps(rr, ensure_ascii=False)[:600]}")
        for p in e["proposals"]:
            rr = p.get("read_round") or p.get("reads")
            if rr: P(f"M{e['month']} {p['agent_id']} plan: {json.dumps(rr, ensure_ascii=False)[:600]}")
    # fall back: scan prompts.jsonl for read_round entries
    n = 0
    for l in (run/"prompts.jsonl").read_text(encoding="utf-8").splitlines():
        if '"read_round"' in l or "read_round" in l[:400]:
            j = json.loads(l); n += 1
            P(f"prompts.jsonl read_round: month {j.get('month')} agent {j.get('agent_id')} stage {j.get('stage') or j.get('kind')} reads {json.dumps(j.get('reads') or j.get('read') or j.get('requested_reads'), ensure_ascii=False)[:400]} why {cut(j.get('why'), 300)}")
    P(f"(prompts.jsonl read_round lines: {n})")
elif part == "E":
    P("== E. ledger verdicts (month store id verdict evidence) ==")
    for e in ev:
        for s, r in (e.get("reflections") or {}).items():
            for v in r.get("ledger_review") or []:
                P(f"M{e['month']} {s} {v.get('id')} {v.get('verdict')}: {cut(v.get('evidence'), 230)}")
    P("")
    P("== E2. lessons ==")
    for e in ev:
        for s, r in (e.get("reflections") or {}).items():
            P(f"M{e['month']} {s}: {cut(r.get('lesson'), 330)}")
elif part == "G":
    P("== G. judge reasons per store-month (short) + month-12 cards ==")
    for e in ev[1:]:
        for s in S:
            d = e["adjudication"]["decisions"].get(s) or {}
            P(f"M{e['month']} {s}: {cut(d.get('reason'), 260)}")
    for s in S:
        c = json.load(open(run/"restaurants"/s/"card.json", encoding="utf-8"))
        P(f"-- card {s}: " + json.dumps(c, ensure_ascii=False)[:2500])
text = "\n".join(out)
mode = "w" if part == "A" else "a"
with open(run/"analysis_dump.txt", mode, encoding="utf-8") as fh: fh.write(text + "\n\n")
print(text)
