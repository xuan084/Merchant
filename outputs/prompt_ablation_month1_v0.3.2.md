# Why every store held under the v0.3.2 prompt: month-1 ablation (2026-11-07)

Method: the month-1 user message of each of the five stores, taken verbatim from
`llm_qwen25_7b_baseline/prompts.jsonl` (v0.3.2 run), was sent to the local `Qwen/Qwen2.5-7B-Instruct`
with eight different system prompts, 5 samples per store (25 per variant), temperature 0.2, max_tokens 800,
the same settings as the runs. A reply counts as "hold" when its action text says hold / maintain / no
change / status quo and `parameters` carries no non-zero number. Script: scratchpad `prompt_ablation.py`;
raw output: `prompt_ablation_out.txt` (session scratchpad).

| variant (system prompt) | hold / 25 |
|---|---|
| A  v0.3.2 as used in the runs | 25 |
| B  v0.3.1 as used in the previous runs | 0 |
| C  v0.3.2 minus the two words "or no change" in the list of measures | 3 |
| D  v0.3.2 minus "Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month." | 25 |
| E  v0.3.2 minus both (C and D) | 13 |
| F  v0.3.2 with "Each month you decide freely, in your own words, ..." (the old opening) but "or no change" kept | 23 |
| G  v0.3.2 minus "the other four are your competitors" | 23 |
| H  v0.3.1 minus "you decide freely ... there is NO fixed menu of actions" | 0 |

Reading:

- The hold collapse is caused by one phrase. v0.3.2 enumerates the options as "(pricing, promotions, ...,
  partnerships) **or no change**"; v0.3.1 listed "... partnerships, or simply holding" inside the
  parenthesis as one of many measures. Naming "no change" as a separate, final alternative makes the
  7B model treat it as the default: 25/25 holds with it, 3/25 without it (C).
- The rejection warning (D), the "competitors" framing (G) and the old "decide freely / no fixed menu"
  wording (F, H) do not matter on their own.
- Removing both the phrase and the rejection warning (E, 13/25) is worse than removing only the phrase
  (C, 3/25): the rejection sentence, by talking about "plans", mildly implies that a plan is expected.
- The rules, bounds and costs are identical across all variants, so this is prompt-wording sensitivity of
  the 7B model, not a change in the mechanism. Once month 1 is all-hold, the environment's announcement
  ("all restaurants are advised to maintain...") and the public history lock the stores in for the
  remaining months.
