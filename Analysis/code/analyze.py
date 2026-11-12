"""Descriptive paired agreement; missing and conflicting labels stay missing."""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import warnings
import overview

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('coding_export', ROOT / 'code/export.py')
export = importlib.util.module_from_spec(spec); spec.loader.exec_module(export)
run = export.run; b = run.b; OUT = ROOT / 'reports'
METRICS = ['observed_agreement', 'kappa', 'positive_agreement', 'negative_agreement', 'human_yes_rate', 'ai_yes_rate']


def divide(x, y):
    x, y = np.broadcast_arrays(np.asarray(x, dtype=float), np.asarray(y, dtype=float))
    return np.divide(x, y, out=np.full(x.shape, np.nan), where=y != 0)


def agreement_counts(a, bb, c, d):
    n = a + bb + c + d
    expected = (a + bb) * (a + c) + (c + d) * (bb + d)
    return {'both_yes': a, 'human_only': bb, 'ai_only': c, 'both_no': d, 'n': n,
            'observed_agreement': divide(a + d, n), 'kappa': divide(n * (a + d) - expected, n * n - expected),
            'positive_agreement': divide(2 * a, 2 * a + bb + c),
            'negative_agreement': divide(2 * d, 2 * d + bb + c),
            'human_yes_rate': divide(a + bb, n), 'ai_yes_rate': divide(a + c, n)}


def agreement(human, ai, mask, weights):
    pieces = [(mask & (human == 1) & (ai == 1)), (mask & (human == 1) & (ai == 0)),
              (mask & (human == 0) & (ai == 1)), (mask & (human == 0) & (ai == 0))]
    point = agreement_counts(*(p.sum(axis=0).astype(float) for p in pieces))
    draws = agreement_counts(*(np.einsum('bi,ij->bj', weights, p.astype(float), optimize=False) for p in pieces))
    return point, draws


def scalar(value):
    return float(value) if np.isfinite(value) else None


def ci(values):
    valid = values[np.isfinite(values)]
    if not len(valid): return {'lower': None, 'upper': None, 'valid_resamples': 0, 'undefined_resamples': len(values)}
    low, high = np.quantile(valid, [.025, .975])
    return {'lower': float(low), 'upper': float(high), 'valid_resamples': len(valid), 'undefined_resamples': len(values) - len(valid)}


def draw_weights(writers, repetitions, seed=20261111):
    # Reuse the existing protocol's Python-random essay draws exactly.
    samples = run.measurement.cluster_draws(writers, repetitions, seed)
    position = {w: i for i, w in enumerate(writers)}
    weights = np.zeros((repetitions, len(writers)), dtype=float)
    for i, sample in enumerate(samples):
        for w in sample: weights[i, position[w]] += 1
    return weights


def mean_and_draws(values, weights):
    good = np.isfinite(values)
    point = np.nanmean(values) if np.any(good) else np.nan
    boot = divide(np.einsum('bi,i->b', weights, np.where(good, values, 0), optimize=False),
                  np.einsum('bi,i->b', weights, good.astype(float), optimize=False))
    return scalar(point), ci(boot)


def set_metrics(human, ai):
    valid = np.all(human >= 0, axis=1) & np.all(ai >= 0, axis=1)
    h = human == 1; a = ai == 1
    shared = np.sum(h & a, axis=1); union = np.sum(h | a, axis=1)
    hn = np.sum(h, axis=1); an = np.sum(a, axis=1)
    values = {'jaccard': divide(shared, union), 'human_covered_by_ai': divide(shared, hn),
              'ai_covered_by_human': divide(shared, an), 'human_targets': hn.astype(float),
              'ai_targets': an.astype(float), 'shared_targets': shared.astype(float),
              'ai_only_targets': np.sum(a & ~h, axis=1).astype(float),
              'human_only_targets': np.sum(h & ~a, axis=1).astype(float)}
    for value in values.values(): value[~valid] = np.nan
    return valid, values


def analyze(repetitions=5000, output=None, exclude_essay_1=False):
    target = output or OUT
    target.mkdir(exist_ok=True)
    summary = b.read(OUT / 'summary.json')
    assert summary['dispatch_finished'], 'Full descriptive analysis waits until every planned question has finished dispatch'
    cfg = b.read(ROOT / 'config.json'); bank = b.read(ROOT / 'codebook.frozen.json')
    questions = bank['questions']; qids = [q['question_id'] for q in questions]
    inventory = run.lines(ROOT / 'source_inventory.jsonl'); pairs = run.lines(ROOT / 'pairs.jsonl')
    writers = list(dict.fromkeys(r['writer_id'] for r in inventory if r['condition'] == 'H'))
    if exclude_essay_1: writers.remove('2018argrewrite_1')
    models = list(dict.fromkeys(p['model_id'] for p in pairs)); wi = {w: i for i, w in enumerate(writers)}
    qi = {q: i for i, q in enumerate(qids)}
    labels = {r['response_id']: np.full(57, -1, dtype=np.int8) for r in inventory}
    for row in run.lines(OUT / 'ANALYSIS_LABELS.jsonl'):
        labels[row['response_id']][qi[row['question_id']]] = {'yes': 1, 'no': 0, None: -1}[row['answer']]
    human_ids = {r['writer_id']: r['response_id'] for r in inventory if r['condition'] == 'H'}
    human = np.array([labels[human_ids[w]] for w in writers])
    by_pair = {(p['writer_id'], p['model_id']): p for p in pairs}
    weights = draw_weights(writers, repetitions)
    agreement_rows = []; contrast_rows = []; available_rows = []; set_rows = []; set_summary = []; profile_rows = []; breadth_rows = []
    for mid in models:
        arrays = {condition: np.array([labels[by_pair[(w, mid)][key]] for w in writers])
                  for condition, key in [('R1', 'rubric_response_id'), ('C', 'unstructured_response_id')]}
        matched = (human >= 0) & (arrays['R1'] >= 0) & (arrays['C'] >= 0)
        points = {}; draws = {}
        for condition, ai in arrays.items():
            points[condition], draws[condition] = agreement(human, ai, matched, weights)
            avail, _ = agreement(human, ai, (human >= 0) & (ai >= 0), weights[:1])
            for j, q in enumerate(questions):
                identity = {'model_id': mid, 'condition': condition, 'question_id': q['question_id'], 'target': q['label'], 'dimension': q['dimension']}
                row = {**identity, 'paired_essays': int(points[condition]['n'][j]), 'excluded_essays': len(writers) - int(points[condition]['n'][j])}
                for metric in ['both_yes', 'human_only', 'ai_only', 'both_no', *METRICS]:
                    row[metric] = scalar(points[condition][metric][j])
                    if metric in METRICS:
                        row.update({metric + '_ci_' + k: v for k, v in ci(draws[condition][metric][:, j]).items()})
                agreement_rows.append(row)
                available_rows.append({**identity, **{k: scalar(v[j]) for k, v in avail.items()}, 'missing_pairs': len(writers) - int(avail['n'][j])})
                valid = ai[:, j] >= 0
                profile_rows.append({**identity, 'usable_texts': int(valid.sum()), 'yes_texts': int(np.sum(ai[:, j] == 1)),
                                     'no_texts': int(np.sum(ai[:, j] == 0)), 'unresolved_texts': int(np.sum(~valid)),
                                     'yes_rate': float(np.mean(ai[valid, j])) if np.any(valid) else None})
        for j, q in enumerate(questions):
            row = {'model_id': mid, 'question_id': q['question_id'], 'target': q['label'], 'dimension': q['dimension'], 'paired_essays': int(matched[:, j].sum())}
            for metric in METRICS:
                row[metric + '_R1_minus_C'] = scalar(points['R1'][metric][j] - points['C'][metric][j])
                row.update({metric + '_difference_ci_' + k: v for k, v in ci(draws['R1'][metric][:, j] - draws['C'][metric][:, j]).items()})
            contrast_rows.append(row)
        for dim in ['F', 'S', 'I']:
            indices = [i for i, q in enumerate(questions) if q['dimension'] == dim]
            h = human[:, indices]
            outputs = {c: set_metrics(h, a[:, indices]) for c, a in arrays.items()}
            common = outputs['R1'][0] & outputs['C'][0]
            for condition, (valid, values) in outputs.items():
                for i, w in enumerate(writers):
                    set_rows.append({'writer_id': w, 'model_id': mid, 'condition': condition, 'dimension': dim,
                                     'all_18_codes_usable': bool(valid[i]), 'matched_triplet_usable': bool(common[i]),
                                     **{k: scalar(v[i]) for k, v in values.items()}})
                row = {'model_id': mid, 'condition': condition, 'dimension': dim,
                       'complete_triplets': int(common.sum()), 'excluded_essays': len(writers) - int(common.sum())}
                for metric, values_array in values.items():
                    selected = values_array.copy(); selected[~common] = np.nan
                    point, interval = mean_and_draws(selected, weights)
                    row[metric + '_mean'] = point
                    row[metric + '_defined_essays'] = int(np.isfinite(selected).sum())
                    row.update({metric + '_ci_' + k: v for k, v in interval.items()})
                set_summary.append(row)
            contrast = {'model_id': mid, 'condition': 'R1_minus_C', 'dimension': dim,
                        'complete_triplets': int(common.sum()), 'excluded_essays': len(writers) - int(common.sum())}
            for metric in outputs['R1'][1]:
                values = outputs['R1'][1][metric] - outputs['C'][1][metric]; values[~common] = np.nan
                point, interval = mean_and_draws(values, weights)
                contrast[metric + '_mean'] = point; contrast[metric + '_defined_essays'] = int(np.isfinite(values).sum())
                contrast.update({metric + '_ci_' + k: v for k, v in interval.items()})
            set_summary.append(contrast)
    for j, q in enumerate(questions):
        valid = human[:, j] >= 0
        profile_rows.append({'model_id': None, 'condition': 'H', 'question_id': q['question_id'], 'target': q['label'], 'dimension': q['dimension'],
                             'usable_texts': int(valid.sum()), 'yes_texts': int(np.sum(human[:, j] == 1)), 'no_texts': int(np.sum(human[:, j] == 0)),
                             'unresolved_texts': int(np.sum(~valid)), 'yes_rate': float(np.mean(human[valid, j])) if np.any(valid) else None})
    for filename, rows in [('AGREEMENT_BY_QUESTION.csv', agreement_rows), ('PAIRED_CONDITION_DIFFERENCES.csv', contrast_rows),
                           ('AVAILABLE_PAIR_AGREEMENT.csv', available_rows), ('FEATURE_PROFILES.csv', profile_rows),
                           ('PER_ESSAY_SET_OVERLAP.csv', set_rows), ('SET_OVERLAP_SUMMARY.csv', set_summary)]:
        export.csv_file(target / filename, list(rows[0]), rows)
    result = {'status': 'provisional_automated_descriptive_analysis', 'human_validation_completed': False,
              'essays': len(writers), 'models': len(models), 'question_specific_comparisons': len(agreement_rows),
              'bootstrap_repetitions': repetitions, 'bootstrap_seed': 20261111,
              'bootstrap_unit': 'whole essay; shared draws across models, conditions, and questions',
              'interval_type': 'pointwise percentile among defined resamples; not simultaneous intervals',
              'raw_labels_changed': False, 'conflicting_target_triples_excluded': True,
              'residual_questions_reported_separately_by_dimension': True,
              'headline_pooled_kappa_computed': False, 'sensitivity_excludes_first_essay': exclude_essay_1,
              'set_overlap_summary': set_summary}
    b.write(target / 'analysis_summary.json', result)
    narrative(result, summary, target)
    overview.build(target / 'OVERVIEW.html', profile_rows, set_summary, questions, result)
    return {k: v for k, v in result.items() if k != 'set_overlap_summary'}


def narrative(result, coding, target):
    text = ['# Provisional human–AI feedback agreement', '',
            f'{result["essays"]} essays; ten models; rubric-guided and unstructured AI feedback compared with the same human reference. The coder is GPT-6.1 Sol using v2.1. Independent human validation is pending.', '',
            f'The coding run returned {coding["mechanically_valid_binary_decisions"]:,} mechanically valid Yes/No decisions. There are {coding["cross_question_conflicts"]:,} focus/direction conflicts. Raw answers are preserved. Unresolved answers and all three decisions in each conflicting target triple are excluded from derived analyses, never counted as No.', '',
            'Agreement describes expressed feedback content. It does not establish accuracy, feedback quality, learning effects, or that the human reference exhaustively identifies essay problems. The two AI conditions differ in more than rubric access, so their differences cannot be attributed solely to the rubric.', '',
            '## Focus overlap on matched essays', '',
            '| Model | Condition | Usable triplets | Mean Jaccard | Human features covered by AI | AI features covered by human |',
            '|---|---|---:|---:|---:|---:|']
    fmt = lambda x: 'Undefined' if x is None else f'{x:.1%}'
    for r in result['set_overlap_summary']:
        if r['dimension'] == 'F' and r['condition'] != 'R1_minus_C':
            text.append(f'| {r["model_id"]} | {r["condition"]} | {r["complete_triplets"]} | {fmt(r["jaccard_mean"])} | {fmt(r["human_covered_by_ai_mean"])} | {fmt(r["ai_covered_by_human_mean"])} |')
    text += ['', 'Empty feature sets produce undefined coverage denominators, not zero or perfect agreement. Each outcome’s defined essay count and interval are retained in SET_OVERLAP_SUMMARY.csv.', '',
             '## Files and interpretation', '',
             '- AGREEMENT_BY_QUESTION.csv: both-Yes, human-only, AI-only, both-No counts, marginal rates, observed agreement, Cohen’s kappa, and positive/negative agreement. Each feature and F/S/I dimension is separate; residual codes are identified separately.',
             '- PAIRED_CONDITION_DIFFERENCES.csv: R1 minus C on the same usable H/R1/C essay subset for each question and model.',
             '- FEATURE_PROFILES.csv: what each source explicitly addresses, with missingness shown.',
             '- PER_ESSAY_SET_OVERLAP.csv and SET_OVERLAP_SUMMARY.csv: overlap and the two directional coverage measures for focus, strengths, and improvements.',
             '- AVAILABLE_PAIR_AGREEMENT.csv: supplementary available-pair estimates when pairwise and matched-triplet denominators differ.', '',
             f'Intervals use {result["bootstrap_repetitions"]:,} shared bootstrap samples of whole essays (seed 20261111). Undefined sparse-category kappa estimates remain undefined. Intervals are pointwise; no unadjusted significance-test catalogue or pooled headline kappa is produced.', '',
             'The original assigned reading was unavailable to AI. Source-dependent judgments, provider refusals, unresolved coding, feedback length, the first essay’s development role, and the use of Sol as both one feedback generator and the coder limit interpretation. Human calibration and validation, including the independent coding reliability assessment, remain required before publication claims.']
    (target / 'ANALYSIS_SUMMARY.md').write_text('\n'.join(text) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--repetitions', type=int, default=5000)
    parser.add_argument('--exclude-essay-1', action='store_true'); args = parser.parse_args()
    destination = OUT / 'sensitivity_excluding_essay_1' if args.exclude_essay_1 else OUT
    print(json.dumps(analyze(args.repetitions, destination, args.exclude_essay_1), indent=2))
