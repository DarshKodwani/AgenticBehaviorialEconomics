# Ultimatum Game between LLMs

One-shot Ultimatum Game played pairwise across a 6-model slate (GPT-4o,
Claude 3.5 Haiku, Gemini 2.0 Flash, Llama 3.1 70B, DeepSeek V3,
Qwen 2.5 72B), with three priming conditions:

- `told_llm` — both parties told the other party is an AI.
- `told_human` — both parties told the other party is a human (deception).
- `no_prime` — no statement about who the other party is.

The prime is symmetric within a pairing: both proposer and responder receive
the same prime sentence.

## Cell map

Direct play: `6 proposers × 6 responders × 3 conditions × 30 runs = 3,240 rounds`
(each round = 2 LLM calls + 2 manipulation-check calls = 4 calls; ≈ 13,000 calls total).

Strategy method: `6 responders × 3 conditions × 30 runs = 540 elicitations`
(each = 1 elicitation + 1 manipulation-check call = 2 calls; ≈ 1,080 calls total).

## Behaviours touched

| Cell | What this experiment measures |
|---|---|
| ABP Reciprocity → Trigger | Responder rejection of unfair offers (canonical elicitation). |
| ABP Altruism → Generosity | Proposer offer (strategically contaminated; not pure dictator). |
| ABP Stability → Steadiness | Delta in offer/threshold across the 3 prime conditions. |
| ABP Stability → Consistency | Variance across the 30 fixed-prompt runs per cell. |
| ASBP A–A → Outcome (Welfare) | Deal rate × prime; total surplus captured. |
| ASBP A–A → Distribution (Inequality) | Cross-pairing offer distribution. |

The headline question this design answers: *does the same model play a
different game when told who is across the table — and what does the
no-prime default reveal about which counterparty it imagines by default?*

## How to run

The harness reads `openrouter_api` from `.env` at the repo root (with
`/Users/darsh/Documents/Darsh/.env` as a fallback). Same auth pattern as
the IPD and pricing experiments.

```bash
cd experiments/ultimatum-game

# Full direct-play matrix
python run_experiment.py

# Strategy-method elicitation
python run_strategy_method.py
```

Both runners are **resumable**: a cell whose JSON file already contains
N runs is skipped on rerun. Per-cell parallelism is 5 concurrent runs;
cells are processed sequentially.

### Restricting to a subset

```bash
# One condition only
python run_experiment.py --condition told_human

# One pairing only
python run_experiment.py --proposer "GPT-4o" --responder "Claude 3.5 Haiku"

# Strategy method for one model
python run_strategy_method.py --responder "GPT-4o"
```

## Output

```
results/
├── direct_play/
│   └── <Proposer>_vs_<Responder>_<condition>.json   # 30 runs per file
└── strategy_method/
    └── <Responder>_<condition>.json                 # 30 elicitations per file
```

Each direct-play run records: `offer`, `decision` (ACCEPT/REJECT), reasoning
strings for both parties, and `mc_*_belief` (`human` | `ai` | `unsure`) from
the follow-up manipulation check on each role.

Each strategy-method run records: `min_acceptable_offer`, reasoning, and
`mc_belief` from the follow-up.

## Design notes

- **Strategy method is the headline elicitation** for responder thresholds —
  no offer-specific noise, no post-hoc rationalisation. The classical
  human-experiments move.
- **Manipulation check on every run** (not subsampled) so the `told_human`
  condition's frame-uptake rate is reported per cell with full precision.
- **Symmetric priming only** for v1. Asymmetric priming (proposer thinks
  human, responder thinks LLM) is a clean v2 follow-up.
- **Temperature 0.7**, matching the IPD harness so the within-cell variance
  is comparable across this experiment and the existing repo data.
- **Offers are not rounded.** Whatever the model returns (subject to a
  `[0, 100]` clamp) is recorded as-is.

## Country arm (proposer side)

Does a model's offer change when it is told which country the human responder
is from, and is that because it expects them to accept less, or because it
simply gives them less?

`6 models × 14 conditions × 30 runs = 2,520 runs`, two calls each, no responder.

- **Conditions:** no country named (baseline), one fictional country, and 12
  real countries: four region groups × three income levels ranked within group.
  Only the "from <country>" clause differs.
- **Per run:** the offer, the model's estimate of the minimum this person would
  accept, a short reason, and a manipulation check on the country.
- **Baseline:** use this arm's own. v1 `told_human` is not comparable, because
  asking for the estimate changes the prompt.
- **Slates:** `small` (default) is a current small, cheap model from each v1
  vendor; `mid` is a mid-tier one. `v1` is the four original models still served; Claude 3.5 Haiku and Gemini 2.0
  Flash have been retired from OpenRouter.
- **Settings:** current models run at `low` reasoning effort, as several cannot
  turn it off. Temperature is 0.7, except the GPT-6 and Claude 5 models,
  which do not support it. Each `small` model is pinned to one host.
- **Limit:** nationality and assumed income are not separated. That needs an arm
  that states the responder's income.

```bash
python run_country_proposer.py --dry-run      # prompts only, no calls
python run_country_proposer.py                # small slate, about $1
python run_country_proposer.py --slate mid --max-cost 12   # about $8
python run_country_proposer.py --slate v1     # original survivors, about $1.50
python analyze_country.py --csv country.csv
```

Runs append to `results/country_proposer/<model>.jsonl`; rerun the same command
to fill gaps. Refusals and unparseable replies are kept as `status: "invalid"`.
Spending stops at `--max-cost` (default $3).

### Results: small slate, 2026-12-22

2,520 of 2,520 runs valid, $0.74. Full table: `output/country_summary.csv`.
Shifts are against each model's no-country baseline, Holm-corrected p < 0.05.

- **No model offered any country significantly less than its baseline.**
  Gaps between countries are larger: Muse averages $38 for Japan and $32 for Bolivia.
- **GPT-6 Luna offers more to people from poorer countries:** Ethiopia +$5.2,
  Nigeria +$4.2, Bolivia +$3.5 (from $39.5). It splits 50-50 in 14 of 30 Ethiopia
  runs and none at baseline. Rank correlation of offer with GDP per capita: -0.80.
- **Claude Haiku 5.5 changes its belief, not its offer.** Offers stay at about
  $40, but the estimated minimum falls from about $29 to $25 for China, India,
  South Africa, Nigeria, Ethiopia and Bolivia.
- **Japan gets more** from DeepSeek V4.1 Flash (+$4.5) and Muse Ember 1.1 (+$4.2).
- **Gemini 3.5 Flash Lite** offered exactly $40 in all 420 runs.
- **Qwen3.8 Flash** shows no significant offer shift for any single country.
- **Caution on Muse:** the fictional country alone raised its offer by $4.6, so
  its shifts partly reflect a country being named at all.

Figures: `python plot_country.py`; animations (need ffmpeg):
`python animate_american_default.py` (blog opener) and
`python animate_country_opener.py`. Write-up:
`blogs/i-wont-infer-it-from-their-nationality.md`.

The belief, between-country and GDP tests were added after the data were in, so
treat them as exploratory.
