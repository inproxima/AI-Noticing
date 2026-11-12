"""Freeze a balanced reviewer sample and generate blank offline forms; no API calls."""
from pathlib import Path
import json,csv,random,hashlib,shutil,zipfile,collections
ROOT=Path(__file__).resolve().parents[1];A=ROOT.parent
read=lambda p:json.loads(p.read_text())
lines=lambda p:[json.loads(x) for x in p.read_text().splitlines() if x]
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def csvwrite(p,rows):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
inv=lines(A/'source_inventory.jsonl');meta={x['response_id']:x for x in inv};feedback={x['response_id']:x['feedback_text'] for x in lines(A/'blinded_feedback.jsonl')};bank=read(A/'codebook.frozen.json');questions=bank['questions'];qmap={x['question_id']:x for x in questions}
plan=read(ROOT/'facilitator/ORIGINAL_PLAN.json');rng=random.Random(20261111);selected=[meta[x['response_id']] for x in plan['heldout_texts']];used={x['writer_id'] for x in selected};excluded=set(plan['development_essays']);models=sorted({x['model_id'] for x in inv if x['condition']=='R1'})
for c,m,n in [('R1',m,2) for m in models]+[('C',m,2) for m in models]+[('H',None,20)]:
 need=n-sum(x['condition']==c and x['model_id']==m for x in selected)
 pool=sorted([x for x in inv if x['condition']==c and x['model_id']==m and x['writer_id'] not in used|excluded],key=lambda x:x['response_id']);rng.shuffle(pool)
 for x in pool[:need]:selected.append(x);used.add(x['writer_id'])
assert len(selected)==len(used)==60 and not used&excluded
rng.shuffle(selected);cal=[meta[rid] for rid in plan['calibration_texts']]
queue=list(csv.DictReader((A/'reports/REVIEW_QUEUE.csv').open()));flags=read(A/'reports/CONSISTENCY_FLAGS.json');unresolved=[x for x in queue if not x['answer']];assert len(queue)==704 and len(flags)==187 and len(unresolved)==143
adids=sorted({x['response_id'] for x in queue});rng.shuffle(adids)
mapping=[]
for phase,prefix,records in [('calibration','K',cal),('validation','V',selected),('resolution','D',[meta[rid] for rid in adids])]:
 for i,x in enumerate(records,1):mapping.append({'phase':phase,'packet_id':f'{prefix}{i:03d}',**{k:x[k] for k in ['response_id','writer_id','condition','model_id','text_sha256']}})
csvwrite(ROOT/'facilitator/ID_KEY.csv',mapping);lookup={(x['phase'],x['response_id']):x['packet_id'] for x in mapping}
raw=list(csv.DictReader((A/'reports/CODES_AND_EVIDENCE.csv').open()))
csvwrite(ROOT/'facilitator/VALIDATION_AI_LABELS.csv',[{'packet_id':lookup['validation',x['response_id']],**x} for x in raw if ('validation',x['response_id']) in lookup])
csvwrite(ROOT/'facilitator/UNRESOLVED_143.csv',[{'packet_id':lookup['resolution',x['response_id']],**x} for x in unresolved])
csvwrite(ROOT/'facilitator/CONFLICTS_187.csv',[{'packet_id':lookup['resolution',x['response_id']],**x} for x in flags])
csvwrite(ROOT/'facilitator/RESOLUTION_QUEUE_704.csv',[{'packet_id':lookup['resolution',x['response_id']],**x} for x in queue])
csvwrite(ROOT/'facilitator/ADJUDICATION_LOG.csv',[{'packet_id':lookup['resolution',x['response_id']],'response_id':x['response_id'],'question_id':x['question_id'],'original_status':x['status'],'original_answer':x['answer'],'original_review_flags':x['review_flags'],'reviewer_1_answer':'','reviewer_2_answer':'','final_status':'','final_answer':'','excerpt_1':'','excerpt_2':'','excerpt_3':'','rationale':'','adjudicator':'','date':'','rule_version':bank['version'],'rule_change_required':''} for x in queue])
# Blank row fields identical across forms and CSVs. No AI answers or source identities.
def worksheet(phase,reviewer):
 rows=[]
 for x in [m for m in mapping if m['phase']==phase]:
  qs=questions if phase!='resolution' else [q for q in questions if any(r['response_id']==x['response_id'] and r['question_id']==q['question_id'] for r in queue)]
  for q in qs:
   rows.append({'reviewer_id':reviewer,'phase':phase,'packet_id':x['packet_id'],'question_id':q['question_id'],'target':q['label'],'dimension':q['dimension'],'feedback_text':feedback[x['response_id']],'question':q['question'],'target_yes_rule':q.get('target_yes_rule',q['yes_rule']),'target_no_rule':q.get('target_no_rule',q['no_rule']),'yes_rule':q['yes_rule'],'no_rule':q['no_rule'],'status':'','answer':'','excerpt_1':'','excerpt_2':'','excerpt_3':'','note':''})
 return rows
for reviewer in ['Reviewer_1','Reviewer_2']:
 for phase in ['calibration','validation','resolution']:
  d=ROOT/(reviewer if phase!='resolution' else 'Resolution_'+reviewer);d.mkdir(exist_ok=True)
  rows=worksheet(phase,reviewer);csvwrite(d/(phase+'.csv'),rows)
  data={'reviewer':reviewer,'phase':phase,'version':'human-validation-v1','rows':rows}
  template=(ROOT/'code/form_template.html').read_text();(d/(phase+'.html')).write_text(template.replace('@@DATA@@',json.dumps(data,ensure_ascii=False).replace('<','\\u003c')))
  for src in ['CODEBOOK.md','SYSTEM_PROMPT.txt']:shutil.copyfile(A/src,d/src)
  shutil.copyfile(ROOT/'REVIEWER_INSTRUCTIONS.md',d/'READ_ME_FIRST.md')
manifest={'version':'human-validation-v1','local_date':'2026-11-11','status':'prepared_no_human_answers_collected','seed':20261111,'calibration_texts':4,'validation_texts':60,'validation_essays':60,'validation_by_source':dict(collections.Counter(x['condition'] for x in selected)),'ai_texts_per_model_per_condition':2,'validation_questions_per_reviewer':3420,'calibration_questions_per_reviewer':228,'resolution_questions_per_reviewer':704,'resolution_feedback_texts':231,'unresolved_cells':143,'conflicting_triples':187,'source_balanced_not_population_proportional':True,'all_prior_16_heldout_texts_retained':True,'development_essays_excluded':sorted(excluded),'selection_uses_ai_codes':False,'limitations':'Initial validation panel, not guaranteed precision for rare questions or per-model reliability; report source strata separately. Earlier heldout selection retained; expanded selection sampled without replacement by metadata, one feedback per essay. Calibration is excluded from heldout estimates.','amendment':'Expands original four calibration + sixteen heldout plan; former 20-text planning cap superseded for this prepared package. No reviewer labels collected and no paid calls made.'}
write(ROOT/'SAMPLE_MANIFEST.json',manifest)
print(json.dumps(manifest,indent=2))
