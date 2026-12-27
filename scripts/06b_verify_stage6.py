"""Independent Decimal check against raw CODiS files and serialized UTC samples."""
import csv
from datetime import date,datetime,timedelta
from decimal import Decimal
from pathlib import Path
from statistics import quantiles
from operator import lt,gt,ge

raw=Path('data/raw/taipei_temperature')
data=Path('data/processed')
t={}
for path in sorted(raw.glob('*.csv')):
    with path.open(encoding='utf-8-sig') as f:
        rows=csv.reader(f)
        i=next(rows).index('最低氣溫(℃)')
        next(rows)
        for row in rows:
            d=date.fromisoformat(path.stem[7:]+'-'+row[0].zfill(2))
            assert d not in t
            t[d]=Decimal(row[i]) if row[i]!='--' else None
assert len(t)==15706
values={'Tmin':[],'D48':[],'R24':[]}
with (data/'taipei_winter_temperature.csv').open() as f:
    rows=csv.DictReader(f)
    for y in range(1979,2021):
        d=date(y,11,1)
        while d<date(y+1,4,1):
            row=next(rows)
            assert row['date']==d.isoformat() and int(row['winter_year'])==y
            for k,v in zip(values,(t[d],t[d-timedelta(days=2)]-t[d],t[d]-t[d-timedelta(days=1)])):
                assert Decimal(row['tmin' if k=='Tmin' else k])==v
                values[k].append(v)
            d+=timedelta(days=1)
    assert next(rows,None) is None
with open('results/cold_surge_thresholds.csv') as f:
    for r in csv.DictReader(f):
        x=values[r['variable']]
        q=quantiles(x,n=100,method='inclusive')[int(r['percentile'][2:])-1]
        cmp={'<':lt,'>':gt,'>=':ge}[r['operator']]
        n=sum(cmp(v,q) for v in x)
        assert q==Decimal(r['threshold_c']) and n==int(r['qualifying_days'])
        print(r['variable'],q,n)
with (data/'taipei_hourly_temperature.csv').open() as a, (data/'taipei_6hourly_temperature.csv').open() as b:
    six=csv.DictReader(b)
    start=datetime.fromisoformat('1979-01-01T01:00:00+08:00')
    count=0
    for i,row in enumerate(csv.DictReader(a)):
        utc=datetime.fromisoformat(row['datetime_utc'])
        assert utc==start+timedelta(hours=i)==datetime.fromisoformat(row['datetime_lst'])
        if utc.hour%6==0:
            assert next(six)==row
            count+=1
    assert i+1==376944 and count==62824 and next(six,None) is None
print('Verified',count,'UTC samples')
