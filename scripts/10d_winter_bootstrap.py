"""All groups use the same draws. Empty groups remain NA."""
from importlib import import_module
import numpy as np
m=import_module('10_cooling_metrics')
boot=import_module('09c_composite_bootstrap')


def main():
    rows=list(m.read(m.path))
    years=m.values(rows,'winter_year')
    w=boot.weights()
    groups=m.groups
    res,sim=[],{}
    def add(key,g,h,point,draws,lo=None,hi=None):
        l,u=np.nanpercentile(draws,[2.5,97.5])
        has=l<=0<=u
        classical=lo<=0<=hi if lo is not None else None
        res.append(dict(metric=key,group1=g,group2=h,estimate=point,valid=np.isfinite(draws).sum(),
            t_lower=lo,t_upper=hi,t_width=hi-lo if lo is not None else None,t_includes_zero=classical,
            boot_lower=l,boot_upper=u,boot_width=u-l,boot_includes_zero=has,
            zero_inclusion_changed=has!=classical if classical is not None else None))
    summary=list(m.read(m.output('cooling_summary')))
    for key in m.metrics+['cooling_occurred_raw','cooling_occurred_anomaly']:
        x=m.values(rows,key)
        for g in groups:
            select=np.array([g=='All' or r['track_type']==g for r in rows]) & np.isfinite(x)
            wi=years[select].astype(int)-1979
            num=w@np.bincount(wi,weights=x[select],minlength=42)
            den=w@np.bincount(wi,minlength=42)
            vals=np.divide(num,den,out=np.full_like(num,np.nan),where=den>0)
            sim[g,key]=vals
            if key in m.metrics:
                r=next(r for r in summary if r['metric']==key and r['track_type']==g)
                add(key,g,'',x[select].mean(),vals,float(r['ci_lower']),float(r['ci_upper']))
                r.update(boot_lower=res[-1]['boot_lower'],boot_upper=res[-1]['boot_upper'],valid_reps=res[-1]['valid'])
            else:
                add(key,g,'',x[select].mean(),vals)
    for r in m.read(m.output('welch_ttest')):
        g,h=r['group1'],r['group2']
        add(m.primary,g,h,float(r['mean_difference']),sim[g,m.primary]-sim[h,m.primary],
            float(r['ci_lower']),float(r['ci_upper']))
    m.save(m.output('bootstrap_ci'),res)
    m.save(m.output('sensitivity'),summary)
    print('Valid replicates',min(r['valid'] for r in res),max(r['valid'] for r in res))


if __name__=='__main__':
    main()
