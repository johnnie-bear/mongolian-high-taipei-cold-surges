"""Method A. Compute differences on calendar days in integer tenths of a degree."""
import csv
from datetime import date,timedelta
from decimal import Decimal
from pathlib import Path
import numpy as np

DATA = Path('data/processed')
RESULT = Path('results')


def tenths(x):
    if x=='NaN':
        return None
    exact = Decimal(x)*10
    assert exact == int(exact)
    return int(exact)


def delta(a,b):
    return None if a is None or b is None else a-b


def write(name,fields,rows):
    with (RESULT/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(fields.split())
        w.writerows(rows)


def main():
    with (DATA/'taipei_daily_tmin.csv').open() as f:
        rows=list(csv.DictReader(f))
    t={date.fromisoformat(r['date']):tenths(r['tmin']) for r in rows}
    assert len(t)==len(rows)==15706
    pairs={d:(delta(t.get(d-timedelta(days=2)),v),delta(v,t.get(d-timedelta(days=1))))
           for d,v in t.items()}
    series={'Tmin':[],'D48':[],'R24':[]}
    winters=set()
    with (DATA/'taipei_winter_temperature.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])+['D48','R24'])
        w.writeheader()
        for r in rows:
            d=date.fromisoformat(r['date'])
            include=date(1979,11,1)<=d<=date(2021,3,31) and d.month in (11,12,1,2,3)
            assert include==(r['is_reference_period']=='True')
            if not include:
                continue
            winters.add(int(r['winter_year']))
            a,b=pairs[d]
            assert None not in (t[d],a,b)
            w.writerow(dict(r,D48=a/10,R24=b/10))
            for name,value in zip(series,(t[d],a,b)):
                series[name].append(value)
    assert winters==set(range(1979,2021)) and len(series['Tmin'])==6353
    stats,limits,comparison=[],[],[]
    # Published reference values only, Lu and Lee (2009), Table 2.
    paper={'Tmin':10.4,'D48':3.7,'R24':2.3}
    for name,values in series.items():
        x=np.array(values,dtype=int)
        y=x/10
        q=dict(zip((10,20,50,90),np.percentile(x,[10,20,50,90],method='linear')))
        stats.append([name,len(x),0,y.mean(),np.median(y),y.std(ddof=1),y.var(ddof=1),
                      y.min(),y.max(),*(v/10 for v in q.values()),sum(x<0),sum(x==0),sum(x>0)])
        for p,op,fun in ([(10,'<',np.less),(20,'>',np.greater)] if name=='Tmin'
                         else [(90,'>=',np.greater_equal)]):
            value=q[p]/10
            n=int(fun(x,q[p]).sum())
            limits.append([name,f'PR{p}',value,op,len(x),0,n,n/len(x),int((x==q[p]).sum())])
            if p!=20:
                comparison.append([name,f'PR{p}','1951-2007',56,paper[name],'1979-2021',len(winters),
                                   value,round(value-paper[name],10)])
    write('temperature_descriptive_statistics','variable n excluded mean median sample_sd sample_variance min max PR10 PR20 PR50 PR90 negative zero positive',stats)
    write('cold_surge_thresholds','variable percentile threshold_c operator n excluded qualifying_days proportion ties',limits)
    write('lu_lee_threshold_comparison','variable percentile original_period original_winters original_c study_period study_winters study_c difference_c',comparison)
    print(len(winters),limits)


if __name__=='__main__':
    main()
