import statsmodels.api as sm
from importlib import import_module
import numpy as np
import pandas as pd
from scipy import stats
m=import_module('12i_background_temperature')
h=pd.read_csv(m.path,float_precision='round_trip')
y=h[m.target].to_numpy()
late=(h.period=='Late').to_numpy(int)

from scipy.special import expit,logit

winter=h.winter_year.to_numpy()
clusters=np.unique(winter)
G=len(clusters)

def fit(z):
    model=sm.GLM(y,z,family=sm.families.Binomial())
    r=model.fit(cov_type='cluster',cov_kwds=dict(groups=winter,use_correction=True,df_correction=True),use_t=True)
    assert r.converged and r.df_resid_inference==G-1
    p=r.fittedvalues
    inv=np.linalg.inv(z.T@((p*(1-p))[:,None]*z))
    scores=(clusters[:,None]==winter)@((y-p)[:,None]*z)
    scale=G/(G-1)*(len(y)-1)/(len(y)-z.shape[1])
    m.close(r.cov_params(),scale*inv@scores.T@scores@inv)
    assert np.linalg.eigvalsh(r.cov_params()).min()>0
    return r

def main():
    models,diag,influ,curves,leave=[],[],[],[],[]
    for j,key in enumerate(['background_temperature','background_temperature','background_anomaly'],1):
        a=h[key].to_numpy()
        terms=['intercept',key]+(['late'] if j>1 else [])
        z=sm.add_constant(a if j==1 else np.c_[a,late])
        # Overlap of both outcome ranges in each stratum rules out separation.
        for mask in ([np.ones(len(y),bool)] if j==1 else [late==0,late==1]):
            subsets=[a[mask&(y==v)] for v in [0,1]]
            assert max(q.min() for q in subsets)<min(q.max() for q in subsets)
        r=fit(z)
        for i,k in enumerate(terms):
            l,u=r.conf_int()[i]
            models.append(dict(model=j,term=k,n=len(y),clusters=G,df=G-1,converged=r.converged,
                beta=r.params[i],se=r.bse[i],t=r.tvalues[i],p=r.pvalues[i],lower=l,upper=u,
                odds_ratio=np.exp(r.params[i]),or_lower=np.exp(l),or_upper=np.exp(u)))
        sq=fit(np.c_[z,(a-a.mean())**2])
        inf=r.get_influence()
        cook=inf.cooks_distance[0]
        for i,row in enumerate(h.itertuples()):
            influ.append(dict(model=j,high_id=row.high_id,winter_year=row.winter_year,
                fitted=r.fittedvalues[i],leverage=inf.hat_matrix_diag[i],cook=cook[i],flag=cook[i]>4/len(y)))
        for yr in clusters:
            mask=winter!=yr
            refit=sm.GLM(y[mask],z[mask],family=sm.families.Binomial()).fit()
            assert refit.converged
            leave.append(dict(model=j,removed=yr,beta=refit.params[1],odds_ratio=np.exp(refit.params[1])))
        diag.append(dict(model=j,quadratic_beta=sq.params[-1],quadratic_p=sq.pvalues[-1],separation=False,
           iterations=r.fit_history['iteration'],cook_max=cook.max(),cook_flagged=sum(cook>4/len(y)),
           min_fitted=r.fittedvalues.min(),max_fitted=r.fittedvalues.max(),deviance=r.deviance))
        if j==2:
            for k,p in enumerate(m.periods):
                vals=a[late==k]
                grid=np.linspace(vals.min(),vals.max(),150)
                xx=np.c_[np.ones(len(grid)),grid,np.full(len(grid),k)]
                eta=xx@r.params
                half=stats.t.ppf(.975,G-1)*np.sqrt(((xx@r.cov_params())*xx).sum(1))
                curves.extend(dict(period=p,temperature=t,probability=expit(v),lower=expit(v-b),upper=expit(v+b))
                              for t,v,b in zip(grid,eta,half))
    for name,rows in [('logistic_regression',models),('logistic_diagnostics',diag),('logistic_influence',influ),
                     ('logistic_leave_winter',leave),('estimated_probability',curves)]:
        m.save(name,rows)
    print(pd.DataFrame(models).round(5).to_string(index=False))
    print(pd.DataFrame(diag).round(5).to_string(index=False))
    print(pd.DataFrame(leave).groupby('model').odds_ratio.agg(['min','max']))

if __name__=='__main__':
    main()
