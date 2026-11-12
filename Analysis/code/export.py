"""Portable offline I/O adapter; no API transport or credentials."""
import csv,json,types
from pathlib import Path
import measurement
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'reports'
def read(p):return json.loads(Path(p).read_text())
def write(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def lines(p):return [json.loads(x) for x in Path(p).read_text().splitlines() if x]
def csv_file(p,fields,rows):
 with Path(p).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
b=types.SimpleNamespace(read=read,write=write)
run=types.SimpleNamespace(b=b,lines=lines,measurement=measurement)
