"""Paired winter bootstrap and categorical binomial logit GLM with CR1S covariance."""
from importlib import import_module
from itertools import combinations
import numpy as np
from scipy import stats
from scipy.special import expit,logit
b=import_module('11b_chi_square_test')
m=b.m
boot=import_module('09c_composite_bootstrap')


def cluster(rows,key):
    y=np.array([int(r[key]) for r in rows])
    years=np.array([int(r['winter_year']) for r in rows])
    groups=np.unique(years)
    G=len(groups)
    indicators=np.array([[r['track_type']==g for g in m.types] for r in rows],float)
    X=np.column_stack([np.ones(len(y)),indicators[:,1:]])
    N,K=X.shape
    obs=m.table(rows,key)
    assert np.all(obs>0) and np.linalg.matrix_rank(X)==4
    beta=np.zeros(K)
    for step in range(1,51):
        p=expit(X@beta)
        info=X.T@((p*(1-p))[:,None]*X)
        delta=np.linalg.solve(info,X.T@(y-p))
        beta+=delta
        if np.max(abs(delta))<1e-11:
            break
    else:
        raise RuntimeError('GLM failed to converge')
    p=expit(X@beta)
    bread=np.linalg.inv(X.T@((p*(1-p))[:,None]*X))
    scores=(groups[:,None]==years)@((y-p)[:,None]*X)
    scale=G/(G-1)*(N-1)/(N-K)
    cov=scale*bread@scores.T@scores@bread
    # Verify in a second parametrization with four analytic group logits.
    q=obs[:,0]/obs.sum(1)
    transform=np.eye(4)
    transform[1:,0]=-1
    influences=((groups[:,None]==years)@((y-indicators@q)[:,None]*indicators))/(obs.sum(1)*q*(1-q))
    np.testing.assert_allclose(beta,transform@logit(q),atol=1e-10)
    np.testing.assert_allclose(cov,scale*transform@influences.T@influences@transform.T,atol=1e-10)
    assert np.allclose(cov,cov.T) and np.linalg.eigvalsh(cov).min()>0
    W=beta[1:]@np.linalg.solve(cov[1:,1:],beta[1:])
    F=W/3
    return dict(n=N,clusters=G,reference='Southward',converged=True,iterations=step,
                cr1s=scale,min_eigenvalue=np.linalg.eigvalsh(cov).min(),rank=np.linalg.matrix_rank(cov),
                wald=W,F=F,df1=3,df2=G-1,p_raw=stats.f.sf(F,3,G-1),
                **dict(zip(['intercept']+m.types[1:],beta)),
                **{f'cov_{i}{j}':cov[i,j] for i in range(4) for j in range(i,4)})


def main():
    rows=list(m.read(m.path))
    weights=boot.weights()
    year=np.array([int(r['winter_year'])-1979 for r in rows])
    by_winter=np.eye(42)[year].T
    track=np.array([[r['track_type']==g for g in m.types] for r in rows],float)
    n=weights@(by_winter@track)
    reps,models=[],[]
    tests=m.load('chi_square')
    def record(event,metric,g,h,estimate,vals):
        lo,hi=np.nanpercentile(vals,[2.5,97.5])
        reps.append(dict(event=event,metric=metric,group1=g,group2=h,estimate=estimate,
                         boot_lower=lo,boot_upper=hi,valid=np.isfinite(vals).sum(),reps=boot.REPS,seed=boot.SEED))
    vs={}
    for event,key in m.outcomes.items():
        models.append(dict(event=event,**cluster(rows,key)))
        y=np.array([int(r[key]) for r in rows])
        x=weights@(by_winter@(track*y[:,None]))
        obs=m.table(rows,key)
        q=obs[:,0]/obs.sum(1)
        p=np.divide(x,n,out=np.full_like(x,np.nan),where=n>0)
        pooled=x.sum(1)/n.sum(1)
        record(event,'proportion','All','',y.mean(),pooled)
        for j,g in enumerate(m.types):
            record(event,'proportion',g,'',q[j],p[:,j])
        for i,j in combinations(range(4),2):
            record(event,'RD_pp',m.types[i],m.types[j],100*(q[i]-q[j]),100*(p[:,i]-p[:,j]))
        den=n.sum(1)*pooled*(1-pooled)
        num=(n*(p-pooled[:,None])**2).sum(1)
        v=np.sqrt(np.divide(num,den,out=np.full_like(num,np.nan),where=den>0))
        point=float(next(t['cramers_v'] for t in tests if t['event']==event))
        vs[event]=(point,v)
        record(event,'V','','',point,v)
    record('cooling_minus_cold_surge','Delta_V','','',vs['cooling'][0]-vs['cold_surge'][0],vs['cooling'][1]-vs['cold_surge'][1])
    b.holm(models)
    for r in models:
        r['decision']='Reject H0' if r['p_holm']<.05 else 'Fail to reject H0'
    m.save(m.file('cluster_adjusted_tests'),models)
    m.save(m.file('bootstrap_ci'),reps)
    m.save(m.file('cramers_v'),[r for r in reps if r['metric'] in ['V','Delta_V']])
    summary=m.load('probability_summary')
    for s in summary:
        target=next((r for r in reps if r['metric']=='proportion' and r['group1']==s['track_type'] and r['event']==s['event']),{})
        s.update({k:target.get(k) for k in ['boot_lower','boot_upper','valid']})
    m.save(m.file('probability_summary'),summary)


if __name__=='__main__':
    main()
