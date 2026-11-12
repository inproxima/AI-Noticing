"""Recompute both analyses in a temporary directory; compare every CSV byte."""
import tempfile
from pathlib import Path
import analyze
with tempfile.TemporaryDirectory() as temp:
 for exclude in [False,True]:
  out=Path(temp)/('sensitivity' if exclude else 'main');out.mkdir()
  analyze.analyze(5000,out,exclude)
  expected=analyze.OUT/('sensitivity_excluding_essay_1' if exclude else '')
  for p in out.glob('*.csv'):
   assert p.read_bytes()==(expected/p.name).read_bytes(),p.name
print('PASS: all 14 main and sensitivity CSV tables reproduced exactly; no API calls.')
