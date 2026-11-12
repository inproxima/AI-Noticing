"""Offline request construction, annotation checks, and paired agreement utilities.

This module makes no API calls. Dataset-level reporting follows PROTOCOL.md;
these functions intentionally do not pool heterogeneous features into one kappa.
"""
import hashlib
import json
import math
import random
from collections import defaultdict


def build_coding_job(feedback, question, bank, system_prompt):
    """One question only. Identifying metadata stays outside the model messages."""
    context = []
    if question["dimension"] == "residual":
        context = [dict(code_id=q["code_id"], label=q["label"],
                        include=q["target_yes_rule"], exclude=q["target_no_rule"])
                   for q in bank["questions"] if q["dimension"] == "F"]
    body = dict(feedback_text=feedback["feedback_text"], question=question,
                boundary_context=context)
    messages = [dict(role="system", content=system_prompt),
                dict(role="user", content=json.dumps(body, ensure_ascii=False))]
    digest = hashlib.sha256(json.dumps(messages, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    return dict(response_id=feedback["response_id"], question_id=question["question_id"],
                codebook_version=bank["version"], messages_sha256=digest, messages=messages,
                status="offline_preview_not_dispatched")


def validate_answer(answer, feedback_text, question_id):
    """Mechanical validation only; semantic evidence is checked by reviewers."""
    keys = {"question_id", "status", "answer", "feedback_quotes", "note"}
    if set(answer) != keys or answer["question_id"] != question_id:
        raise ValueError("Wrong question or answer fields")
    status, value = answer["status"], answer["answer"]
    if status not in ("coded", "missing_or_unreadable", "needs_review"):
        raise ValueError("Unknown status")
    if (status == "coded" and value not in ("yes", "no")) or (status != "coded" and value is not None):
        raise ValueError("Unresolved decisions must be null, not No")
    quotes = answer["feedback_quotes"]
    if not isinstance(quotes, list) or any(not isinstance(x, str) or not x or x not in feedback_text for x in quotes):
        raise ValueError("Evidence must contain exact, nonempty feedback excerpts")
    if value == "yes" and not quotes:
        raise ValueError("Yes requires evidence")
    if value == "no" and quotes:
        raise ValueError("No uses an empty evidence array")
    if not isinstance(answer["note"], str):
        raise ValueError("Note must be text")
    return True


def load_annotations(records, feedback_by_id, bank):
    """Reject duplicates, invented quotes, and internally inconsistent final labels.

    Missing questions and unresolved statuses remain None on lookup. Resolve
    contradictions by an audited review before analysis, never automatic editing.
    """
    known = {q["question_id"] for q in bank["questions"]}
    labels = defaultdict(dict)
    for row in records:
        rid = row["response_id"]
        if rid not in feedback_by_id or row["question_id"] not in known:
            raise ValueError("Unknown feedback or question")
        answer = {k:v for k,v in row.items() if k != "response_id"}
        validate_answer(answer, feedback_by_id[rid]["feedback_text"], row["question_id"])
        if row["question_id"] in labels[rid]:
            raise ValueError("Duplicate label; select an audited final record explicitly")
        labels[rid][row["question_id"]] = None if row["answer"] is None else row["answer"] == "yes"
    for decisions in labels.values():
        for q in known:
            if q.endswith("_F") and decisions.get(q) is False:
                if decisions.get(q[:-1] + "S") is True or decisions.get(q[:-1] + "I") is True:
                    raise ValueError("Direction Yes with focus No requires review")
    return dict(labels)


def binary_agreement(pairs):
    """Pairs are (human, AI) booleans or None. None is never treated as False."""
    counts = dict(both_yes=0, human_only=0, ai_only=0, both_no=0)
    missing = 0
    for h, a in pairs:
        if h is not None and type(h) is not bool or a is not None and type(a) is not bool:
            raise ValueError("Use booleans or None, not truthy strings/numbers")
        if h is None or a is None:
            missing += 1
            continue
        counts["both_yes" if h and a else "human_only" if h else "ai_only" if a else "both_no"] += 1
    a, b, c, d = (counts[x] for x in ("both_yes", "human_only", "ai_only", "both_no"))
    n = a+b+c+d
    ratio = lambda x, y: x/y if y else None
    # Exact integer denominator avoids numerical confusion in invariant samples.
    expected_numerator = (a+b)*(a+c) + (c+d)*(b+d)
    kappa_denominator = n*n - expected_numerator
    return dict(**counts, n=n, missing_pairs=missing,
                human_yes_rate=ratio(a+b, n), ai_yes_rate=ratio(a+c, n),
                observed_agreement=ratio(a+d, n),
                expected_agreement=ratio(expected_numerator, n*n),
                kappa=ratio(n*(a+d)-expected_numerator, kappa_denominator),
                positive_agreement=ratio(2*a, 2*a+b+c),
                negative_agreement=ratio(2*d, 2*d+b+c))


def target_set(labels, question_ids):
    """All requested labels must be resolved before computing set overlap."""
    values = [labels.get(q) for q in question_ids]
    if any(v is None for v in values):
        return None
    if any(type(v) is not bool for v in values):
        raise ValueError("Resolved labels must be booleans")
    return {q for q,v in zip(question_ids, values) if v}


def set_overlap(human, ai):
    if human is None or ai is None:
        return dict(status="missing_labels", jaccard=None, ai_covered_by_human=None, human_covered_by_ai=None)
    common, union = human & ai, human | ai
    return dict(status="coded", human_targets=len(human), ai_targets=len(ai), shared=len(common),
                human_only=len(human-ai), ai_only=len(ai-human), both_empty=not union,
                jaccard=len(common)/len(union) if union else None,
                ai_covered_by_human=len(common)/len(ai) if ai else None,
                human_covered_by_ai=len(common)/len(human) if human else None)


def paired_condition_agreement(rows, *, resampled=False):
    """Compare H/R1 and H/C on the same essay subset for ONE model/question.

    rows contain writer_id,human,rubric,unstructured. Duplicating a human for
    different models is not an independent observation; call per fixed model.
    Set resampled=True only after drawing whole essay clusters with replacement.
    """
    if not resampled and len({r["writer_id"] for r in rows}) != len(rows):
        raise ValueError("One row per essay/model/question is required")
    complete = [r for r in rows if all(r.get(k) is not None for k in ("human", "rubric", "unstructured"))]
    r1 = binary_agreement([(r["human"], r["rubric"]) for r in complete])
    c = binary_agreement([(r["human"], r["unstructured"]) for r in complete])
    differences = {k: r1[k]-c[k] if r1[k] is not None and c[k] is not None else None
                   for k in ("kappa", "observed_agreement", "positive_agreement", "negative_agreement")}
    return dict(total_essays=len(rows), complete_triplets=len(complete),
                excluded_incomplete=len(rows)-len(complete), rubric=r1, unstructured=c,
                rubric_minus_unstructured=differences)


def cluster_draws(writer_ids, repetitions=5000, seed=20261111):
    """Generate once; reuse every draw across ALL models, conditions and questions."""
    ids = list(writer_ids)
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("Provide unique essay IDs")
    rng = random.Random(seed)
    return [[rng.choice(ids) for _ in ids] for _ in range(repetitions)]


def bootstrap_series(essay_groups, statistic, draws):
    """Keep each complete essay cluster together. statistic returns one scalar."""
    return [statistic([row for writer in draw for row in essay_groups[writer]]) for draw in draws]


def interval(values):
    valid = sorted(x for x in values if x is not None and math.isfinite(x))
    def quantile(p):
        if not valid:
            return None
        pos = p*(len(valid)-1)
        low, high = math.floor(pos), math.ceil(pos)
        return valid[low] + (pos-low)*(valid[high]-valid[low])
    return dict(lower=quantile(.025), upper=quantile(.975), valid_resamples=len(valid),
                total_resamples=len(values), undefined_resamples=len(values)-len(valid),
                method="pointwise percentile interval among defined replicates; inspect sparsity")
