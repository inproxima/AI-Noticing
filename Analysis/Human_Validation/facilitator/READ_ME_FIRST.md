# Coordinator instructions — do not distribute with blinded packets

## Distribution and order

Give each reviewer only their own `Reviewer_1.zip` or `Reviewer_2.zip` from the parent folder. These contain the instructions, codebook, four calibration texts, 60 validation texts, offline coding forms, and blank CSV alternatives. Both reviewers receive the same texts and questions. Source labels, original response IDs, model IDs, and AI answers are absent from the distributed materials. Original prose can still reveal source cues; perfect blinding is not claimed.

Do not give reviewers the entire repository, `facilitator` folder, result dashboards, or resolution packets before they lock validation answers. The repository contains unblinded data. If someone has already viewed it, document their exposure and consider a different independent reviewer or unexposed sample. After separate calibration work and discussion, freeze the rules. If definitions change, amend the instrument and packets before validation; never silently change instructions midstream.

After both independent validation submissions are received, preserve them unchanged and calculate pre-adjudication reviewer–reviewer and reviewer–AI agreement. Only then release `Resolution_Reviewer_1.zip` and `Resolution_Reviewer_2.zip`. Their 704 rows address the full flagged queue, not a representative sample. They contain no AI answers. Collect fresh independent responses before exposing the original AI labels during adjudication.

## Sampling and scope

`ID_KEY.csv` maps K (calibration), V (validation), and D (resolution) IDs to source response, writer, condition, and generator. The [sample manifest](../SAMPLE_MANIFEST.json) freezes the design.

The validation panel has 60 distinct essays: 20 H texts, 20 R1 texts (two per generator), and 20 C texts (two per generator). All sixteen texts in the earlier held-out plan are retained, and additional texts were selected with a fixed seed using source/model/essay metadata only. Known development essays are excluded. The prior 4+16 planning allocation and its 20-text cap are archived in `ORIGINAL_PLAN.json`; this package explicitly expands it to 4+60 per reviewer. The seed, retained cases, and expanded design are documented; no selection used coding outcomes.

This is a source-balanced validation panel, not a sample proportional to the full corpus (which has far more AI texts than H). Report source strata and per-question denominators. Avoid interpreting one pooled number as natural corpus prevalence. There are only two cases per AI model/condition, so the panel does not support precise model-specific coding-reliability claims. Rare labels may still need additional validation. Plan any enrichment separately and label it as targeted. Human coding is held out from instrument-development essays, not from the already completed automated coding pass.

Do not replace validation cases because they happen to have an AI error or conflict. Report coverage, abstentions, and errors; hiding them would overstate coder performance. Keep targeted resolution and calibration results out of held-out reliability estimates.

## Returned fields and checks

HTML JSON and CSV returns have identical IDs and editable fields. Accept only the expected reviewer, phase, packet IDs, and questions. Compare feedback and rule text to the issued packet; disregard altered metadata. Validate `coded`+yes/no; unresolved status+blank answer+note; exact excerpts for Yes; no excerpts for No; and F/S/I logical consistency. Preserve each independent submission before discussion or corrections. Never fill blanks with No.

Record reviewer names/qualifications and dates separately from packet IDs. For independent coding agreement, report each question's counts, prevalence, observed agreement, kappa and positive/negative agreement where defined, plus unresolved rates. The human validation panel and source strata have limited denominators; do not collapse 57 heterogeneous questions into a headline kappa. Use essay-level uncertainty if estimated; each validation text here comes from a distinct essay. Evaluate raw usable AI codes against reviewers, including flagged raw labels, and separately disclose invalid/missing AI responses. `analysis_eligible` refers to the earlier substantive study, not permission to selectively remove AI errors from the validation benchmark.

`VALIDATION_AI_LABELS.csv` supplies the original AI answers and flags for all 3,420 validation cells. Do not disclose it to reviewers before submission. After reliability is calculated, consensus labels can be recorded in a new version. Consensus is not a substitute for measuring independent agreement.

## Where the flagged decisions are

- [UNRESOLVED_143.csv](UNRESOLVED_143.csv): all **143** cells with no accepted Yes/No. The count 123 in the request is not supported by the audit. These comprise 82 invalid outputs, 57 refusals, three truncations, and one needs-review decision. The 57 refusals concern all questions for one feedback text.
- [CONFLICTS_187.csv](CONFLICTS_187.csv): one row for each of **187** target triples, showing original F/S/I answers and source identifiers. F=No conflicts with S=Yes and/or I=Yes. Each requires reviewing all three target questions.
- [RESOLUTION_QUEUE_704.csv](RESOLUTION_QUEUE_704.csv): the complete union of 143 unresolved cells and 561 cells from conflicting triples, with original evidence, status, notes, and invalid candidate output when available.
- [ADJUDICATION_LOG.csv](ADJUDICATION_LOG.csv): blank final-decision fields, with stable IDs and original status/answers preserved. There are 704 rows. Enter reviewer decisions, final status/answer, literal excerpts, rationale, adjudicator, date, and rule version.
- Canonical sources: [original review queue](../../reports/REVIEW_QUEUE.csv), [conflict list](../../reports/CONSISTENCY_FLAGS.json), and [run summary](../../reports/summary.json).

These are coding problems. They do not demonstrate substantive disagreement between the feedback generator and the historical human expert.

## How to adjudicate

1. Obtain each reviewer's fresh coding of the underlying full feedback; a refusal or malformed API response is not the text being coded.
2. Compare reviewer answers, then inspect original AI evidence and the precise inclusion/exclusion rule. Resolve a nonliteral quotation by locating genuine supporting text, not by paraphrasing a quote to make an AI answer look valid. If there is no support, a new human judgment can be No.
3. For a triple, consider all three questions. F may need to become Yes, S/I may need to become No, or several answers may change. Both S and I can remain Yes if the feedback is mixed. Never apply automatic logical repair.
4. Resolve through evidence-based discussion. Record a consensus only when reached. If disagreement persists, retain missing/needs_review and request a third independent adjudicator if feasible. The original AI result is not a deciding vote.
5. Store new labels separately; never overwrite raw responses or independent submissions. If a rule changes, version the rule and assess every potentially affected case in the corpus, not only this queue. Record all additional corrections beyond the queue in a new keyed log.
6. Create a documented derived-label version and rerun substantive analyses, reporting changed conclusions and remaining missingness. No labels or findings have been changed by preparing these materials.
