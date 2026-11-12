# Data dictionary

- `writer_id`: original anonymous writer/essay key; first draft only.
- `response_id`: stable blinded feedback identifier; unique across H/R1/C.
- `model_id`: feedback generator, absent for H. The coder is GPT-6.1 Sol for every source.
- `condition`: H human, R1 rubric-guided AI, C unstructured AI.
- `question_id`: 18 targets × F (focus), S (strength), I (improvement), plus residual X01–X03.
- `answer`: yes/no; CSV blank or JSON null means unresolved, never No.
- `feedback_quotes_json`: exact supporting excerpts for Yes.
- `analysis_eligible`: excludes unresolved responses and all three cells of a target with F=No and S/I=Yes.
- `review_flags`: internal contradiction flags; raw answers are retained.
- `unvalidated_candidate_json`: malformed/unvalidated API answer, excluded from analysis.
- `both_yes`, `human_only`, `ai_only`, `both_no`: per-category binary agreement counts.
- `kappa`: chance-adjusted agreement; undefined values stay blank.
- `jaccard_mean`: mean shared categories divided by the union of categories per essay.
- `human_covered_by_ai_mean`: mean proportion of human-mentioned categories also mentioned by AI.
- `ai_covered_by_human_mean`: mean proportion of AI-mentioned categories also mentioned by humans.
- `paired_essays` / `complete_triplets`: actual usable denominators; do not assume 76 for every statistic.
- `*_defined_essays`: excludes undefined denominators, such as empty feature sets.
- `*_ci_lower/upper`: pointwise 95% bootstrap percentile intervals; not multiple-comparison-adjusted.

The two RQ folders duplicate H for usability. Do not concatenate them and count human observations twice. `Analysis/reports` contains the canonical combined results. HTML viewers work after downloading the repository and opening the files locally; GitHub does not execute these interactive pages in its file viewer.
