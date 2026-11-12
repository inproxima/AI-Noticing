# Provisional human–AI feedback agreement

75 essays; ten models; rubric-guided and unstructured AI feedback compared with the same human reference. The coder is GPT-6.1 Sol using v2.1. Independent human validation is pending.

The coding run returned 90,829 mechanically valid Yes/No decisions. There are 187 focus/direction conflicts. Raw answers are preserved. Unresolved answers and all three decisions in each conflicting target triple are excluded from derived analyses, never counted as No.

Agreement describes expressed feedback content. It does not establish accuracy, feedback quality, learning effects, or that the human reference exhaustively identifies essay problems. The two AI conditions differ in more than rubric access, so their differences cannot be attributed solely to the rubric.

## Focus overlap on matched essays

| Model | Condition | Usable triplets | Mean Jaccard | Human features covered by AI | AI features covered by human |
|---|---|---:|---:|---:|---:|
| openai/gpt-6-astra | R1 | 47 | 52.9% | 85.4% | 58.9% |
| openai/gpt-6-astra | C | 47 | 47.7% | 91.0% | 50.2% |
| openai/gpt-6.1-sol | R1 | 51 | 52.1% | 82.5% | 58.2% |
| openai/gpt-6.1-sol | C | 51 | 49.2% | 89.1% | 52.4% |
| anthropic/claude-opus-5.5 | R1 | 50 | 50.3% | 92.1% | 52.9% |
| anthropic/claude-opus-5.5 | C | 50 | 46.5% | 95.2% | 47.8% |
| anthropic/claude-sonnet-5.5 | R1 | 45 | 49.5% | 90.4% | 52.2% |
| anthropic/claude-sonnet-5.5 | C | 45 | 46.5% | 93.5% | 48.1% |
| anthropic/claude-haiku-5.5 | R1 | 47 | 47.8% | 85.1% | 52.5% |
| anthropic/claude-haiku-5.5 | C | 47 | 45.7% | 92.3% | 47.6% |
| google/gemini-4-argon | R1 | 49 | 50.3% | 91.3% | 53.4% |
| google/gemini-4-argon | C | 49 | 45.1% | 88.6% | 48.0% |
| google/gemini-3.8-flash | R1 | 47 | 46.0% | 81.2% | 52.1% |
| google/gemini-3.8-flash | C | 47 | 46.1% | 86.8% | 50.0% |
| deepseek/deepseek-v4.1-flash-1017 | R1 | 51 | 52.0% | 86.5% | 56.7% |
| deepseek/deepseek-v4.1-flash-1017 | C | 51 | 47.7% | 91.0% | 50.2% |
| z-ai/glm-5.3 | R1 | 47 | 50.9% | 85.1% | 56.1% |
| z-ai/glm-5.3 | C | 47 | 47.5% | 89.1% | 50.4% |
| mistralai/mistral-large-4-0 | R1 | 49 | 51.3% | 85.9% | 56.6% |
| mistralai/mistral-large-4-0 | C | 49 | 46.0% | 90.4% | 48.6% |

Empty feature sets produce undefined coverage denominators, not zero or perfect agreement. Each outcome’s defined essay count and interval are retained in SET_OVERLAP_SUMMARY.csv.

## Files and interpretation

- AGREEMENT_BY_QUESTION.csv: both-Yes, human-only, AI-only, both-No counts, marginal rates, observed agreement, Cohen’s kappa, and positive/negative agreement. Each feature and F/S/I dimension is separate; residual codes are identified separately.
- PAIRED_CONDITION_DIFFERENCES.csv: R1 minus C on the same usable H/R1/C essay subset for each question and model.
- FEATURE_PROFILES.csv: what each source explicitly addresses, with missingness shown.
- PER_ESSAY_SET_OVERLAP.csv and SET_OVERLAP_SUMMARY.csv: overlap and the two directional coverage measures for focus, strengths, and improvements.
- AVAILABLE_PAIR_AGREEMENT.csv: supplementary available-pair estimates when pairwise and matched-triplet denominators differ.

Intervals use 5,000 shared bootstrap samples of whole essays (seed 20261111). Undefined sparse-category kappa estimates remain undefined. Intervals are pointwise; no unadjusted significance-test catalogue or pooled headline kappa is produced.

The original assigned reading was unavailable to AI. Source-dependent judgments, provider refusals, unresolved coding, feedback length, the first essay’s development role, and the use of Sol as both one feedback generator and the coder limit interpretation. Human calibration and validation, including the independent coding reliability assessment, remain required before publication claims.
