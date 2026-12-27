"""Independent raw-source, formula and resampling checks."""
from importlib import import_module
from datetime import datetime,timedelta
from collections import Counter,defaultdict
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import csv,sys,statistics
import numpy as np
from scipy import stats
m=import_module('10_cooling_metrics')


@lru_cache(None)
def report(filename):
    with (Path('data/raw/taipei_temperature/hourly')/filename).open(encoding='utf-8-sig') as f:
        return {int(r['日/時']):r for r in csv.DictReader(f) if r['日/時'].isdigit()}


def observations():
    match={r['high_id']:r for r in m.read(m.P/'high_cold_surge_matching.csv')}
    rows=list(m.read(m.path))
    assert len(rows)==len(set(r['high_id'] for r in rows))==269
    assert Counter(r['track_type'] for r in rows)==dict(zip(m.types,[115,27,83,44]))
    source=defaultdict(dict)
    used=defaultdict(list)
    for p in m.read(m.P/'high_relative_temperature_anomaly.csv'):
        k=p['high_id']
        h=int(p['relative_hour'])
        d=datetime.fromisoformat(match[k]['day0_utc']).astimezone(m.a.LST)+timedelta(hours=h)
        assert d.isoformat()==p['datetime_taipei'] and d.hour in [2,8,14,20]
        name=f"{p['station_id']}-{d:%Y-%m}-AirTemperature-hour.csv"
        assert name==p['source_file'] and h not in source[k]
        v=float(report(name)[d.day][str(d.hour)])
        assert v==float(p['temperature'])
        source[k][h]=[v,v-float(p['climatology']),v-float(p['climatology_31'])]
        if -120<=h< -72 or 0<=h<48:
            used[d].append(k)
    assert len(used)>0 and sum(map(len,used.values()))==4304
    pairs=Counter(p for v in used.values() for p in combinations(sorted(v),2))
    m.save(m.output('method_a_overlap'),[dict(high_1=i,high_2=j,shared_observations=n) for (i,j),n in sorted(pairs.items())])
    print('A overlap:',len(used),Counter(map(len,used.values())),len(set(k for v in used.values() if len(v)>1 for k in v)),
          len(set(p for v in used.values() for p in combinations(sorted(v),2))))
    for r in rows:
        k=r['high_id']
        assert all(match[k][j]==r[j] for j in ['cold_surge_occurred','matched_cold_surge_count','track_type','winter_year'])
        assert r['background_valid_n']==r['postpeak_valid_n']=='8' and r['quality_flag']=='ok'
        assert sorted(source[k])==list(range(-168,169,6))
        t=np.array([source[k][h] for h in sorted(source[k])])
        assert t.shape==(57,3)
        d=t[8:16].mean(0)-t[28:36].mean(0)
        assert abs(d[2]-float(r['D_A_anomaly_31']))<1e-10
        for j,key in enumerate(['raw','anomaly']):
            assert np.allclose([float(r[q+key]) for q in ('D_A_','D_B_','D_C_','alternative_')],
                [d[j],t[8:16,j].mean()-t[20:49,j].min(),t[26,j]-t[30,j],t[16:24,j].mean()-t[28:36,j].mean()],atol=1e-10,rtol=0)
            assert int(r['cooling_occurred_'+key])==(round(d[j],10)>0)
        for j in [1,2,3,5]:
            assert int(r[f'cooling_ge_{j}'])==(round(d[0],10)>=j)
    assert sum(int(r['cold_surge_occurred']) for r in rows)==111
    assert sum(r['is_djf_onset']=='True' for r in m.read(m.P/'cold_surges_modified_rule_b.csv'))==179
    print('Verified original observations:',sum(map(len,source.values())))


def table(name):
    return list(m.read(m.output(name)))


def closed_bonferroni(rows,field):
    # Closed testing by enumeration, independent of the Holm sort-and-step algorithm.
    for i,r in enumerate(rows):
        expected=max(len(s)*min(float(rows[j]['p_raw']) for j in s)
                     for k in range(1,len(rows)+1) for s in combinations(range(len(rows)),k) if i in s)
        np.testing.assert_allclose(float(r[field]),min(1,expected),rtol=1e-12,atol=0)


def checks():
    rows=list(m.read(m.path))
    for g in m.groups:
        sub=m.subset(rows,g)
        cross=next(r for r in table('cooling_cold_surge_table') if r['track_type']==g)
        occ=next(r for r in table('cooling_occurrence') if r['track_type']==g)
        assert int(cross['valid'])==len(sub)==int(occ['total'])
        assert int(cross['cooling_onset'])+int(cross['no_cooling_onset'])==int(occ['cold_surge_occurred'])
        assert int(cross['cooling_onset'])+int(cross['cooling_no_onset'])==int(occ['raw_cooling'])
        for key,name in [('raw','temperature'),('anomaly','anomaly')]:
            assert sum(int(occ[key+'_'+k]) for k in ['cooling','warming','no_change'])==len(sub)
            curve={int(r['relative_hour']):float(r['mean']) for r in m.read(m.R/f'stage9_{name}_composite.csv') if r['track_type']==g}
            assert len(curve)==57
            expected=statistics.mean(curve[i] for i in m.bg)-statistics.mean(curve[i] for i in m.post)
            assert abs(expected-m.values(sub,'D_A_'+key).mean())<1e-10
            assert abs(curve[-12]-curve[12]-m.values(sub,'D_C_'+key).mean())<1e-10
    assert round(m.values(m.subset(rows,'Southward'),'D_C_raw').mean(),2)==3.36
    for r in table('cooling_summary'):
        x=m.values(m.subset(rows,r['track_type']),r['metric'])
        assert abs(statistics.stdev(x)-float(r['sd']))<1e-10
        np.testing.assert_allclose(stats.t.interval(.95,len(x)-1,loc=x.mean(),scale=stats.sem(x)),
                                   [float(r['ci_lower']),float(r['ci_upper'])],atol=1e-9)
    one,pair=table('one_sample_ttest'),table('welch_ttest')
    for family in [one,pair[:3],pair[3:]]:
        closed_bonferroni(family,'p_holm')
    closed_bonferroni(pair,'p_holm_six')
    for r in pair:
        x,y=[m.values(m.subset(rows,r[g]),m.primary) for g in ['group1','group2']]
        expected=stats.ttest_ind_from_stats(x.mean(),statistics.stdev(x),len(x),y.mean(),statistics.stdev(y),len(y),equal_var=False)
        np.testing.assert_allclose(expected,[float(r['t']),float(r['p_raw'])],rtol=1e-10,atol=0)
    assert m.classify(np.nan)==(None,None) and m.classify(0.)==(0,'No change')
    assert m.classify(-1.)==(0,'Warming') and m.classify(1.)==(1,'Cooling')
    print('Counts, Stage 9 means, sample SDs, intervals and Holm families passed')


def verify_bootstrap():
    rows=list(m.read(m.path))
    years=m.values(rows,'winter_year')
    blocks={y:np.flatnonzero(years==y) for y in range(1979,2021)}
    draws=np.random.default_rng(42).choice(list(blocks),size=(10000,42))
    fields=m.metrics+['cooling_occurred_raw','cooling_occurred_anomaly']
    data=np.column_stack([m.values(rows,k) for k in fields])
    tags=np.array([r['track_type'] for r in rows])
    sim=np.full((10000,5,len(fields)),np.nan)
    for i,draw in enumerate(draws):
        ids=np.concatenate([blocks[y] for y in draw])
        for j,g in enumerate(m.groups):
            pool=ids if j==0 else ids[tags[ids]==g]
            if len(pool):
                sim[i,j]=data[pool].mean(0)
    for r in table('bootstrap_ci'):
        k=fields.index(r['metric'])
        v=sim[:,m.groups.index(r['group1']),k]
        if r['group2']:
            v=v-sim[:,m.groups.index(r['group2']),k]
        assert np.isfinite(v).sum()==int(r['valid'])
        np.testing.assert_allclose(np.nanpercentile(v,[2.5,97.5]),[float(r['boot_lower']),float(r['boot_upper'])],
                                   rtol=0,atol=1e-10)
    print('Explicit whole-winter resampling passed')


if __name__=='__main__':
    observations()
    if '--sources' not in sys.argv:
        checks()
        verify_bootstrap()
