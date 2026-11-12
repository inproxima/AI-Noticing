from pathlib import Path
import json,csv,re,hashlib,collections,subprocess,shutil,tempfile,zipfile
R=Path(__file__).resolve().parents[1];A=R.parent
read=lambda p:json.loads(p.read_text())
rows=lambda p:list(csv.DictReader(p.open()))
lines=lambda p:[json.loads(s) for s in p.read_text().splitlines() if s]
key=rows(R/'facilitator/ID_KEY.csv');bykey={(x['phase'],x['packet_id']):x for x in key};q={x['question_id']:x for x in read(A/'codebook.frozen.json')['questions']};texts={x['response_id']:x['feedback_text'] for x in lines(A/'blinded_feedback.jsonl')}
val=[x for x in key if x['phase']=='validation'];assert len(val)==len({x['writer_id'] for x in val})==60
assert collections.Counter(x['condition'] for x in val)=={'H':20,'R1':20,'C':20}
assert set(collections.Counter((x['condition'],x['model_id']) for x in val if x['condition']!='H').values())=={2}
plan=read(R/'facilitator/ORIGINAL_PLAN.json');assert not {x['writer_id'] for x in val}&set(plan['development_essays']);assert {x['response_id'] for x in plan['heldout_texts']}<={x['response_id'] for x in val}
queue=rows(A/'reports/REVIEW_QUEUE.csv');expected={(x['response_id'],x['question_id']) for x in queue};assert len(expected)==704
assert len(rows(R/'facilitator/UNRESOLVED_143.csv'))==143
assert len(rows(R/'facilitator/CONFLICTS_187.csv'))==187
assert len(rows(R/'facilitator/ADJUDICATION_LOG.csv'))==704
syntax=0;blanks=['status','answer','excerpt_1','excerpt_2','excerpt_3','note'];sets={}
for reviewer in ['Reviewer_1','Reviewer_2']:
 for phase,n in [('calibration',228),('validation',3420),('resolution',704)]:
  d=R/(reviewer if phase!='resolution' else 'Resolution_'+reviewer);rs=rows(d/(phase+'.csv'));assert len(rs)==n
  assert all(not r[k] for r in rs for k in blanks)
  assert all(r['reviewer_id']==reviewer and r['phase']==phase for r in rs)
  assert not {'response_id','writer_id','model_id','condition','raw_answer','ai_answer'}&set(rs[0])
  seen=set()
  for r in rs:
   rid=bykey[phase,r['packet_id']]['response_id'];pair=(rid,r['question_id']);assert pair not in seen;seen.add(pair)
   assert r['feedback_text']==texts[rid]
   for field in ['question','yes_rule','no_rule']:assert r[field]==q[r['question_id']][field]
   assert r['target_yes_rule']==q[r['question_id']].get('target_yes_rule',q[r['question_id']]['yes_rule'])
  if phase=='resolution':assert seen==expected
  if (phase,'Reviewer_1') in sets:assert seen==sets[phase,'Reviewer_1']
  sets[phase,reviewer]=seen
  html=(d/(phase+'.html')).read_text();payload=json.loads(re.search(r'<script id="packet" type="application/json">(.*?)</script>',html,re.S).group(1));assert payload['rows']==rs
  scripts=re.findall(r'<script>(.*?)</script>',html,re.S);assert len(scripts)==1
  assert not re.search(r'\b(fetch|XMLHttpRequest|WebSocket|sendBeacon)\b',scripts[0])
  with tempfile.TemporaryDirectory() as temp:
   f=Path(temp)/'form.js';f.write_text(scripts[0]);subprocess.run(['node','--check',str(f)],check=True,capture_output=True);syntax+=1
# Zip only reviewer-safe folders; coordinator files never distributed.
for name in ['Reviewer_1','Reviewer_2','Resolution_Reviewer_1','Resolution_Reviewer_2']:
 with zipfile.ZipFile(R/(name+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted((R/name).iterdir()):z.write(f,f.name)
 with zipfile.ZipFile(R/(name+'.zip')) as z:assert all('/' not in n for n in z.namelist())
subprocess.run(['node',str(R/'code/test_forms.js')],check=True)
result={'form_functional_checks_passed':True,'status':'ready_to_share_with_sample_size_and_blinding_caveats','human_labels_collected':False,'validation_texts':60,'calibration_texts':4,'validation_cells_per_reviewer':3420,'resolution_cells_per_reviewer':704,'source_balanced':True,'development_essays_excluded':True,'prior_16_heldout_retained':True,'identical_case_sets_for_reviewers':True,'all_answer_fields_blank':True,'full_feedback_matches_frozen_sources':True,'exact_question_rules_preserved':True,'source_metadata_and_ai_labels_absent_from_reviewer_rows':True,'all_704_flagged_cells_in_resolution_forms':True,'javascript_syntax_checks':syntax,'reviewer_archives_exclude_coordinator_files':True,'independent_human_validation_completed':False,'caveat':'Initial balanced panel; rare categories and individual-model precision not established. Feedback wording may reveal source cues. Form logic separately checked with a mock DOM; no claim of visual browser validation.'}
(R/'PACKET_VALIDATION.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
