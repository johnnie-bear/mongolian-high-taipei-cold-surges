"""One-to-one event integration, locked margins and proportion estimates."""
from importlib import import_module
from math import sqrt
import numpy as np
from scipy import stats

a=import_module('09_temperature_anomaly')
P,R,read,save,types=a.P,a.R,a.read,a.save,a.TYPES
groups=types+['All']
outcomes={'cooling':'cooling_occurred_raw','cold_surge':'cold_surge_occurred'}
windows=dict(A='cold_surge_occurred',B='track_limited_match',C='post_peak_match')
path=P/'high_event_occurrence.csv'
z=1.95996398454


def file(key):
    return R/('stage11_'+key+'.csv')


def load(key):
    return list(read(file(key)))


def index(name,key='high_id'):
    rows=list(read(P/(name+'.csv')))
    result={r[key]:r for r in rows}
    assert len(rows)==len(result)==269 and '' not in result
    return result


def subset(rows,g):
    return [r for r in rows if g=='All' or r['track_type']==g]


def counts(rows,key,g):
    v=[r[key] for r in subset(rows,g) if r[key]!='']
    assert set(v)<={'0','1'}
    return v.count('1'),len(v)


def table(rows,key):
    return np.array([[x,n-x] for x,n in (counts(rows,key,g) for g in types)])


def interval(x,n):
    assert 0<=x<=n
    if not n:
        return dict.fromkeys('proportion percentage se wald_lower wald_upper wald_in_range min10 wilson_lower wilson_upper'.split())
    p=x/n
    se=sqrt(p*(1-p)/n)
    low,high=p-1.96*se,p+1.96*se
    c=(p+z*z/(2*n))/(1+z*z/n)
    w=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    l,u=max(0,c-w),min(1,c+w)
    np.testing.assert_allclose([l,u],stats.binomtest(x,n).proportion_ci(method='wilson'),rtol=0,atol=1e-12)
    return dict(proportion=p,percentage=100*p,se=se,wald_lower=low,wald_upper=high,
                wald_in_range=0<=low<=high<=1,min10=min(x,n-x)>=10,wilson_lower=l,wilson_upper=u)


def integrate():
    original=index('mongolian_high_events','event_id')
    cooling=index('high_cooling_metrics')
    matches=index('high_cold_surge_matching')
    assert original.keys()==cooling.keys()==matches.keys()
    rows=[]
    for k,h in original.items():
        c,b=cooling[k],matches[k]
        assert all(h[f]==b[f]==c[f] for f in ('winter_year','track_type','day0_taipei','day0_utc'))
        assert b['wind_code']==c['wind_code']==h['wind']
        assert all(c[f]==b[f] for f in ('period','cold_surge_occurred','matched_cold_surge_count'))
        assert int(c['cooling_occurred_raw'])==(float(c['D_A_raw'])>0)
        assert int(b['cold_surge_occurred'])==(int(b['matched_cold_surge_count'])>0)
        row={f:c[f] for f in 'high_id winter_year period track_type wind_code day0_utc day0_taipei D_A_raw D_A_anomaly cooling_occurred_raw cooling_occurred_anomaly'.split()}
        row.update({f:b[f] for f in 'cold_surge_occurred track_limited_match post_peak_match matched_cold_surge_count shared_cold_surge_flag multiple_cold_surges_flag matched_event_ids window_start window_end effective_days'.split()})
        row.update(quality_flag=b['quality_flag'],cooling_quality_flag=c['quality_flag'])
        rows.append(row)
    expected=[[[101,14],[15,12],[47,36],[37,7]],[[48,67],[10,17],[36,47],[17,27]],
              [[40,74],[6,19],[19,63],[16,28]],[[25,90],[10,17],[26,57],[13,31]]]
    for key,ref in zip([outcomes['cooling'],*windows.values()],expected):
        np.testing.assert_array_equal(table(rows,key),ref)
    assert sum(r['is_djf_onset']=='True' for r in read(P/'cold_surges_modified_rule_b.csv'))==179
    save(path,rows)
    return rows


def main():
    rows=integrate()
    previous={r['track_type']:r for r in read(R/'stage10_main_table.csv')}
    summary,combined=[],[]
    for g in groups:
        sub=subset(rows,g)
        n=len(sub)
        x,_=counts(sub,outcomes['cooling'],g)
        y,_=counts(sub,outcomes['cold_surge'],g)
        both=sum(r['cooling_occurred_raw']==r['cold_surge_occurred']=='1' for r in sub)
        for key,v,d in [('cooling',x,n),('cold_surge',y,n),('both',both,n),
                        ('surge_given_cooling',both,x),('surge_given_no_cooling',y-both,n-x)]:
            summary.append(dict(track_type=g,event=key,total=n,n=d,events=v,non_events=d-v,**interval(v,d)))
        prior=previous[g]
        assert [x,y,n]==[int(prior[f]) for f in ['raw_cooling','cold_surge_occurred','total']]
        vals=[float(r['D_A_anomaly']) for r in sub]
        np.testing.assert_allclose([np.mean(vals),np.std(vals,ddof=1)],[float(prior['mean_D_A_anomaly']),float(prior['sd'])])
        combined.append(dict(track_type=g,n=n,mean_D_A_anomaly=prior['mean_D_A_anomaly'],sd=prior['sd'],
            cooling=x,cooling_pct=100*x/n,cold_surge=y,cold_surge_pct=100*y/n))
    save(file('probability_summary'),summary)
    save(file('integrated_summary'),combined)
    for name,key in outcomes.items():
        obs=table(rows,key)
        save(file('contingency_'+name),[dict(track_type=g,event=x,no_event=y,total=x+y)
              for g,(x,y) in zip(groups,np.vstack([obs,obs.sum(0)]))])
        print(name,obs.tolist(),obs.sum(0))


if __name__=='__main__':
    main()
