"""Two-sided pooled score tests; individual Newcombe and log-ratio CIs."""
from importlib import import_module
from itertools import combinations
from math import sqrt,exp,log,hypot,copysign
import numpy as np
from scipy import stats
b=import_module('11b_chi_square_test')
m=b.m


def compare(g,h,x,n,y,k):
    p,q=x/n,y/k
    pool=(x+y)/(n+k)
    rd=p-q
    se=sqrt(pool*(1-pool)*(1/n+1/k))
    z=rd/se
    prob=2*stats.norm.sf(abs(z))
    t=[[x,n-x],[y,k-y]]
    # Uncorrected Pearson on a 2x2 table equals the pooled z statistic squared.
    test=stats.chi2_contingency(t,correction=False)
    np.testing.assert_allclose([z,prob],[copysign(sqrt(test.statistic),rd),test.pvalue],atol=0,rtol=1e-10)
    s=m.interval(x,n)
    u=m.interval(y,k)
    low=rd-hypot(p-s['wilson_lower'],u['wilson_upper']-q)
    high=rd+hypot(s['wilson_upper']-p,q-u['wilson_lower'])
    half=1.96*hypot(s['se'],u['se'])
    rr=rrlo=rrhi=logse=None
    if x and y:
        rr=p/q
        logse=sqrt(1/x-1/n+1/y-1/k)
        rrlo,rrhi=[exp(log(rr)+sign*1.96*logse) for sign in (-1,1)]
    return dict(group1=g,group2=h,family='primary' if g==m.types[0] else 'exploratory',
        x1=x,n1=n,x2=y,n2=k,p1=p,p2=q,pooled=pool,se_pool=se,z=z,p_raw=prob,
        min_observed=np.min(t),min_expected=test.expected_freq.min(),normal_min10=test.expected_freq.min()>=10,
        fisher_two_sided=stats.fisher_exact(t).pvalue,rd=rd,rd_pp=100*rd,newcombe_lower_pp=100*low,
        newcombe_upper_pp=100*high,normal_lower_pp=100*(rd-half),normal_upper_pp=100*(rd+half),
        rr=rr,log_rr_se=logse,rr_lower=rrlo,rr_upper=rrhi)


def main():
    rows=list(m.read(m.path))
    comparisons=[]
    for event,key in m.outcomes.items():
        parts=[dict(event=event,**compare(g,h,*m.counts(rows,key,g),*m.counts(rows,key,h)))
               for g,h in combinations(m.types,2)]
        b.holm(parts[:3])
        b.holm(parts[3:])
        b.holm(parts,'p_holm_six')
        for r in parts:
            r['decision']='Reject H0' if r['p_holm']<.05 else 'Fail to reject H0'
        comparisons.extend(parts)
    m.save(m.file('pairwise_proportions'),comparisons)
    m.save(m.file('relative_risk'),[{k:r[k] for k in 'event family group1 group2 x1 n1 x2 n2 rr log_rr_se rr_lower rr_upper'.split()} for r in comparisons])


if __name__=='__main__':
    main()
