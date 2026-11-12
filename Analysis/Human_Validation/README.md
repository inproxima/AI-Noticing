# Human validation and resolution materials

Prepared 11 November 2026. **No human labels have been collected.** This package provides blank independent coding forms for two reviewers and a separate workflow for resolving the full flagged queue.

## Start here

- [Reviewer instructions](REVIEWER_INSTRUCTIONS.md): what to code, Yes/No rules, exact excerpts, saving, and resolution procedures.
- [Reviewer 1 packet](Reviewer_1.zip) and [Reviewer 2 packet](Reviewer_2.zip): download and unzip; open `READ_ME_FIRST.md`, then `calibration.html`. The same files are browsable in [Reviewer_1](Reviewer_1/) and [Reviewer_2](Reviewer_2/).
- [Sample manifest](SAMPLE_MANIFEST.json): four calibration texts and 60 held-out texts across 60 distinct essays; 20 human, 20 rubric-guided, 20 unstructured; two texts per AI model in each condition. Each reviewer has 228 calibration and 3,420 validation decisions.
- [Coordinator instructions](facilitator/READ_ME_FIRST.md): source key, original AI labels, sampling, and adjudication. **Do not give this folder or the full repository to reviewers during independent validation.**

The HTML forms work offline, display full feedback next to exact yes/no questions and rules, and provide three excerpt fields plus a note field. Export JSON regularly; autosave is only a convenience. CSV alternatives contain the full text, questions, rules, and blank answer fields. No fields are prefilled with AI answers. The same frozen definitions apply to both reviewers. Original wording is preserved, so source anonymity is limited to metadata masking.

## Separate flagged-case resolution

The audited count is **143 unresolved decisions, not 123**. There are also **187 conflicting target triples**, comprising 561 cells. The combined resolution workload is **704 cells across 231 feedback texts**. This is separate from the balanced validation sample.

A conflict means focus=No but strength=Yes or improvement=Yes for the same target and feedback. The answers cannot all be consistent under this coding instrument. It does not mean the feedback itself is bad or disagrees with a human expert.

After independent validation is locked, distribute [Resolution Reviewer 1](Resolution_Reviewer_1.zip) and [Resolution Reviewer 2](Resolution_Reviewer_2.zip). Both independently recode the actual feedback before seeing original labels. The coordinator then uses the [unresolved list](facilitator/UNRESOLVED_143.csv), [conflict list](facilitator/CONFLICTS_187.csv), [full queue](facilitator/RESOLUTION_QUEUE_704.csv), and [adjudication log](facilitator/ADJUDICATION_LOG.csv). Instructions explain how to record final labels with exact excerpts and reasons without replacing original data.

## Interpretation and reproducibility

This is an initial source-balanced validation panel, not a precision guarantee for rare questions or each individual model. Report source strata; do not treat it as corpus-proportional prevalence. The previous sixteen held-out cases are retained and the remaining selection uses metadata only. Known development essays are excluded. Do not substitute cases based on coding performance. Calibration and targeted resolution are not part of held-out reliability estimates.

[Packet checks](PACKET_VALIDATION.json) verify counts, blank fields, source-text fidelity, question/rule fidelity, metadata masking, coverage of the complete flagged queue, and form syntax. This mechanical validation does not establish human coding reliability. [Generation script](code/build_packets.py) and [checks](code/validate_packets.py) preserve reproducibility. The offline forms make no API calls.

[Study README](../../README.md) · [Paper outline](../PAPER_OUTLINE.md) · [Remaining work](../NEXT_STEPS.md)
