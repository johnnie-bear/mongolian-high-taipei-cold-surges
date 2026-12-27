from pathlib import Path
from datetime import datetime,timedelta,timezone
import csv
from collections import Counter
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--raw',type=Path)
base=Path(__file__).resolve().parents[1]
root=parser.parse_args().raw or base/'data/raw/mongolian_high'
names={'1':'Eastward','2':'Southward','4':'Stationary','6':'Omission'}
out=[]
ls=(root/'case_over_zero2.txt').read_text().strip().splitlines()
assert len(ls)==43
for year,line in enumerate(ls[:-1],1979):
 y,n,*ts=map(int,line.split())
 assert y==year and n==len(ts) and ts==sorted(set(ts))
 for i,k in enumerate(ts,1):
  assert 245<=k<=604
  period='1979' if y<2002 else '2002'
  f=root/period/f'{y}-{i}.txt'
  lines=f.read_text().splitlines()
  rows=[s.split() for s in lines[3:] if s.strip()]
  row,=[r for r in rows if r[3]=='00/00Z']
  wind=row[4]
  assert {r[4] for r in rows}=={wind}
  d=datetime(y,12,1,tzinfo=timezone.utc)+timedelta(hours=6*(k-245))
  t=d.astimezone(timezone(timedelta(hours=8)))
  out.append([f.stem,y,i,k,d.isoformat(),t.isoformat(),str(t.date()),wind,names[wind],float(row[1]),float(row[2]),str(f.relative_to(root)),lines[0].strip(),lines[0].split(':')[-1].strip()==f'{y}-{k}'])
for period in ['1979','2002']:
 files=next((root/period).glob('*openfile.txt')).read_text().split()
 exp=[Path(r[11]).name for r in out if r[11].startswith(period)]
 assert files==exp
 assert Counter(r[7] for r in out if r[11].startswith(period))==dict(zip('1246',[18,48,60,23] if period=='1979' else [9,67,23,21]))
 print(period,len(files),files==exp,Counter(r[8] for r in out if r[11].startswith(period)))
assert len(out)==int(ls[-1])==269
print('header mismatch',sum(not r[-1] for r in out),'date shifted',sum(r[4][:10]!=r[6] for r in out))
dest=base/'data/processed/mongolian_high_events.csv'
dest.parent.mkdir(parents=True,exist_ok=True)
import io
buf=io.StringIO()
with buf as f:
 w=csv.writer(f)
 w.writerow('event_id winter_year case_number day0_index day0_utc day0_taipei date_taipei wind track_type day0_lat day0_lon source_file original_header header_matches_index'.split())
 w.writerows(out)
 content=f.getvalue().encode()
if dest.exists() and dest.read_bytes()!=content:
 raise SystemExit("Existing CSV differs. Review before replacing.")
if not dest.exists(): dest.write_bytes(content)
print(dest)
