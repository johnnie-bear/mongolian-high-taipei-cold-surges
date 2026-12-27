"""Stage 8 windows, on available and common samples."""
from importlib import import_module
import numpy as np
d=import_module('11d_cluster_bootstrap')
m=d.m


def main():
    rows=list(m.read(m.path))
    prior={(r['sample'],r['method'],r['track_type']):r for r in m.read(m.R/'stage8_matching_sensitivity.csv')}
    out,tests=[],[]
    for sample in ['available','common']:
        for method,key in m.windows.items():
            selected=[r for r in rows if r[key]!='' and (sample=='available' or all(r[v]!='' for v in m.windows.values()))]
            info,cells=d.b.chi(m.table(selected,key))
            model=d.cluster(selected,key)
            base=dict(sample=sample,method=method)
            tests.append(dict(**base,**info,**{'cluster_'+k:v for k,v in model.items()}))
            for g in m.groups:
                old=prior[sample,method,'Total' if g=='All' else g]
                x,n=m.counts(selected,key,g)
                days=np.array([float(r['effective_days']) if method=='B' else 8 if method=='A' else 6 for r in m.subset(selected,g)])
                assert (x,n)==(int(old['numerator']),int(old['denominator']))
                assert abs(days.mean()-float(old['mean_days']))<1e-10
                out.append(dict(**base,track_type=g,n=n,excluded=len(m.subset(rows,g))-n,events=x,no_event=n-x,
                    **m.interval(x,n),mean_days=days.mean(),min_days=days.min(),max_days=days.max(),
                    overall_chi2=info['chi2'],df=3,overall_p=info['p_raw'],cramers_v=info['cramers_v'],
                    cluster_F=model['F'],df1=3,df2=model['df2'],cluster_p=model['p_raw']))
    m.save(m.file('matching_sensitivity'),out)
    m.save(m.file('window_tests'),tests)


if __name__=='__main__':
    main()
