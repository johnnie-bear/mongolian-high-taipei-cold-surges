"""Verify archived research artifacts without a browser or additional packages."""
from pathlib import Path
import csv, gzip, hashlib, os, re, zipfile
from collections import Counter
os.chdir(Path(__file__).resolve().parent)
if not __debug__: raise RuntimeError("Assertions must be enabled.")
def check(p):
    lines=p.read_text().splitlines()
    for line in lines:
        h,name=line.split(maxsplit=1)
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h,name
    print(p,len(lines))
for p in sorted(Path('results').glob('stage*_sha256.txt')):check(p)
check(Path('SHA256SUMS'))
def read(name):
    with open(name+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def data(name):return read('data/processed/'+name)
high=data('mongolian_high_events')
assert Counter(r['track_type'] for r in high)==dict(Southward=115,Eastward=27,Stationary=83,Omission=44)
assert sum(r['is_djf_onset']=='True' and 1979<=int(r['onset_date'][:4])<=2021 and '1979-12-01'<=r['onset_date']<='2021-02-28' for r in data('cold_surges_modified_rule_b'))==179
a=data('annual_winter_statistics')
assert len(a)==42 and sum(int(r['n_independent_cold_surges']) for r in a)==179
z=data('high_event_occurrence')
assert len(z)==269 and sum(int(r['cooling_occurred_raw']) for r in z)==200 and sum(int(r['cold_surge_occurred']) for r in z)==111
assert len(data('high_cold_surge_pairs'))==122
with gzip.open('data/processed/taipei_hourly_temperature.csv.gz','rt') as f:
    assert sum(1 for _ in f)==376945
ix=read('supplement/Figure_Index')
assert len(ix)==60
for r in ix:
    for item in [r['Image'],*r['Source CSV'].split('; ')]:assert Path(item).is_file(),item
for folder in ['docs','data','results','supplement','.']:
    for p in Path(folder).glob('*.md'):
        for dest in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if not dest.startswith(('https:','http:','#')):
                assert (p.parent/dest.split('#')[0]).exists(),(p,dest)
with zipfile.ZipFile('supplement/Supplementary_Material.docx') as doc:
    assert not doc.testzip()
    assert len([n for n in doc.namelist() if n.startswith('word/media/')])==60
print('Snapshot, study counts, image index and Markdown links verified.')

