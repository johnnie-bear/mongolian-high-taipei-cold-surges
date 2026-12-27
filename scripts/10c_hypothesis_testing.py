"""Pre-specified right-tailed means and two-sided Welch contrasts."""
from importlib import import_module
from itertools import combinations
from math import sqrt,lgamma,exp,log
import numpy as np
from scipy import stats
m=import_module('10_cooling_metrics')


def holm(rows,field='p_holm'):
    adj=0
    for j,r in enumerate(sorted(rows,key=lambda r:r['p_raw'])):
        adj=min(1,max(adj,(len(rows)-j)*r['p_raw']))
        r[field]=adj


def test(groups):
    one,pairs=[],[]
    for g,x in groups.items():
        n=len(x)
        df=n-1
        s=x.std(ddof=1)
        se=s/sqrt(n)
        t=x.mean()/se
        p=stats.t.sf(t,df)
        q=stats.t.ppf(.95,df)
        margin=stats.t.ppf(.975,df)*se
        obj=stats.ttest_1samp(x,0,alternative='greater')
        np.testing.assert_allclose([t,p,df,x.mean()-q*se],[obj.statistic,obj.pvalue,obj.df,obj.confidence_interval().low],rtol=1e-10,atol=1e-9)
        np.testing.assert_allclose(p,obj.pvalue,rtol=1e-10,atol=0)
        one.append(dict(track_type=g,n=n,mean=x.mean(),sd=s,se=se,t=t,df=df,critical=q,p_raw=p,
                        ci_lower=x.mean()-margin,ci_upper=x.mean()+margin,lower_bound=x.mean()-q*se))
    holm(one)
    for g,h in combinations(m.types,2):
        x,y=groups[g],groups[h]
        n,k=len(x),len(y)
        s,u=x.std(ddof=1),y.std(ddof=1)
        v,w=s*s/n,u*u/k
        diff=x.mean()-y.mean()
        se=sqrt(v+w)
        df=(v+w)**2/(v*v/(n-1)+w*w/(k-1))
        t=diff/se
        p=2*stats.t.sf(abs(t),df)
        q=stats.t.ppf(.975,df)
        lower,upper=diff-q*se,diff+q*se
        obj=stats.ttest_ind(x,y,equal_var=False,alternative='two-sided')
        np.testing.assert_allclose([t,df,p,lower,upper],[obj.statistic,obj.df,obj.pvalue,*obj.confidence_interval()],rtol=1e-10,atol=1e-9)
        np.testing.assert_allclose(p,obj.pvalue,rtol=1e-10,atol=0)
        nu=n+k-2
        pooled=sqrt(((n-1)*s*s+(k-1)*u*u)/nu)
        J=exp(lgamma(nu/2)-log(nu/2)/2-lgamma((nu-1)/2))
        pairs.append(dict(group1=g,group2=h,family='primary' if g==m.types[0] else 'exploratory',
            n1=n,n2=k,mean1=x.mean(),mean2=y.mean(),sd1=s,sd2=u,mean_difference=diff,se=se,t=t,
            df=df,critical=q,p_raw=p,ci_lower=lower,ci_upper=upper,pooled_sd=pooled,J=J,hedges_g=J*diff/pooled))
    holm(pairs[:3])
    holm(pairs[3:])
    holm(pairs,'p_holm_six')
    for r in one+pairs:
        r['decision']='Reject H0' if r['p_holm']<.05 else 'Fail to reject H0'
    return one,pairs


def main():
    rows=list(m.read(m.path))
    sens=[]
    for key in [m.primary,'alternative_anomaly','D_A_anomaly_31','D_A_raw']:
        groups={g:m.values(m.subset(rows,g),key) for g in m.types}
        one,pairs=test({g:x[np.isfinite(x)] for g,x in groups.items()})
        if key==m.primary:
            m.save(m.output('one_sample_ttest'),one)
            m.save(m.output('welch_ttest'),pairs)
            m.save(m.output('effect_size'),[{k:r[k] for k in ['group1','group2','family','mean_difference','ci_lower','ci_upper','pooled_sd','J','hedges_g']} for r in pairs])
        for r in one+pairs:
            sens.append(dict(metric=key,group1=r.get('track_type',r.get('group1')),group2=r.get('group2'),
                family=r.get('family','one_sample'),estimate=r.get('mean',r.get('mean_difference')),
                **{k:r[k] for k in ['t','df','ci_lower','ci_upper','p_raw','p_holm','decision']}))
    m.save(m.output('sensitivity_tests'),sens)


if __name__=='__main__':
    main()
