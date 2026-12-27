"""Event-level summaries and distribution diagnostics before inference."""
from importlib import import_module
import numpy as np
from scipy import stats
m=import_module('10_cooling_metrics')


def summary(x):
    v=x[np.isfinite(x)]
    n=len(v)
    sd=v.std(ddof=1)
    se=sd/np.sqrt(n)
    q1,med,q3=np.percentile(v,[25,50,75])
    margin=stats.t.ppf(.975,n-1)*se
    return dict(total=len(x),n_valid=n,excluded=len(x)-n,mean=v.mean(),median=med,variance=v.var(ddof=1),
                sd=sd,se=se,minimum=v.min(),maximum=v.max(),q25=q1,q75=q3,iqr=q3-q1,
                ci_lower=v.mean()-margin,ci_upper=v.mean()+margin)


def main():
    rows=list(m.read(m.path))
    details,occ,tab,diag,main_table=[],[],[],[],[]
    for g in m.groups:
        group=m.subset(rows,g)
        for key in m.metrics:
            details.append(dict(track_type=g,metric=key,**summary(m.values(group,key))))
        x=m.values(group,m.primary)
        s=summary(x)
        l,u=s['q25']-1.5*s['iqr'],s['q75']+1.5*s['iqr']
        out=[r for r,v in zip(group,x) if v<l or v>u]
        diag.append(dict(track_type=g,n=s['n_valid'],skewness=stats.skew(x,bias=False,nan_policy='omit'),
            excess_kurtosis=stats.kurtosis(x,bias=False,nan_policy='omit'),lower_fence=l,upper_fence=u,
            outliers=len(out),ids='|'.join(r['high_id'] for r in out),values='|'.join(r[m.primary] for r in out)))
        row=dict(track_type=g,total=len(group))
        for key in ['raw','anomaly']:
            valid=[r for r in group if r['state_'+key]]
            row[key+'_denominator']=len(valid)
            for state in ('Cooling','No change','Warming'):
                count=sum(r['state_'+key]==state for r in valid)
                prefix=key+'_'+state.lower().replace(' ','_')
                row[prefix]=count
                row[prefix+'_pct']=100*count/len(valid)
        for key in ['cooling_ge_1','cooling_ge_2','cooling_ge_3','cooling_ge_5','cold_surge_occurred']:
            v=m.values(group,key)
            row[key]=int(np.nansum(v))
            row[key+'_denominator']=np.isfinite(v).sum()
            row[key+'_pct']=100*np.nanmean(v)
        occ.append(row)
        main_table.append(dict(**row,mean_D_A_anomaly=s['mean'],sd=s['sd'],t_lower=s['ci_lower'],t_upper=s['ci_upper']))
        cross=dict(track_type=g)
        for i,name in [('1','cooling'),('0','no_cooling')]:
            for j,tag in [('1','onset'),('0','no_onset')]:
                cross[name+'_'+tag]=sum(r['cooling_occurred_raw']==i and r['cold_surge_occurred']==j for r in group)
        cross['valid']=sum(list(cross.values())[1:])
        tab.append(cross)
    for row in details:
        row['rank']=None if row['track_type']=='All' else 1+sum(o['mean']>row['mean'] for o in details
             if o['track_type']!='All' and o['metric']==row['metric'])
    for name,table in [('cooling_summary',details),('cooling_occurrence',occ),('main_table',main_table),
                       ('distribution_diagnostics',diag),('cooling_cold_surge_table',tab)]:
        m.save(m.output(name),table)


if __name__=='__main__':
    main()
