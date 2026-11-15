"""Cross-generation playbook inheritance (v0.6.3): selection on the restaurants' own written strategies.

Generation 0 runs the chosen condition (with --reflection) for several seeds. The playbooks written by the most
profitable restaurants are then handed to the next generation's restaurants as their initial playbooks
(`--playbook-file`), and so on. Nothing else is inherited: the world, the prompts and the seeds are the same, so a
change between generations comes only from the inherited text. This is "evolution" in the selection-plus-
inheritance sense and does not depend on long in-context reasoning.

Usage:
  python run_generations.py --out outputs/generations --generations 3 --seeds 1 2 3 --months 12 \\
        --disclosure hidden --role-model ... --env-model ... [--inherit best|ranked] [--top 1] [--dry-run]
Each run lives in <out>/gen<g>_s<seed>/ (resumable, skipped when finished). After the last generation
evolution_metrics.py writes <out>/GENERATIONS_REPORT.md (one condition per generation) and the lineage of every
inherited playbook is kept in <out>/lineage.json. LLM runs need OPENAI_API_KEY / OPENAI_BASE_URL in the environment.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import run_evolution as rev

HERE = Path(__file__).resolve().parent
PY = sys.executable


def best_playbooks(run_dirs: list[Path], top: int) -> list[dict]:
    """Playbooks of the `top` most profitable restaurants across the generation's runs (cumulative profit)."""
    cands = []
    for d in run_dirs:
        ck_path, sm_path = d / "checkpoint.json", d / "summary.json"
        if not ck_path.exists() or not sm_path.exists():
            continue
        ck = json.loads(ck_path.read_text(encoding="utf-8"))
        sm = json.loads(sm_path.read_text(encoding="utf-8"))
        for st in sm["stores"]:
            pb = ((ck.get("notes") or {}).get(st["id"]) or {}).get("playbook", "")
            if pb:
                cands.append({"run": d.name, "store_id": st["id"], "cumulative_profit": st["cumulative_profit"],
                              "cash": st["cash"], "playbook": pb})
    cands.sort(key=lambda c: (-c["cumulative_profit"], c["run"], c["store_id"]))
    return cands[:top]


def playbook_file(selected: list[dict], mode: str, out: Path) -> Path:
    if mode == "best":
        spec = {"*": selected[0]["playbook"]} if selected else {}
    else:                                                  # ranked: the i-th best playbook goes to MCD-(i+1), cycling
        spec = {f"MCD-{i + 1}": selected[i % len(selected)]["playbook"] for i in range(5)} if selected else {}
    out.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="outputs/generations")
    ap.add_argument("--generations", type=int, default=3)
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--months", type=int, default=12)
    ap.add_argument("--top", type=int, default=1, help="how many of the best restaurants' playbooks to inherit")
    ap.add_argument("--inherit", choices=["best", "ranked"], default="best",
                    help="best: every restaurant starts from the single best playbook; ranked: the top playbooks are "
                         "handed to MCD-1.. in rank order")
    ap.add_argument("--disclosure", default="hidden")
    ap.add_argument("--env-style", default="descriptive")
    ap.add_argument("--env-kind", default="hybrid_env")
    ap.add_argument("--role-model", default=None)
    ap.add_argument("--env-model", default=None)
    ap.add_argument("--timeout", type=float, default=300)
    ap.add_argument("--mode", default=None, help="mock for a dry pipeline check (no model)")
    ap.add_argument("--role-policy", default=None)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    out_root = HERE / a.out if not Path(a.out).is_absolute() else Path(a.out)
    out_root.mkdir(parents=True, exist_ok=True)
    base_args = {"disclosure": a.disclosure, "env_style": a.env_style, "env_kind": a.env_kind, "role_model": a.role_model,
                 "env_model": a.env_model, "timeout": a.timeout, "reflection": True}
    if a.mode:
        base_args["mode"] = a.mode
    if a.role_policy:
        base_args["role_policy"] = a.role_policy
    lineage_path = out_root / "lineage.json"
    lineage = json.loads(lineage_path.read_text(encoding="utf-8")) if lineage_path.exists() else []
    all_dirs = []
    for g in range(a.generations):
        args = dict(base_args)
        if g > 0:
            pb = out_root / f"playbooks_gen{g}.json"
            if not pb.exists():
                prev = [out_root / f"gen{g - 1}_s{seed}" for seed in a.seeds]
                selected = best_playbooks(prev, a.top)
                if not selected:
                    print(f"[gen {g}] no playbooks found in generation {g - 1}; stopping")
                    break
                playbook_file(selected, a.inherit, pb)
                lineage.append({"generation": g, "inherit": a.inherit, "selected": selected,
                                "written_at_utc": datetime.now(timezone.utc).isoformat()})
                lineage_path.write_text(json.dumps(lineage, indent=2, ensure_ascii=False), encoding="utf-8")
                print(f"[gen {g}] inherited playbook(s) from " + ", ".join(f"{s['run']}/{s['store_id']} ({s['cumulative_profit']:,.0f})" for s in selected))
            args["playbook_file"] = str(pb)
        for seed in a.seeds:
            out = out_root / f"gen{g}_s{seed}"
            all_dirs.append(out)
            done = rev.months_done(out)
            if done >= a.months and (out / "summary.json").exists():
                print(f"[skip] {out.name}")
                continue
            resume = 0 < done < a.months
            cmd = rev.build_cmd(args, a.months - done if resume else a.months, seed, out, resume)
            print(f"[run] {out.name}: {' '.join(cmd[1:])}")
            if a.dry_run:
                continue
            out.mkdir(parents=True, exist_ok=True)
            t0 = time.perf_counter()
            with (out / "console.txt").open("a", encoding="utf-8") as console:
                rc = subprocess.run(cmd, cwd=str(HERE), stdout=console, stderr=subprocess.STDOUT).returncode
            print(f"      -> rc {rc} in {time.perf_counter() - t0:.0f} s")
            if rc != 0:
                print("run failed; stopping")
                return
            subprocess.run([PY, "decision_value.py", str(out)], cwd=str(HERE), capture_output=True, text=True)
        if a.dry_run and g + 1 < a.generations:
            print(f"[dry-run] generation {g + 1} would inherit from generation {g}")
            break
    if a.dry_run:
        return
    finished = [d for d in all_dirs if (d / "summary.json").exists()]
    if finished:
        subprocess.run([PY, "evolution_metrics.py", *map(str, finished), "--md", str(out_root / "GENERATIONS_REPORT.md"),
                        "--json", str(out_root / "metrics.json")], cwd=str(HERE))
        print(f"report: {out_root / 'GENERATIONS_REPORT.md'}")


if __name__ == "__main__":
    main()
