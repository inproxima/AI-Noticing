# Proposed research-paper outline

Working title: **What do language models notice in argumentative writing? Human–AI feedback agreement under rubric-guided and unstructured prompting**

This is an outline for drafting, not a completed manuscript or a preregistration. Automated results remain provisional.

## 1. Abstract

Summarize the two questions, 76 first drafts, ten models, two prompting conditions, historical human reference, 57-question coding instrument, and independent validation status. Report overlap and category-specific agreement distinctly. Do not claim effectiveness or strong reliability from coverage alone.

## 2. Introduction and conceptual framing

Define expressed attention, topic coverage, evaluative direction, and human–AI agreement. Explain why broad coverage may coexist with weak essay-specific agreement. Ground the rationale in the previously discussed feedback frameworks (Sadler; Hattie and Timperley; relevant L2 written-feedback scholarship), verifying exact sources and construct mappings before drafting. Do not label this sample as confirmed L2 writers without participant evidence.

State [RQ1 and RQ2](../README.md#research-questions). Explain why the study compares complete prompting conditions rather than identifying the isolated causal effect of a rubric.

## 3. Method

### 3.1 Corpus and human reference

Describe [source provenance](dataset_provenance.json), first-draft selection, released expert feedback extraction, assignment, original rubric, and missing assigned reading. State known participant characteristics only when supported. Explain why historical human comments are a reference rather than an exhaustive ground truth.

### 3.2 Feedback generation

Document the ten model IDs, generation dates/providers/settings, one generation per essay/model/condition, preserved pilot outputs, and exclusion of legacy conditions and DeepSeek Pro. Quote exact prompt examples from [RQ1 records](../RQ1/generation_records.jsonl) and [RQ2 records](../RQ2/generation_records.jsonl). Human essay-specific feedback was not a generation input.

### 3.3 Coding instrument and procedure

Explain [18 targets × F/S/I plus residual codes](CODEBOOK.md), task-fulfilment exclusion, sentence-clarity amendment, source-neutral coding, one question per API call, exact quote requirements, retries, and raw-label preservation. Distinguish mechanical validation from semantic validation.

### 3.4 Human validation and adjudication — outstanding

Select held-out essays and texts across H/R1/C and multiple models, including rare categories. Have independent reviewers code with the same definitions. Assess reviewer–reviewer and reviewer–AI reliability, document disagreements, and version adjudicated labels. Review [flagged decisions](reports/REVIEW_QUEUE.csv) separately from a representative validation sample. Determine validation sample size based on category prevalence and precision needs; do not present development examples as held-out validation.

### 3.5 Analysis

Specify question-level confusion counts, observed agreement, kappa, positive/negative agreement, prevalence, per-essay overlap and directional coverage. Explain matched subsets, missingness, empty-set rules, whole-essay clustering, 5,000 shared draws, pointwise intervals, and absence of a pooled headline kappa. Describe [reproduction](code/reproduce.py) and [sensitivity](reports/sensitivity_excluding_essay_1/ANALYSIS_SUMMARY.md).

## 4. Results

1. Corpus flow and missingness: [run summary](reports/summary.json), [review summary](reports/REVIEW_SUMMARY.json).
2. RQ1: [rubric-guided category agreement](../RQ1/results/AGREEMENT_BY_QUESTION.csv) and [overlap](../RQ1/results/SET_OVERLAP_SUMMARY.csv).
3. RQ2: [unstructured agreement](../RQ2/results/AGREEMENT_BY_QUESTION.csv), [overlap](../RQ2/results/SET_OVERLAP_SUMMARY.csv), and [profiles](../RQ2/results/FEATURE_PROFILES.csv).
4. Cross-condition comparison: [paired differences](reports/PAIRED_CONDITION_DIFFERENCES.csv). Avoid causal rubric claims and unqualified model rankings.
5. Illustrative quotations: select traceable examples from [evidence](reports/CODES_AND_EVIDENCE.csv), showing convergence, additional AI attention, and differing evaluative direction without cherry-picking success cases.
6. Human validation results: add only after collection; update provisional findings if adjudication changes them.

Proposed tables: corpus/conditions/model settings; coding construct map; coding reliability/missingness; category-specific agreement; F/S/I overlap; feature-frequency profiles. Proposed figures: source/model feature heatmap; paired differences with uncertainty; coverage versus overlap. Retain model-specific denominators and intervals.

## 5. Discussion

Interpret broad argumentation coverage, expanded language attention without a rubric, and the gap between topic mention and evaluative agreement. Explain prevalence effects on kappa using a concrete always-mentioned category. Discuss pedagogical possibilities as implications rather than measured learning effects. Distinguish extra AI feedback from erroneous AI feedback; correctness was not measured.

## 6. Limitations

Independent coding validation pending; historical human-reference selectivity; unavailable reading; prompt/context/format confounds; single generations; model/provider drift; feedback length; shared generator/coder model; category granularity; missing and conflicting codes; complete-case selection; rare categories; uncertain L2 population generalizability.

## 7. Conclusion and open materials

Answer each question within the validated evidence, describe what remains uncertain, and link the repository and source attribution. Freeze a versioned release and archive it with a persistent identifier when the manuscript and adjudicated data are ready.

## Remaining work before manuscript submission

- Verify bibliography and the explicit framework-to-code mapping.
- Confirm corpus participant and expert-rater descriptions from primary sources.
- Complete independent human validation and separately recorded adjudication.
- Recompute results and inspect sensitivity to missingness, feedback length, and coding choices.
- Decide whether separately budgeted repeatability and strict whole-judgment supplements are needed.
- Set authorship, target journal, data/code release terms, and final manuscript scope.
