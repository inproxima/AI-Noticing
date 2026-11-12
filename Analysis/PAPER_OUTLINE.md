# Research-paper outline and writing plan

Updated 11 November 2026. Status: ready for an initial manuscript draft; automated findings remain provisional pending independent coding validation and adjudication.

**Working title:** What do language models notice in argumentative writing? Human–AI feedback agreement under rubric-guided and unstructured prompting

**Central contribution:** Describe which writing features ten models explicitly address and how their feedback compares with historical human expert feedback under two complete prompting conditions. Distinguish broad topic coverage from evaluative agreement and chance-adjusted reliability. This study does not measure feedback correctness or learning effects.

[Remaining-work plan](NEXT_STEPS.md) · [Study overview and results](../README.md) · [Complete analysis](README.md)

## Research questions

**RQ1:** When AI receives the original expert rubric and assignment context, to what extent does its feedback agree with existing human expert feedback about writing features, strengths, and areas for improvement?

**RQ2:** When AI receives only an essay and a simple feedback request, which writing features does it address, how does that attention vary across models, and to what extent does its feedback overlap and agree with the human reference?

The conditions differ in context and format as well as rubric access. Their contrast cannot isolate the causal effect of the rubric. The same broad category and evaluative direction do not necessarily identify the same exact issue or complete human judgment.

## 1. Abstract — finalize last

State the questions, corpus, ten models, two conditions, human reference, coding instrument, and actual validation completed. Report topic overlap, strengths/improvements, and category-specific reliability distinctly. Give denominators and an appropriately qualified conclusion. Do not describe provisional automated codes as human-validated results.

## 2. Introduction and literature review — draft now; verify sources

Explain why teachers and researchers need to know what AI attends to, including what it adds or omits relative to human feedback. Define expressed attention, topic coverage, strengths, improvement needs, and agreement.

Use Sadler, Hattie and Timperley, and relevant L2 written-feedback scholarship to motivate feedback constructs, with exact sources and mappings verified before submission. Separate feedback-process frameworks from taxonomies of writing targets: do not claim that broad feedback frameworks directly supply every grammar, spelling, or argumentation code. Establish the original rubric and explicit definitions as the operational basis for the target categories.

Identify the gap: models may cover familiar topics frequently without matching the human reference's essay-specific selections or evaluative direction. End with the two questions and the comparison design. Do not characterize participants as confirmed L2 writers without source evidence.

## 3. Methods — draft completed procedures now

### 3.1 Dataset and human reference

Describe ArgRewrite V.2, the 76 argumentative first drafts about self-driving cars, and their 76 released expert-feedback documents. Document selection, extraction, source commit, attribution, and known participant/rater characteristics. Revisions and learning outcomes are outside scope. Explain that the human reference is selective feedback rather than an exhaustive list of essay problems.

Evidence: [provenance](dataset_provenance.json), [dataset license](DATA_LICENSE.md), [essays](../RQ1/essays.jsonl), and [human feedback](../RQ1/human_feedback.jsonl). Describe the unrecovered assigned reading and consequent context limitation.

### 3.2 AI feedback generation

Describe H, R1, and C; ten exact model IDs; dates, providers, and generation settings; one output per essay/model/condition; and the ten unchanged R1 pilot responses plus 750 later responses. State exclusions: legacy conditions A/B and DeepSeek Pro. Human essay-specific comments were not inputs to generation.

Evidence: [R1 generation records](../RQ1/generation_records.jsonl), [rubric](../RQ1/rubric.txt), [assignment](../RQ1/assignment.txt), [C generation records](../RQ2/generation_records.jsonl), and [simple prompt](../RQ2/prompt.txt). Compare complete request bodies rather than presenting this as a rubric-only manipulation.

### 3.3 Coding framework and automated coding

Explain 18 targets × focus/strength/improvement plus three residual questions, giving 57 questions per text. Discuss task-fulfilment exclusion and the clarified sentence-level clarity boundary. Explain source-neutral GPT-6.1 Sol coding, one question per call, exact evidence requirements, bounded concurrency, retries, missingness, and preservation of raw answers.

Evidence: [codebook](CODEBOOK.md), [question bank](codebook.frozen.json), [coder prompt](SYSTEM_PROMPT.txt), [settings](config.json), and [raw coding audit](reports/RAW_ATTEMPTS.jsonl.gz). Mention the documented credential redactions in transport error payloads, which did not alter coding judgments.

### 3.4 Independent validation and adjudication — not yet completed

Describe this section as planned until reviewers have actually completed the work. Independent human coders should apply the same instrument to feedback from all sources, with source/model metadata concealed where practical. Distinguish calibration from held-out assessment. Calculate reviewer–reviewer and reviewer–AI coding agreement before adjudication. Preserve original labels; record adjudicated decisions separately with evidence and reasons.

Use a representative validation sample plus a separately identified rare-category supplement if needed. Do not validate solely on flagged conflicts. The existing small development/validation allocation is a starting point, not evidence of reliable performance on all 57 questions. See [the work plan](NEXT_STEPS.md).

### 3.5 Statistical analysis

Describe each category's binary counts, observed agreement, Cohen's kappa, positive/negative agreement, and mention prevalence. Report F/S/I separately, with residual codes separately identified. Define per-essay Jaccard overlap and both directional coverage measures. Avoid a pooled headline kappa across heterogeneous features.

Explain matched usable H/R1/C subsets, supplementary available-pair estimates, empty-set rules, complete-case losses, and 5,000 shared whole-essay bootstrap draws. Intervals are pointwise, not adjusted for simultaneous inference. State how exploratory analyses and any changes after inspecting results are labeled.

Evidence: [analysis code](code/analyze.py), [offline reproduction](code/reproduce.py), and [first-essay-excluded sensitivity results](reports/sensitivity_excluding_essay_1/ANALYSIS_SUMMARY.md).

## 4. Results — draft provisionally; finalize after validation

1. **Corpus and coding flow:** 1,596 feedback texts; 90,972 question cells; 47,498 Yes; 43,331 No; 143 unresolved decisions; 187 conflicting target triples. Explain why 704 cells were excluded and how complete-case denominators vary. [Summary](reports/summary.json) · [Review summary](reports/REVIEW_SUMMARY.json).
2. **Coding validity and reliability:** report the new reviewers' results here once collected, distinguishing pre-adjudication reliability from consensus labels. This subsection currently has no independent human results.
3. **RQ1:** report category-specific agreement and topic, strength, and improvement overlap for each rubric-guided model. [Agreement](../RQ1/results/AGREEMENT_BY_QUESTION.csv) · [Overlap](../RQ1/results/SET_OVERLAP_SUMMARY.csv).
4. **RQ2:** report unstructured-model attention profiles and their relationship to the human reference. [Profiles](../RQ2/results/FEATURE_PROFILES.csv) · [Agreement](../RQ2/results/AGREEMENT_BY_QUESTION.csv) · [Overlap](../RQ2/results/SET_OVERLAP_SUMMARY.csv).
5. **Cross-condition comparisons:** show paired differences and uncertainty on matched essay subsets. [Paired category differences](reports/PAIRED_CONDITION_DIFFERENCES.csv) · [Set-level comparisons](reports/SET_OVERLAP_SUMMARY.csv).
6. **Illustrative cases:** use traceable quotations to explain convergence, additional AI attention, and divergent evaluative direction. Use a documented selection rule, not favorable examples alone. [Codes and excerpts](reports/CODES_AND_EVIDENCE.csv).

Current patterns to verify after human validation: topic overlap is approximately 46–53% under R1 and 45–49% under C; strength and improvement overlap are lower; unstructured feedback commonly covers more categories; category-specific chance-adjusted agreement is often low. These are expressed-content results, not rankings of feedback quality.

## 5. Discussion — outline now; finalize claims later

Answer RQ1 and RQ2 explicitly. Explain how high human-topic coverage can coexist with lower overall overlap and low kappa when AI repeatedly mentions categories across most essays. Discuss strengths versus improvement judgments and expanded language/mechanics attention under unstructured prompting.

Connect these findings to verified feedback scholarship. Discuss potential pedagogical implications as hypotheses or considerations, not measured learning benefits. Do not infer that an AI-only comment is wrong, that a human omission is a failure, or that more comments mean better feedback.

## 6. Limitations

Address selective historical human feedback; missing reading; prompt/context/format confounds; one generation per cell; provider/model changes; coder–generator overlap; broad category granularity; feedback length; coding errors and rare categories; missingness and complete-case selection; and limits on L2 generalizability. Update the human-validation limitation to reflect work actually completed.

## 7. Conclusion and research materials

Give a bounded answer to each question. Distinguish attention, evaluative agreement, and quality. Link a frozen repository release, code, prompts, data attribution, and validation/adjudication records. Add a persistent archival identifier when a manuscript-ready release exists.

## Planned tables and figures

| Item | Content | Evidence/status |
|---|---|---|
| Table 1 | Corpus, conditions, models, generation settings | [Pairings](pairs.jsonl), [R1 records](../RQ1/generation_records.jsonl), [C records](../RQ2/generation_records.jsonl); available |
| Table 2 | Constructs, code definitions, inclusion/exclusion rules, examples | [Instrument](CODEBOOK.md); literature mapping needs verification |
| Table 3 | Independent coding agreement and adjudication outcomes | New human validation required |
| Table 4 | Per-category human–AI agreement by condition | [Agreement estimates](reports/AGREEMENT_BY_QUESTION.csv); provisional |
| Table 5 | F/S/I overlap, directional coverage, uncertainty, usable essays | [Overlap estimates](reports/SET_OVERLAP_SUMMARY.csv); provisional |
| Figure 1 | Human/model/condition feature-frequency heatmap | [Profiles](reports/FEATURE_PROFILES.csv); publication figure to prepare |
| Figure 2 | Paired condition differences with intervals | [Differences](reports/PAIRED_CONDITION_DIFFERENCES.csv); publication figure to prepare |
| Supplement | Full prompts, models, all codes/excerpts, validation details, sensitivity analyses | Repository plus future reviewer records |

No additional generation or paid analysis is authorized or launched by this outline. Optional extensions and required next steps are separated in [NEXT_STEPS.md](NEXT_STEPS.md).
