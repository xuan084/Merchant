"""Show the exact prompts, raw model outputs and verdicts of a finished llm-mode run.

Usage:
  python show_prompts.py <run_dir>                          # index: months, agents, verification status
  python show_prompts.py <run_dir> --month 3 --agent MCD-5  # one restaurant call (all attempts)
  python show_prompts.py <run_dir> --month 3 --agent env    # the environment adjudication call
  python show_prompts.py <run_dir> --dump                   # write <run_dir>/prompts/month_XX_<agent>.md for all
  python show_prompts.py <run_dir> --freeze                 # write prompts.jsonl from a verified reconstruction (same code version only)

Runs made with v0.3.1+ carry ``prompts.jsonl`` (every attempt verbatim, including retries). Older runs are
reconstructed by replaying ``WorldEngine.begin_month`` on ``initial_world.json`` / ``snapshots.jsonl`` and the
agents' private memory from ``events.jsonl``; the rebuilt snapshot is checked against the ``snapshot_hash``
recorded in ``events.jsonl`` (v0.3.0 runs, whose snapshot still carried the scenario name, are rebuilt in
that layout). Only the standard library and town.py are used.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import town  # noqa: E402

PROPOSAL_KEYS = ("agent_id", "month", "action", "parameters", "reasoning", "expected_effect", "action_type")
ENV_ALIASES = {"env", "environment", "env_model", "environment_model"}


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def fence(obj, lang="json") -> str:
    text = obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=2)
    return f"```{lang}\n{text}\n```"


class Run:
    def __init__(self, run_dir: str):
        self.dir = Path(run_dir)
        self.initial = json.loads((self.dir / "initial_world.json").read_text(encoding="utf-8"))
        self.worlds = read_jsonl(self.dir / "snapshots.jsonl")        # world state AFTER each month
        self.events = read_jsonl(self.dir / "events.jsonl")
        meta_path = self.dir / "run_metadata.json"
        self.meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        summary_path = self.dir / "summary.json"
        self.summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}
        log_path = self.dir / "prompts.jsonl"
        self.logged = read_jsonl(log_path) if log_path.exists() else []
        self.months = len(self.events)
        self.version = self.summary.get("version", "?")
        self._cache: dict[int, tuple[dict, dict, str]] = {}

    # ---- reconstruction -------------------------------------------------------------------------
    def begin(self, m: int) -> tuple[dict, dict, str]:
        """(world_after_begin_month, snapshot, verification) for month m."""
        if m not in self._cache:
            before = self.initial if m == 1 else self.worlds[m - 2]
            nxt, snap = town.WorldEngine().begin_month(before)
            recorded = self.events[m - 1]["snapshot_hash"]
            if snap["snapshot_hash"] == recorded:
                status = "verified (snapshot hash matches events.jsonl)"
            else:
                status = "NOT verified: snapshot hash differs (run made with another version; prompt approximate)"
                for layout, label in (("v0.3.3", "verified in v0.3.3 layout (before units/demographics blocks)"),
                                      ("v0.3.1", "verified in v0.3.1 layout (older note wording)"),
                                      ("v0.3.0", "verified in v0.3.0 layout (scenario name was visible in this run)")):
                    cand = self.legacy(snap, nxt, layout)
                    if cand["snapshot_hash"] == recorded:
                        snap, status = cand, label
                        break
            self._cache[m] = (nxt, snap, status)
        return self._cache[m]

    NOTE_V031 = ("exogenous_events lists only events the engine has ALREADY applied at the "
                 "start of this month; future scenario events are not disclosed")

    @staticmethod
    def legacy(snap: dict, world: dict, layout: str) -> dict:
        """Rebuild an older snapshot layout, keeping key order: 'v0.3.1' (older note wording, event origin
        'scenario_exogenous') or 'v0.3.0' (additionally the scenario name after 'phase', no note, no event status)."""
        out: dict = {}
        old_origin = layout in ("v0.3.0", "v0.3.1")
        for k, v in snap.items():
            if k in ("snapshot_hash", "units", "demographics") or (k == "exogenous_events_note" and layout == "v0.3.0"):
                continue
            if k == "stores":
                v = [{kk: vv for kk, vv in st.items() if kk != "opening_hours"} for st in v]
            out[k] = Run.NOTE_V031 if (k == "exogenous_events_note" and layout == "v0.3.1") else v
            if k == "phase" and layout == "v0.3.0":
                out["scenario"] = world["scenario"]["name"]
        out["exogenous_events"] = [
            {k: ("scenario_exogenous" if (k == "origin" and old_origin) else v) for k, v in ev.items()
             if not (k == "status" and layout == "v0.3.0") and k != "age_band"}      # age_band arrived in v0.5
            for ev in snap["exogenous_events"]]
        out["snapshot_hash"] = town.stable_hash(out)
        return out

    def memory(self, aid: str, m: int) -> list[dict]:
        """The agent's private memory as simulate() builds it, for months 1..m-1."""
        mem = []
        for k in range(1, m):
            ev, world = self.events[k - 1], self.worlds[k - 1]
            store = next(s for s in world["stores"] if s["id"] == aid)
            ex = next(r for r in ev["executed_actions"] if r["agent_id"] == aid)
            mem.append({"month": k, "my_proposal": ex["proposed"],
                        "outcome": {"status": ex["status"], "reason": ex["reason"],
                                    **({"notes": ex.get("notes", [])} if "basis" in ex else {})},
                        "executed_action": ex["executed_action"], "revenue": store["last_revenue"],
                        "units_sold": store["last_units"], "net_profit": store["last_profit"],
                        "cash": store["cash"], "reputation": store["reputation"],
                        "public_explanation": ev["public_bulletin"]["public_explanation"]})
        return mem

    def role_prompt(self) -> str:
        """The restaurants' system prompt as the run's settings select it (v0.6: disclosure level)."""
        return town.role_system_prompt(self.meta.get("mechanism_disclosure", "hidden"))

    def env_prompt(self) -> str:
        return (town.ENV_SYSTEM_PROMPT_DESCRIPTIVE if self.meta.get("environment_announcement_style") == "descriptive"
                else town.ENV_SYSTEM_PROMPT)

    def role_user(self, aid: str, m: int) -> tuple[dict, str]:
        nxt, snap, status = self.begin(m)
        return {"agent_id": aid, "snapshot": snap, "private": town.private_view(nxt, aid, self.memory(aid, m))}, status

    def env_user(self, m: int) -> tuple[dict, str]:
        _, snap, status = self.begin(m)
        props = [{k: r.get(k) for k in PROPOSAL_KEYS} for r in self.events[m - 1]["proposals"]]
        return {"snapshot": snap, "proposals": props, "env_kind": self.meta.get("env_kind", "hybrid_env")}, status

    # ---- what was logged -------------------------------------------------------------------------
    def logged_for(self, m: int, agent: str | None) -> list[dict]:
        if agent is None:
            return [p for p in self.logged if p.get("role") == "environment" and p.get("month") == m]
        return [p for p in self.logged if p.get("role") == "restaurant" and p.get("agent_id") == agent
                and p.get("month") == m]

    # ---- rendering -------------------------------------------------------------------------------
    def render(self, m: int, agent: str | None) -> str:
        ev = self.events[m - 1]
        is_env = agent is None
        title = "Environment model" if is_env else f"{agent} (restaurant manager)"
        lines = [f"# Month {m} - {title}", ""]
        if self.version != town.VERSION:
            lines.append(f"> Run made with v{self.version}; this tool is v{town.VERSION}. The system prompt below is the "
                         f"current text - see CHANGELOG.md for wording changes between the two versions.")
            lines.append("")
        logged = self.logged_for(m, agent)
        if logged:
            lines.append(f"- Source: `prompts.jsonl` (exact messages, {len(logged)} attempt(s))")
            system = logged[0]["messages"][0]["content"]
            user_blocks = [(f"attempt {p['attempt']}", p["messages"][1]["content"]) for p in logged]
            # identical user content across attempts is shown once
            if len({u for _, u in user_blocks}) == 1:
                user_blocks = [("all attempts", user_blocks[0][1])]
        else:
            user, status = self.env_user(m) if is_env else self.role_user(agent, m)
            lines.append(f"- Source: reconstructed from initial_world.json / snapshots.jsonl / events.jsonl - {status}")
            system = self.env_prompt() if is_env else self.role_prompt()
            user_blocks = [("first attempt (retries add 'validation_feedback')",
                            json.dumps(user, ensure_ascii=False))]
        if is_env:
            call = ev["adjudication"].get("llm_call") or {}
            attempts = call.get("attempts", [])
            lines.append(f"- Model: `{call.get('model', '?')}`, source `{ev['adjudication'].get('source')}`, "
                         f"{len(attempts)} HTTP attempt(s)")
        else:
            rec = next(p for p in ev["proposals"] if p["agent_id"] == agent)
            attempts = [a for sa in rec.get("attempts", []) for a in (sa.get("call") or {}).get("attempts", [])]
            lines.append(f"- Model: `{(rec.get('attempts') or [{}])[0].get('call', {}).get('model', '?')}`, "
                         f"source `{rec.get('source')}`, {len(attempts)} HTTP attempt(s), "
                         f"fallback_applied={rec.get('fallback_applied')}")
        lines += ["", "## System prompt", "", fence(system, "text"), ""]
        for label, content in user_blocks:
            try:
                pretty = json.dumps(json.loads(content), ensure_ascii=False, indent=2)
            except json.JSONDecodeError:
                pretty = content
            lines += [f"## User message ({label})", "", fence(pretty), ""]
        lines.append("## Model output (raw)")
        lines.append("")
        for a in attempts:
            usage = a.get("usage") or {}
            lines.append(f"### attempt {a.get('attempt')} - {a.get('status')}, {a.get('latency_s', '?')} s, "
                         f"prompt {usage.get('prompt_tokens')} / completion {usage.get('completion_tokens')} tokens")
            lines.append("")
            lines.append(fence(a.get("raw_text") or a.get("error") or "", "text"))
            lines.append("")
        if is_env:
            adj = ev["adjudication"]
            lines += ["## Validated adjudication (what the engine received)", "",
                      f"- public_explanation: {adj['public_explanation']}",
                      f"- macro_shock: {json.dumps(adj['macro_shock'], ensure_ascii=False)}",
                      f"- validation issues: {adj.get('validation', {}).get('issues')}", ""]
            nonzero = {k: v for k, v in adj["district_shocks"].items()
                       if (v.get("population_delta") or 0) != 0 or (v.get("demand_multiplier") or 1) != 1}
            lines.append(f"- district shocks (non-zero): {json.dumps(nonzero, ensure_ascii=False) or 'none'}")
            lines += ["", "| agent | approved | reason | effects |", "|---|---|---|---|"]
            decisions = adj["decisions"]
            items = decisions.items() if isinstance(decisions, dict) else [(d["agent_id"], d) for d in decisions]
            for aid, d in items:
                eff = {k: v for k, v in d.get("effects", {}).items() if v not in (None, 0, 0.0)}
                lines.append(f"| {aid} | {d.get('approved')} | {str(d.get('reason', '')).replace('|', '/')} | "
                             f"`{json.dumps(eff)}` |")
        else:
            rec = next(p for p in ev["proposals"] if p["agent_id"] == agent)
            ex = next(r for r in ev["executed_actions"] if r["agent_id"] == agent)
            lines += ["## Validated proposal", "",
                      fence({k: rec.get(k) for k in PROPOSAL_KEYS}), "",
                      "## Verdict and execution", "",
                      f"- status: **{ex['status']}** - {ex.get('reason', '')}",
                      f"- executed_action: `{json.dumps(ex.get('executed_action'), ensure_ascii=False)}`"]
            row = next((r for r in ev["ledger"] if r["store_id"] == agent), None)
            if row:
                lines.append(f"- settlement: price {row['price']}, units {row['units_sold']:.0f}, revenue "
                             f"{row['revenue']:.0f}, net profit {row['net_profit']:.0f}, cash {row['ending_cash']:.0f}, "
                             f"service load {row['service_load']:.2f}, reputation {row['reputation']:.3f}")
        lines.append("")
        return "\n".join(lines)

    def freeze(self) -> int:
        """Write prompts.jsonl from the reconstruction so the exact text sent stays with the run.
        Refuses unless every month verifies and the run was made with the current code version."""
        if self.logged:
            raise SystemExit("prompts.jsonl already exists; nothing to do")
        if self.version != town.VERSION:
            raise SystemExit(f"run version {self.version} != code version {town.VERSION}: the system prompt text "
                             f"may differ, refusing to freeze")
        bad = [m for m in range(1, self.months + 1) if not self.begin(m)[2].startswith("verified (")]
        if bad:
            raise SystemExit(f"months {bad} do not verify; refusing to freeze")
        temperature = self.meta.get("temperature")
        rows = []
        for m in range(1, self.months + 1):
            ev = self.events[m - 1]
            for rec in ev["proposals"]:
                aid = rec["agent_id"]
                user, _ = self.role_user(aid, m)
                for sa in rec.get("attempts", []):
                    call = sa.get("call") or {}
                    for a in call.get("attempts", []):
                        rows.append({"role": "restaurant", "agent_id": aid, "month": m,
                                     "schema_attempt": sa.get("attempt"), "model": call.get("model"),
                                     "attempt": a.get("attempt"), "temperature": temperature, "max_tokens": None,
                                     "messages": [{"role": "system", "content": self.role_prompt()},
                                                  {"role": "user", "content": json.dumps(user, ensure_ascii=False)}],
                                     "status": a.get("status"), "usage": a.get("usage"),
                                     "latency_s": a.get("latency_s"), "raw_text": a.get("raw_text"),
                                     "error": a.get("error"), "reconstructed": True})
            user, _ = self.env_user(m)
            call = ev["adjudication"].get("llm_call") or {}
            for a in call.get("attempts", []):
                rows.append({"role": "environment", "month": m, "model": call.get("model"),
                             "attempt": a.get("attempt"), "temperature": temperature, "max_tokens": None,
                             "messages": [{"role": "system", "content": self.env_prompt()},
                                          {"role": "user", "content": json.dumps(user, ensure_ascii=False)}],
                             "status": a.get("status"), "usage": a.get("usage"), "latency_s": a.get("latency_s"),
                             "raw_text": a.get("raw_text"), "error": a.get("error"), "reconstructed": True})
        with (self.dir / "prompts.jsonl").open("w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        return len(rows)

    def index(self) -> str:
        lines = [f"# Prompts of run `{self.dir.name}`", "",
                 f"- version {self.version}, mode {self.summary.get('mode', '?')}, env_kind "
                 f"{self.meta.get('env_kind', '?')}, scenario {self.summary.get('scenario', '?')}, "
                 f"{self.months} months, prompts.jsonl: {'yes' if self.logged else 'no (reconstructed)'}", "",
                 "| month | snapshot verification | files |", "|---|---|---|"]
        for m in range(1, self.months + 1):
            _, _, status = self.begin(m)
            names = [f"month_{m:02d}_{aid}.md" for aid in town.AGENT_IDS] + [f"month_{m:02d}_environment.md"]
            lines.append(f"| {m} | {status} | " + ", ".join(f"`{n}`" for n in names) + " |")
        lines += ["", "System prompts live in `town.py` (`ROLE_SYSTEM_PROMPT`, `ENV_SYSTEM_PROMPT`). Each file shows the "
                  "system prompt, the user JSON the model received, its raw answer(s), and the verdict/execution.", ""]
        return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir")
    ap.add_argument("--month", type=int)
    ap.add_argument("--agent", help="MCD-1..MCD-5 or 'env'")
    ap.add_argument("--dump", action="store_true", help="write every call to <run_dir>/prompts/")
    ap.add_argument("--freeze", action="store_true",
                    help="write prompts.jsonl from a hash-verified reconstruction (same code version only)")
    a = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 - non-console stdout
        pass
    run = Run(a.run_dir)
    if a.freeze:
        n = run.freeze()
        print(f"wrote {n} records to {run.dir / 'prompts.jsonl'}")
        return
    if a.dump:
        out = run.dir / "prompts"
        out.mkdir(exist_ok=True)
        (out / "README.md").write_text(run.index(), encoding="utf-8")
        n = 0
        for m in range(1, run.months + 1):
            for aid in town.AGENT_IDS:
                (out / f"month_{m:02d}_{aid}.md").write_text(run.render(m, aid), encoding="utf-8")
                n += 1
            (out / f"month_{m:02d}_environment.md").write_text(run.render(m, None), encoding="utf-8")
            n += 1
        print(f"wrote {n} files + README.md to {out}")
        print(run.index())
        return
    if a.month is None:
        print(run.index())
        return
    if a.agent is None:
        for aid in town.AGENT_IDS:
            print(run.render(a.month, aid))
        print(run.render(a.month, None))
        return
    agent = None if a.agent.lower() in ENV_ALIASES else a.agent
    print(run.render(a.month, agent))


if __name__ == "__main__":
    main()
