"""Collect every model text of a run that FULL_REPORT_zh.md renders (owners' actions and reasoning, the judge's reasons,
checks, condition notes and announcements, lessons, verdict evidence, rewritten card sections) into a translation
skeleton keyed by the original text, merging what an existing translations file already has.

    python report_texts.py outputs/v09_dc/run4_card_high_6m                       # writes <run>/translations_todo.json
    python report_texts.py RUN_DIR --existing RUN_DIR/translations_zh.json         # only the texts still untranslated

The skeleton's groups are the ones v07_full_report.py reads: 'actions', 'reasons' (judge reasons, checks, condition
notes and announcements), 'reflections' (lessons, verdict evidence, rewritten sections). Fill the empty strings with
the Chinese text and save the result as translations_zh.json."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def collect(run: Path) -> dict:
    events = [json.loads(l) for l in (run / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    out = {"actions": {}, "reasons": {}, "reflections": {}}

    def add(group: str, text) -> None:
        t = str(text or "").strip()
        if t:
            out[group].setdefault(t, "")

    for e in events:
        adj = e["adjudication"]
        for p in e["proposals"]:
            add("actions", p.get("action"))
            add("reasons", p.get("reasoning"))
            d = (adj.get("decisions") or {}).get(p["agent_id"]) or {}
            add("reasons", d.get("reason"))
            add("reasons", d.get("environment_check"))
        add("reasons", adj.get("public_explanation"))
        add("reasons", (adj.get("macro_shock") or {}).get("note"))
        for sh in (adj.get("district_shocks") or {}).values():
            add("reasons", (sh or {}).get("note"))
        add("reasons", ((e.get("cost_index_applied") or {}).get("note")))
        for r in (e.get("reflections") or {}).values():
            add("reflections", r.get("lesson"))
            add("reflections", r.get("playbook"))
            for v in r.get("ledger_review") or []:
                add("reflections", v.get("evidence"))
            for text in (r.get("sections_written") or {}).values():
                add("reflections", text)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--existing", default=None, help="a translations_zh.json whose entries are kept; only missing texts are listed")
    ap.add_argument("--out", default="translations_todo.json")
    a = ap.parse_args()
    run = Path(a.run_dir)
    todo = collect(run)
    existing = json.loads(Path(a.existing).read_text(encoding="utf-8")) if a.existing else {}
    counts = {}
    for group, items in todo.items():
        have = existing.get(group) or {}
        for k in list(items):
            if have.get(k):
                del items[k]
        counts[group] = (len(items), sum(len(k) for k in items))
    (run / a.out).write_text(json.dumps(todo, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", (run / a.out).as_posix(), "| untranslated (items, chars):", counts)


if __name__ == "__main__":
    main()
