"""Run the business-evolution experiment matrix: conditions x seeds, resumable, then metrics (v0.6.1).

Usage:
  python run_evolution.py --config evolution_config.json --out outputs/evolution [--seeds 1 2 3] [--months 24]
                          [--only LABEL ...] [--dry-run] [--metrics-only]

The config lists conditions as {"label": ..., "args": {town.py options}}; "common" holds options shared by all
(months, env_style, role_model, env_model, timeout, base_url ...). Each run lives in <out>/<label>_s<seed>/ and is
started as its own `python town.py` process (console in console.txt). A run whose summary.json already has the
target number of months is skipped; one with a checkpoint short of it is continued with --resume. After every run
decision_value.py writes decision_values.csv. Finally evolution_metrics.py writes <out>/EVOLUTION_REPORT.md and
metrics.json. LLM runs need OPENAI_API_KEY / OPENAI_BASE_URL in the environment (never in the config).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
FLAGS = {"disclosure": "--disclosure", "env_style": "--env-style", "env_kind": "--env-kind", "role_model": "--role-model",
         "env_model": "--env-model", "base_url": "--base-url", "timeout": "--timeout", "max_retries": "--max-retries",
         "scenario": "--scenario", "role_policy": "--role-policy", "playbook_file": "--playbook-file",
         "bankruptcy_limit": "--bankruptcy-limit", "actions": "--actions", "mode": "--mode",
         "history_months": "--history-months", "role_temperature": "--role-temperature",
         "role_max_tokens": "--role-max-tokens", "role_think_budget": "--role-think-budget",
         "oracle_horizon": "--oracle-horizon",
         # v0.7
         "restaurant_profiles": "--restaurant-profiles", "profile_rotation": "--profile-rotation",
         "owner_profiles": "--owner-profiles", "personality_mode": "--personality-mode",
         "personality_rotation": "--personality-rotation", "feedback_mode": "--feedback-mode",
         "distance_decay": "--distance-decay", "quality_mode": "--quality-mode", "env_shocks": "--env-shocks",
         "env_fallback": "--env-fallback", "role_base_url": "--role-base-url", "env_base_url": "--env-base-url",
         "env_api": "--env-api", "env_reasoning_effort": "--env-reasoning-effort",
         "env_max_output_tokens": "--env-max-output-tokens", "api_budget_usd": "--api-budget-usd",
         "plan_detail": "--plan-detail", "hours_model": "--hours-model", "role_fallback": "--role-fallback"}
SWITCHES = {"reflection": "--reflection", "reveal_scenario": "--reveal-scenario", "json_mode": "--json-mode",
            "role_think": "--role-think", "brand_stories": "--brand-stories", "allow_remote_role": "--allow-remote-role"}


def expand_conditions(conditions: list[dict]) -> list[dict]:
    """v0.7: a condition with "rotations": [0, 1, ...] becomes one condition per rotation (label_r<k>, personality_rotation k);
    "profile_rotations" does the same for the restaurant profiles (label_p<k>)."""
    out = []
    for cond in conditions:
        rots = cond.get("rotations")
        prots = cond.get("profile_rotations")
        if not rots and not prots:
            out.append(cond)
            continue
        for r in (rots or [None]):
            for p in (prots or [None]):
                label = cond["label"] + (f"_r{r}" if r is not None else "") + (f"_p{p}" if p is not None else "")
                args = dict(cond.get("args", {}))
                if r is not None:
                    args["personality_rotation"] = r
                if p is not None:
                    args["profile_rotation"] = p
                out.append({"label": label, "args": args})
    return out


def build_cmd(args: dict, months: int, seed: int, out: Path, resume: bool) -> list[str]:
    cmd = [PY, "town.py", "--months", str(months), "--seed", str(seed), "--output-dir", str(out), "--quiet"]
    if "mode" not in args:
        cmd += ["--mode", "llm" if not args.get("role_policy") else "mock"]
    for key, flag in FLAGS.items():
        if args.get(key) not in (None, "", False) or (key in ("profile_rotation", "personality_rotation") and args.get(key) == 0):
            cmd += [flag, str(args[key])]
    for key, flag in SWITCHES.items():
        if args.get(key):
            cmd.append(flag)
    if resume:
        cmd.append("--resume")
    return cmd


def months_done(out: Path) -> int:
    ck = out / "checkpoint.json"
    if not ck.exists():
        return 0
    try:
        return int(json.loads(ck.read_text(encoding="utf-8"))["world"]["month"])
    except (ValueError, KeyError, json.JSONDecodeError):
        return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(HERE / "evolution_config.json"))
    ap.add_argument("--out", default="outputs/evolution")
    ap.add_argument("--seeds", type=int, nargs="*", default=None)
    ap.add_argument("--months", type=int, default=None)
    ap.add_argument("--only", nargs="*", default=None, help="condition labels to run")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--metrics-only", action="store_true")
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))
    common = dict(cfg.get("common", {}))
    months = a.months or int(common.pop("months", 24))
    seeds = a.seeds if a.seeds is not None else list(cfg.get("seeds", [1, 2, 3, 4, 5]))
    out_root = HERE / a.out if not Path(a.out).is_absolute() else Path(a.out)
    out_root.mkdir(parents=True, exist_ok=True)
    conditions = [c for c in expand_conditions(cfg["conditions"]) if not a.only or c["label"] in a.only
                  or any(c["label"].startswith(o + "_") for o in a.only)]
    log_path = out_root / "runner_log.jsonl"
    run_dirs = []
    for cond in conditions:
        args = {**common, **cond.get("args", {})}
        for seed in seeds:
            out = out_root / f"{cond['label']}_s{seed}"
            run_dirs.append(out)
            done = months_done(out)
            if a.metrics_only:
                continue
            if done >= months and (out / "summary.json").exists():
                print(f"[skip] {out.name}: {done} months done")
                continue
            resume = 0 < done < months
            cmd = build_cmd(args, months - done if resume else months, seed, out, resume)
            print(f"[run] {out.name}: {' '.join(cmd[1:])}")
            if a.dry_run:
                continue
            out.mkdir(parents=True, exist_ok=True)
            t0 = time.perf_counter()
            with (out / "console.txt").open("a", encoding="utf-8") as console:
                rc = subprocess.run(cmd, cwd=str(HERE), stdout=console, stderr=subprocess.STDOUT).returncode
            entry = {"run": out.name, "cmd": cmd[1:], "returncode": rc, "seconds": round(time.perf_counter() - t0, 1),
                     "finished_at_utc": datetime.now(timezone.utc).isoformat()}
            if rc == 0:
                dv = subprocess.run([PY, "decision_value.py", str(out)], cwd=str(HERE), capture_output=True, text=True)
                entry["decision_value_rc"] = dv.returncode
                if dv.returncode != 0:
                    entry["decision_value_error"] = (dv.stdout + dv.stderr)[-500:]
            with log_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry) + "\n")
            print(f"      -> rc {rc} in {entry['seconds']} s")
    if a.dry_run:
        return
    finished = [d for d in run_dirs if (d / "summary.json").exists()]
    if not finished:
        print("no finished runs; no report")
        return
    cmd = [PY, "evolution_metrics.py", *map(str, finished), "--md", str(out_root / "EVOLUTION_REPORT.md"),
           "--json", str(out_root / "metrics.json")]
    rc = subprocess.run(cmd, cwd=str(HERE)).returncode
    print(f"metrics rc {rc}; report: {out_root / 'EVOLUTION_REPORT.md'}")


if __name__ == "__main__":
    main()
