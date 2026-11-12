# What remains before the paper is ready

Updated 11 November 2026. **We can begin writing now.** The data collection and provisional automated analysis are complete. Independent validation is the main unfinished empirical task; it is needed before treating the findings as publication-ready evidence.

[Paper outline](PAPER_OUTLINE.md) · [Study overview](../README.md) · [Current review queue](reports/REVIEW_QUEUE.csv)

## What we already have

- 76 first drafts and 76 existing expert-feedback documents.
- 760 rubric-guided and 760 unstructured feedback responses from the same ten models.
- Exact prompts, rubric, assignment, generation settings, and linked response IDs.
- A 57-question v2.1 coding instrument, applied by GPT-6.1 Sol in 90,972 question cells.
- Raw answers, evidence excerpts, missingness/conflict flags, category-specific agreement, feature profiles, overlap, and uncertainty intervals.
- An offline package that reproduces all 12 main and sensitivity result CSVs exactly.

These are sufficient to draft the introduction, completed portions of the methods, and a clearly labeled provisional results section. Final abstract, conclusions, and publication tables should follow validation.

## Materials now prepared

The [human-validation package](Human_Validation/README.md) now supplies four calibration texts and 60 held-out texts for each of two reviewers, blank forms and CSVs, and the separate 704-cell resolution workflow. The original sixteen held-out cases are retained in the expanded panel. This prepares the work; it does not complete human validation, adjudication, or establish adequate precision for rare categories.

## Required work for the planned paper

| Priority | Work | What must be produced | Why it matters |
|---|---|---|---|
| 1 | Verify framing and corpus descriptions | Checked bibliography; framework-to-code crosswalk; supported participant and expert-rater descriptions | Avoid misattributing codes to theories or describing an unverified L2 population |
| 2 | Finalize an independent coding-validation plan | Reviewer roles, calibration procedure, held-out sampling rule, category coverage, and prespecified evaluation/reporting decisions | Human feedback is already available, but the AI-generated yes/no labels have not been independently validated |
| 3 | Obtain independent human coding | At least two reviewers' separate yes/no labels and evidence on the same validation texts, before discussion | Measures whether the instrument is consistently applied and whether the AI coder agrees with independent reviewers |
| 4 | Adjudicate flagged and validation disagreements | Versioned decisions with reviewer, reason, evidence, and original labels retained | Prevents silently changing labels to improve human–AI agreement |
| 5 | Recompute and check the findings | Updated analyses, denominator/missingness tables, and a documented comparison with the provisional release | Establishes which findings survive validated or corrected coding |
| 6 | Prepare the manuscript and submission materials | Verified references; figures/tables; authorship and contribution statement; target-journal format; applicable ethics/data-use statement; release/availability statement | Makes the paper complete and traceable to its evidence |

### 1. Verify the conceptual and source claims

Connect feedback-process constructs to the relevant scholarship, and writing-target categories to the original rubric and appropriate linguistic/writing frameworks. Sadler and Hattie–Timperley should not be presented as direct sources of a detailed spelling or grammar taxonomy. Verify the exact L2 feedback references already discussed before using them in the manuscript.

Confirm the corpus's participant population, expert-rater qualifications, and original feedback procedure from primary sources. Record unknowns. The missing assigned reading should remain an explicit limitation unless the original material can be located; do not substitute a reconstructed reading. We do not need to recover it to describe the existing observational comparison accurately.

### 2. Validate coding, not regenerate the human reference

There are two distinct comparisons:

- **Substantive study:** AI-generated feedback versus the existing human expert feedback on the essays.
- **Measurement validation:** independent reviewers versus one another and versus the AI coder when classifying what those feedback texts say.

The new reviewers should code the feedback with the same question definitions. They should not write replacement essay feedback or judge whether every AI suggestion is correct unless that becomes a separately defined study.

Use calibration examples for training, then separate held-out essays for validation. Remove source/model identifiers where practical, while acknowledging that wording may reveal the source. Ensure coverage of H, R1, C, multiple models, and multiple essays; account for shared essays in uncertainty estimates. Reviewers work independently before discussing disagreements, and reliability is calculated before adjudication.

The earlier planning allocation of four calibration and sixteen held-out texts is a starting point, not a demonstrated adequate validation sample for 57 questions. Decide the final sample size from category prevalence and desired precision. Expand coverage or narrow claims for rare categories. If rare-category examples are deliberately added, report them separately from the representative sample instead of treating them as naturally sampled prevalence data.

### 3. Resolve uncertainties with an audit trail

The current run contains **143 unresolved decisions** and **187 focus/direction conflicts**. A conflict means focus=No while strength or improvement=Yes for the same target. Excluding all three cells in each conflicting triple plus unresolved cells removes **704 cells** from derived analyses.

The 143 unresolved cells comprise 82 invalid outputs, 57 provider refusals, three truncated outputs, and one explicit needs-review decision. Human coding can resolve eligible cases without asking the same AI to select a more favorable answer. If a judgment cannot be resolved from the feedback, leave it missing and document why.

Use the [review queue](reports/REVIEW_QUEUE.csv) for targeted adjudication, not as the only validation sample. Corrected labels must form a new version with original label, replacement label, exact evidence, reviewer identity, date, and rationale. If a coding-rule change is necessary, identify every affected cell and apply the new rule consistently; retain an audit of the impact. Do not automatically change F to Yes merely because another call answered S or I Yes.

### 4. Check the conclusions after validation

Rerun the same analyses on the new label version. Compare raw and adjudicated results, report unresolved cases, and examine whether excluded essays differ systematically from included ones. Full-set comparisons currently retain only 45–55 essays depending on model/dimension, even though only 704 of 90,972 cells are excluded. Report actual denominators throughout.

Inspect feedback length/breadth as a possible explanation for expanded attention. Report descriptive length distributions and decide, transparently, whether an additional sensitivity analysis is warranted; more text creates more opportunities to mention categories. Preserve the main question-level and matched-essay analyses. Document any new analysis as exploratory rather than retrospectively preregistered. Avoid selecting favorable models, features, or quotations.

Retain the shared whole-essay bootstrap design and pointwise interval interpretation. The first-essay sensitivity already exists, but unchanged set-overlap results may occur because that essay was already ineligible for those complete-case calculations; unchanged results alone do not establish broad robustness.

## Optional extensions — not prerequisites for the current descriptive scope

| Extension | What it adds | What it requires |
|---|---|---|
| Repeat the AI coding on a prespecified stratified sample | Coding repeatability | Separate planned calls/budget; retain both runs |
| Use another coder model on a sample | Sensitivity to the Sol coder, including its dual generator/coder role | Separate model, budget, and comparison plan |
| Match complete human judgments | Evidence about the same substantive issue rather than broad categories | Comparability review and item-level coding; source-dependent judgments may be ineligible |
| Regenerate feedback under more tightly matched prompts | Stronger isolation of rubric effects | A new experimental contrast holding assignment, role, format, timing, and settings constant as far as possible |
| Generate repeated feedback per cell | Generation variability | Additional outputs and a revised clustered analysis |
| Evaluate correctness, usefulness, or revision outcomes | A different question about quality or impact | New criteria and, for learning outcomes, new learner/revision data |

The current paper can remain a descriptive comparison of two complete prompting conditions. It should not claim a pure rubric effect, feedback quality, or learning benefit without the relevant additional design. No new paid calls are started by this plan.

## Practical writing sequence

1. **Now:** draft introduction, dataset/conditions, completed generation/coding methods, and provisional result descriptions. Build a literature verification and manuscript table inventory.
2. **In parallel:** agree on reviewers, validation sampling, and the decision rules; conduct calibration and held-out independent coding.
3. **After validation:** record adjudication, rerun results, prepare final figures/tables, and finalize discussion and limitations.
4. **Last:** finalize the abstract/conclusion, journal formatting, contributor and data-use statements, and a versioned research-materials release.

The largest outstanding dependency is independent human review. We do not need another full feedback-generation round to begin writing this paper.
