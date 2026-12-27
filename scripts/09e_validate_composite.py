"""Independent checks against calendar windows, timestamp lookup and explicit winter draws."""
from collections import Counter,defaultdict
from datetime import datetime,timedelta,date
from importlib import import_module
from itertools import combinations
import statistics
import numpy as np

b=import_module('09b_temperature_composite')
a=b.a
P,R,H=a.P,a.R,a.H


def verify_climate():
    # Reconstruct local days from the original CODiS day and hour labels.
    obs={}
    by_day=defaultdict(list)
    for r in a.read(P/'taipei_hourly_temperature.csv'):
        d=datetime.fromisoformat(r['original_date'])+int(r['original_hour'])*H
        if d.month in [11,12,1,2,3] and date(1979,11,1)<=d.date()<=date(2021,3,31):
            obs[d]=float(r['temperature'])
            if d.hour==0:
                by_day[d.month,d.day].append(d)
    assert len(obs)==6353*24
    normals={}
    for r in a.read(P/'taipei_temperature_climatology.csv'):
        m,d,h=[int(r[k]) for k in ('month','day','local_hour')]
        centers=by_day[m,d]
        assert len(centers)==(11 if (m,d)==(2,29) else 42)
        for w in (15,31):
            pool=[obs.get(t+i*24*H+h*H) for t in centers for i in range(-(w//2),w//2+1)]
            valid=[v for v in pool if v is not None]
            assert len(valid)==int(r[f'n_{w}'])
            mean=sum(valid)/len(valid)
            assert abs(mean-float(r[f'climatology_{w}']))<1e-10
            normals[m,d,h,w]=mean
    assert len(normals)==152*24*2
    return obs,normals


def verify_times(obs,normals):
    peak={r['event_id']:datetime.fromisoformat(r['day0_utc']) for r in a.read(P/'mongolian_high_events.csv')}
    stamps=defaultdict(set)
    periods=defaultdict(set)
    leaps=0
    for r in a.read(P/'high_relative_temperature_anomaly.csv'):
        k=r['high_id']
        u=datetime.fromisoformat(r['datetime_utc'])
        d=datetime.fromisoformat(r['datetime_taipei'])
        assert u==peak[k]+int(r['relative_hour'])*H and u.astimezone(a.LST).isoformat()==r['datetime_taipei']
        assert d.hour in (2,8,14,20) and d.hour==int(r['local_hour'])
        assert sum(int(r[key]) for key in ['before_track_start','after_track_end','within_actual_track'])==1
        stamps[k].add(u)
        periods[u].add(k)
        leaps+=int((d.month,d.day)==(2,29))
        t=d.replace(tzinfo=None)
        def anomaly(dt,w=15):
            return obs[dt]-normals[dt.month,dt.day,dt.hour,w]
        assert obs[t]==float(r['temperature'])
        assert abs(obs[t]-float(r['climatology'])-float(r['temperature_anomaly']))<1e-10
        for key,val in [('temperature_anomaly',anomaly(t)),('anomaly_31',anomaly(t,31)),
                        ('delta_t24',obs[t]-obs[t-24*H]),('delta_t24_anomaly',anomaly(t)-anomaly(t-24*H))]:
            assert abs(float(r[key])-val)<1e-10
    assert all(stamps[k]=={u+i*H for i in range(-168,169,6)} for k,u in peak.items())
    assert leaps and sum(peak[k].date()!=peak[k].astimezone(a.LST).date() for k in peak)==55
    pairs=[]
    for i,j in combinations(sorted(stamps,key=peak.get),2):
        s=stamps[i]&stamps[j]
        if s:
            pairs.append(dict(high_1=i,high_2=j,shared_points=len(s),first_utc=min(s).isoformat(),last_utc=max(s).isoformat()))
    a.save(R/'stage9_overlap_pairs.csv',pairs)
    counts=Counter(map(len,periods.values()))
    a.save(R/'stage9_overlap_counts.csv',[dict(multiplicity=k,unique_times=v,rows=k*v) for k,v in sorted(counts.items())])
    print('Overlap',len(periods),counts,'pairs',len(pairs),'highs',len(set.union(*(s for s in periods.values() if len(s)>1))),
          'leap rows',leaps,'cross-year highs',sum(min(s).year!=max(s).year for s in stamps.values()))
    assert sum(k*v for k,v in counts.items())==15333


def verify_estimates():
    meta,X=b.matrix()
    assert len(set(r['high_id'] for r in meta))==269
    assert sum(r['is_djf_onset']=='True' for r in a.read(P/'cold_surges_modified_rule_b.csv'))==179
    assert b.background.sum()==8 and b.windows['focus'].sum()==29
    assert X['within_actual_track'].sum()==4540
    tags=np.array([r['track_type'] for r in meta])
    match=np.array([int(r['cold_surge_occurred']) for r in meta])
    years=np.array([int(r['winter_year']) for r in meta])
    assert [(sum((tags==k)&(match==1)),sum((tags==k)&(match==0))) for k in a.TYPES]==[(48,67),(10,17),(36,47),(17,27)]
    assert [sum(r['track_type']=='Southward' and r['onset_group']==g for r in meta) for g in a.TIMING]==[23,25,67]
    # Independent R stats::qt(.975, df) reference values, in ascending df.
    for df,q in zip([9,16,22,24,26,35,43,46,47,66,82,114,268],
                    [2.262157162798205,2.119905299221254,2.073873067904026,2.063898561628025,
                     2.055529438642873,2.030107928250342,2.016692199227824,2.012895598919429,
                     2.011740513729765,1.996564418952312,1.989318557136572,1.980992297975857,1.968855173380238]):
        assert abs(b.boot.critical(df)-q)<1e-10
    for key,name in zip(b.keys,['temperature','anomaly','temperature_change','anomaly_change']):
        rows=list(a.read(R/('stage9_'+name+'_composite.csv')))
        assert len(rows)==285
        for j in range(57):
            y=X[key][:,j]
            assert abs(statistics.variance(y)-float(rows[j]['variance']))<1e-10
            assert abs(sum(float(r['mean'])*int(r['n_valid']) for r in rows[j+57::57])/269-y.mean())<1e-10
    # Sample all 42 winters directly and concatenate case indices, without the weight matrix.
    draws=np.random.default_rng(42).choice(np.arange(1979,2021),size=(10000,42))
    blocks={y:np.flatnonzero(years==y) for y in set(years)}
    for k in ['All']+a.TYPES:
        vals=[]
        for draw in draws:
            ids=np.concatenate([blocks[y] for y in draw])
            if k!='All':
                ids=ids[tags[ids]==k]
            vals.append(X['temperature_anomaly'][ids,28].mean())
        r=next(r for r in a.read(R/'stage9_anomaly_composite.csv') if r['track_type']==k and r['relative_hour']=='0')
        assert np.allclose(np.percentile(vals,[2.5,97.5]),[float(r['bootstrap_ci_'+s]) for s in ['lower','upper']],atol=1e-10,rtol=0)
    assert all(int(r['bootstrap_valid'])==10000 for r in a.read(R/'stage9_confidence_interval_comparison.csv'))
    print('All checks passed')


if __name__=='__main__':
    verify_times(*verify_climate())
    verify_estimates()
