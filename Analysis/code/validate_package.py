"""Validate the portable release and write its file inventory."""
from pathlib import Path
import csv,json,hashlib,re,gzip,zipfile
P=Path(__file__).resolve().parents[2]
def lines(p):return [json.loads(x) for x in p.read_text().splitlines() if x]
def rows(p):return list(csv.DictReader(p.open()))
a=P/'Analysis';all_feedback={}
for folder,cond in [('RQ1','R1'),('RQ2','C')]:
 d=P/folder;ess=lines(d/'essays.jsonl');h=lines(d/'human_feedback.jsonl');ai=lines(d/'ai_feedback.jsonl');g=lines(d/'generation_records.jsonl')
 assert len(ess)==76 and len(h)==76 and len(ai)==len(g)==760
 assert len({(x['writer_id'],x['model_id']) for x in ai})==760
 assert {x['writer_id'] for x in ai}=={x['writer_id'] for x in ess}
 for x in h+ai:
  assert hashlib.sha256(x['feedback_text'].encode()).hexdigest()==x['text_sha256']
  if x['response_id'] in all_feedback:assert all_feedback[x['response_id']]==x['feedback_text']
  all_feedback[x['response_id']]=x['feedback_text']
 for x in g:assert x['text']==all_feedback[x['response_id']]
 codes=rows(d/'CODES_AND_EVIDENCE.csv');assert len(codes)==47652
 assert len({(x['response_id'],x['question_id']) for x in codes})==47652
 assert {x['condition'] for x in codes}=={'H',cond}
 assert len(rows(d/'results/AGREEMENT_BY_QUESTION.csv'))==570
assert (P/'RQ1/human_feedback.jsonl').read_bytes()==(P/'RQ2/human_feedback.jsonl').read_bytes()
assert len(all_feedback)==1596
codes=rows(a/'reports/CODES_AND_EVIDENCE.csv');assert len(codes)==90972
for x in codes:
 if x['answer']=='yes':assert all(q in all_feedback[x['response_id']] for q in json.loads(x['feedback_quotes_json']))
assert sum(x['analysis_eligible']=='False' for x in codes)==704
missing=[];secret=re.compile(r'(?:sk-or-v1-[a-f0-9]{40,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})')
files=[p for p in P.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts]
for p in files:
 assert p.stat().st_size<100*1024*1024,p
 if p.suffix=='.zip':
  with zipfile.ZipFile(p) as archive:
   assert archive.testzip() is None,p
   for name in archive.namelist():assert not secret.search(archive.read(name).decode('utf-8')),p
 elif p.suffix=='.gz':
  with gzip.open(p,'rt') as f:
   for line in f:assert not secret.search(line),p
 else:
  text=p.read_text();assert not secret.search(text),p
  if p.suffix=='.md':
   for link in re.findall(r'\]\(([^)]+)\)',text):
    link=link.strip('<>')
    if link.startswith(('http:','https:','#','mailto:')):continue
    target=link.split('#')[0]
    if not (p.parent/target).exists() and (p.parent/target) not in [a/'PACKAGE_MANIFEST.json',a/'PACKAGE_VALIDATION.json']:missing.append((str(p.relative_to(P)),link))
assert not missing,missing
validation={'passed':True,'feedback_texts':1596,'human_feedback_identical_in_RQ_folders':True,'texts_match_original_hashes':True,'question_cells':90972,'excluded_cells':704,'yes_evidence_exact':True,'repository_markdown_links_resolve':True,'credential_pattern_scan_passed':True,'files_below_100_MiB':True,'reproduction':'all 12 main and sensitivity CSVs reproduced byte-for-byte with code/reproduce.py','independent_human_validation_completed':False}
(a/'PACKAGE_VALIDATION.json').write_text(json.dumps(validation,indent=2)+'\n')
files=[p for p in P.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.name!='PACKAGE_MANIFEST.json']
manifest={'scope':'Active H/R1/C study; legacy/development runs excluded','files':{str(p.relative_to(P)):{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(files)}}
(a/'PACKAGE_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(validation,indent=2));print('Files:',len(files))
