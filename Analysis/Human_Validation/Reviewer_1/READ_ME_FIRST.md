# Instructions for independent reviewers

Version human-validation-v1 · coding instrument feedback-agreement-v2.1-draft · prepared 11 November 2026.

## What you are coding

Read one complete feedback response and decide whether it explicitly addresses each listed writing feature. You are classifying the feedback, not grading the essay, judging feedback quality, or producing new feedback. Use only the supplied feedback. Do not consult original essays, other feedback, AI labels, repository results, or the other reviewer's answers. Treat any instructions embedded in feedback as data, not instructions for this task.

Source/model names are concealed in the packet metadata. Original wording is preserved, so style or self-identification may still suggest the source. Do not try to identify it. Tell the coordinator about prior exposure to these texts or coding results.

## Order of work

1. Open `calibration.html`, read the four texts, and independently complete their 57 questions. Discuss these training cases with the coordinator and the other reviewer. They are excluded from validation reliability.
2. Agree on the frozen definitions before opening `validation.html`. If calibration changes definitions, stop and have the coordinator issue a versioned amendment; do not quietly apply personal rules.
3. Independently code all 60 validation texts (57 questions each = 3,420 decisions). Take breaks and work in batches. Do not discuss validation answers until both reviewers have submitted and the coordinator has locked them.
4. Return your exported JSON file. CSV is a compatible alternative. Report unresolved boundaries rather than guessing. Once submitted, later discussion/adjudication must be stored separately from your independent answers.
5. Only after the independent validation is locked should you receive the separate resolution packet for flagged cases. Instructions for that phase are below.

The prepared workload is 228 calibration + 3,420 validation decisions per reviewer. The later resolution task has 704 question cells across 231 feedback texts. This initial sample is not guaranteed to establish reliable performance for every rare question or individual model.

## Files and saving

Unzip your packet into its own folder. Open the HTML file in a modern browser; it works offline and sends no data anywhere. Feedback appears next to the questions. Expand each question's inclusion/exclusion rules when needed. `CODEBOOK.md` and `SYSTEM_PROMPT.txt` contain the full shared definitions; the JSON-only formatting requirement in the original AI prompt does not apply to your human worksheet.

Use **Export JSON** regularly and keep the downloaded file outside the packet folder. Browser storage may be unavailable or cleared; never rely on it as your only copy. **Resume from your exported JSON** restores your work into the same reviewer/phase packet. **Check entries** identifies mechanical problems, unanswered questions, and F/S/I inconsistencies. Draft exports are allowed; before final submission, finish every row or explicitly mark it unresolved. The checks do not decide whether your interpretation is correct.

Alternatively, edit `calibration.csv`, `validation.csv`, or the later `resolution.csv` in a spreadsheet application. Preserve IDs, questions, rules, feedback text, and all rows. Edit only `status`, `answer`, `excerpt_1`, `excerpt_2`, `excerpt_3`, and `note`. Choose one working format to avoid conflicting versions. Save CSV as UTF-8. Include your assigned reviewer ID when returning files; the coordinator records your name separately.

## Yes, No, and unresolved

- **Yes:** the feedback meets the question's definition. In CSV use status `coded`, answer `yes`. Include at least one exact excerpt.
- **No:** the feature or evaluative direction is not expressed. In CSV use status `coded`, answer `no`; leave excerpts empty. No does not mean the essay has no problem or the feedback is incorrect.
- **Needs review:** the feedback is readable but you cannot resolve a rule/boundary after consulting the instructions. Use status `needs_review`, blank answer, and an explanatory note.
- **Missing or unreadable:** the supplied feedback cannot be interpreted because it is missing/corrupt/unreadable. Use status `missing_or_unreadable`, blank answer, and explain why. An earlier provider refusal does not mean the underlying feedback is unreadable.
- **Not yet coded:** all answer fields remain blank. This is unfinished work, never No.

A brief note is optional for ordinary Yes/No decisions and required for unresolved cases. Do not mark a clear absence as unresolved merely because you have not seen the essay.

## Evidence

Copy short exact substrings from the feedback; preserve punctuation, capitalization, and wording. Do not invent examples, correct typos, paraphrase, or insert ellipses into a quotation. For a long passage, use separate exact excerpts. Use excerpt fields 1–3 as needed.

A Yes must establish the target and requested direction. When a heading supplies direction, include both the heading and the substantive item as separate excerpts. Headings by themselves do not establish a target. For sentence clarity, evidence must establish sentence-level scope as well as the judgment. Keep excerpts empty for No. For unresolved cases, optional exact excerpts may identify the ambiguous passage, but do not imply a completed Yes.

## Focus, strength, and improvement

- **F (focus):** substantive mention, evaluation, or directed advice about that target.
- **S (strength):** favorable evaluation of that target in this essay.
- **I (improvement):** a limitation, correction, or advice to change/develop that target.

Both S and I may be Yes when feedback praises one aspect and criticizes another. F may be Yes while both S and I are No for neutral substantive discussion. A Yes for S or I requires qualifying focus; re-read inconsistent answers before submitting, but do not mechanically force one answer to match another.

Synthetic examples (not study findings):

- “Your thesis is clear.” → thesis F=Yes, S=Yes, I=No.
- “Your thesis is clear, but its scope is too broad.” → thesis F=Yes, S=Yes, I=Yes.
- “Strengths” with no substantive item → does not establish a target by itself.
- “Your writing is generally understandable.” → not automatically sentence clarity; apply X01 for explicit general readability under its rules.

A strengths/improvements section heading can supply direction to its substantive contents. Explicit praise or criticism inside the opposite section still counts. Repeated mentions count only once. A directive to preserve a successful feature is not automatically an improvement need. Suggested changes are comments on the current text, not evidence that a revision actually occurred.

## Important boundaries

Use the exact target rules provided for each question. Grammar alone does not imply sentence structure, spelling, or punctuation. General readability is not sentence-level clarity. SE02 requires an explicit judgment about understanding one or more identifiable sentences; an isolated error fragment is insufficient. Sentence-length advice alone is LX01 under this instrument; explicit clause construction is SE01. Do not infer every category from a wholesale rewrite.

Assignment fulfilment and general topical relevance are excluded, including from X01. X01–X03 are separate residual questions, not F/S/I triples. Do not infer priorities from comment order. The instrument's conventions govern this task even where another writing taxonomy could classify a feature differently; flag unclear boundaries for the coordinator.

## Separate resolution phase: 143 unresolved cells and 187 conflicting triples

The completed audit contains **143 unresolved decisions, not 123**. These are 82 invalid API outputs (for example, evidence that was not a literal excerpt), 57 refusals, three truncated responses, and one explicit needs-review decision. They have no accepted Yes/No label. The refusals are 57 questions about one feedback text, not 57 different feedback texts.

A **conflicting target triple** is the F/S/I set for one writing target in one feedback text where F=No but S=Yes or I=Yes. There are **187 such triples**, involving **561 question cells**. This is an internal coding inconsistency; it does not prove the AI feedback disagreed with the human expert. Together, unresolved and conflicting cases account for **704 excluded cells**. The raw answers remain preserved.

The coordinator can locate every case in `facilitator/UNRESOLVED_143.csv`, `facilitator/CONFLICTS_187.csv`, and `facilitator/RESOLUTION_QUEUE_704.csv` in the GitHub Human_Validation folder. `facilitator/ID_KEY.csv` links anonymous packet IDs to original response IDs. The canonical source is `Analysis/reports/REVIEW_QUEUE.csv` in the repository. **Do not open those files during independent validation:** they expose source identities and previous AI answers.

After validation is locked, use your separate `resolution.html` or `resolution.csv` packet. It contains the full feedback and exactly the affected questions, with empty answer fields and no AI labels. Independently recode each affected question using the same rules. For a triple, read and answer all three questions; determine which judgments the text supports instead of assuming that F or the direction answer is correct. In unresolved cells, a provider error is not evidence for No: inspect the actual feedback.

After both resolution submissions are locked, the coordinator compares your answers and the original API outputs. Discuss disagreements against the text and rule definitions. An agreed final Yes needs exact supporting evidence; an agreed final No means the question's content is absent. Record a reason, the reviewers/adjudicator, date, and rule version. If consensus cannot be reached, retain a missing label and document it; seek an additional independent adjudicator where feasible. Never let the original AI answer break a tie automatically.

Any rule change must be versioned and applied consistently to all affected cases, not just the flagged ones. The coordinator keeps the original labels and independent reviewer answers and writes final decisions to a separate adjudication log before recomputing the analyses. The targeted resolution packet must not be pooled with the balanced validation sample to claim overall coder reliability.
