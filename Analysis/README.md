# Combined analysis

[Complete profiles and comparisons](reports/OVERVIEW.html) · [Feedback/code/excerpt viewer](reports/REVIEW.html) · [Narrative results](reports/ANALYSIS_SUMMARY.md) · [Review work](reports/REVIEW_SUMMARY.md) · [Data dictionary](DATA_DICTIONARY.md)

[Paired condition differences](reports/PAIRED_CONDITION_DIFFERENCES.csv) · [All category agreement](reports/AGREEMENT_BY_QUESTION.csv) · [All feature profiles](reports/FEATURE_PROFILES.csv) · [Sensitivity analysis](reports/sensitivity_excluding_essay_1/ANALYSIS_SUMMARY.md)

[Codebook](CODEBOOK.md), [exact question bank](codebook.frozen.json), [coder system prompt](SYSTEM_PROMPT.txt), [answer schema](local_response.schema.json), [coding settings](config.json), [job/request hashes](jobs.jsonl), [raw coding attempts](reports/RAW_ATTEMPTS.jsonl.gz), [mechanical validation](reports/FINAL_VALIDATION.json).

## Human validation

[Reviewer materials, instructions, sample design, and resolution workflow](Human_Validation/README.md) are prepared for two reviewers. Independent human validation remains pending.

## Reproduce offline

From the repository root, install `Analysis/code/requirements.txt` in your Python environment, then run:

```sh
python3 Analysis/code/reproduce.py
```

This recomputes the main and first-essay-excluded analyses with 5,000 shared whole-essay bootstrap draws and compares all 12 CSV tables byte-for-byte. No API calls or keys are needed. Python 3.13 and NumPy were used for the packaged reproduction check. The statistical implementation is preserved; only its file locations and I/O adapter were made portable. Raw coding and original generation are not rerun.

[Remaining work and writing sequence](NEXT_STEPS.md)

[Research-paper outline](PAPER_OUTLINE.md) · [Source dataset provenance](dataset_provenance.json) · [Dataset license](DATA_LICENSE.md)

Export note: credential-like text was redacted from six provider error payloads in the raw coding-attempt archive. No feedback text, coding answer, or supporting excerpt was changed. See [redaction audit](EXPORT_REDACTIONS.json). The source workspace retains the original records.
