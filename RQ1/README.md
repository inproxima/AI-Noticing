# RQ1: Rubric-guided AI and human feedback

76 first drafts, 76 human feedback texts, and 760 AI feedback texts from ten models. Condition `R1` is compared with `H`.

- [Essays](essays.jsonl): writer_id and draft1.
- [Human feedback](human_feedback.jsonl) and [AI feedback](ai_feedback.jsonl): original text with stable IDs and hashes.
- [Generation records](generation_records.jsonl): actual request bodies, returned feedback, raw response, provider/settings metadata; no authorization headers.
- [Essay/model pairings](pairs.jsonl).
- [Raw yes/no matrix](YES_NO_MATRIX.csv), [codes and literal excerpts](CODES_AND_EVIDENCE.csv), [review queue](REVIEW_QUEUE.csv).
- [Analysis labels](ANALYSIS_LABELS.jsonl): unresolved/conflicting decisions are null, never No.
- [Category agreement](results/AGREEMENT_BY_QUESTION.csv), [available-pair agreement](results/AVAILABLE_PAIR_AGREEMENT.csv), [feature profiles](results/FEATURE_PROFILES.csv), [overlap summary](results/SET_OVERLAP_SUMMARY.csv), [per-essay overlap](results/PER_ESSAY_SET_OVERLAP.csv).

Human texts and labels are identical in both RQ folders and are duplicated for convenience, not independent observations. Primary agreement estimates use the same usable H/R1/C subset; use the available-pair file for this condition alone. Join codes by response_id/question_id; join feedback to essays by writer_id.

[Shared methods and interpretation](../README.md) · [Coding rules](../Analysis/CODEBOOK.md)
