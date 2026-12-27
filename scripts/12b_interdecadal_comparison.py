from importlib import import_module
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
m=import_module('12_build_annual_statistics')
X,Y=m.X,m.Y
d=pd.read_csv(m.annual)
x,y=d[X].to_numpy(),d[Y].to_numpy()
late=(d.period=='Late').astype(int).to_numpy()
years=d.winter_year.to_numpy()

def summary(values,count=False):
    v=np.asarray(values,float)
    a=v[np.isfinite(v)]
    n=len(a)
    s=a.std(ddof=1)
    se=s/np.sqrt(n)
    w=stats.t.ppf(.975,n-1)*se
    return dict(n=n,excluded=len(v)-n,total=a.sum() if count else None,mean=a.mean(),median=np.median(a),
      variance=s*s,sd=s,se=se,minimum=a.min(),maximum=a.max(),iqr=stats.iqr(a),lower=a.mean()-w,upper=a.mean()+w)

def welch(e,l,count=False):
    a,b=summary(e),summary(l)
    n,k=a['n'],b['n']
    u,v=a['variance']/n,b['variance']/k
    se=np.sqrt(u+v)
    df=(u+v)**2/(u*u/(n-1)+v*v/(k-1))
    diff=b['mean']-a['mean']
    t=diff/se
    p=2*stats.t.sf(abs(t),df)
    ci=stats.t.ppf(.975,df)*se
    g=(1-3/(4*(n+k-2)-1))*diff/np.sqrt(((n-1)*a['variance']+(k-1)*b['variance'])/(n+k-2))
    test=stats.ttest_ind(l,e,equal_var=False,nan_policy='omit')
    np.testing.assert_allclose([t,df,p,diff-ci,diff+ci],[test.statistic,test.df,test.pvalue,*test.confidence_interval()])
    return dict(early_n=n,late_n=k,early_mean=a['mean'],late_mean=b['mean'],difference=diff,
      relative_pct=100*diff/a['mean'] if count and a['mean'] else None,se=se,t=t,df=df,p_raw=p,
      lower=diff-ci,upper=diff+ci,hedges_g=g)

def poisson(key,predictor,z,exposure=False):
    a=d[key].to_numpy()
    matrix=sm.add_constant(z)
    offset=np.log(d.valid_djf_days.to_numpy()) if exposure else np.zeros(len(a))
    glm=sm.GLM(a,matrix,family=sm.families.Poisson(),offset=offset)
    fit=glm.fit()
    robust=glm.fit(cov_type='HC0')
    phi=fit.pearson_chi2/fit.df_resid
    assert fit.converged and robust.converged
    return dict(variable=key,predictor=predictor,unit='day' if exposure else 'winter',n=len(a),
        mean=a.mean(),variance=a.var(ddof=1),intercept=fit.params[0],beta=fit.params[1],
        se=fit.bse[1],irr=np.exp(fit.params[1]),lower=np.exp(fit.conf_int()[1,0]),upper=np.exp(fit.conf_int()[1,1]),
        p_raw=fit.pvalues[1],pearson=fit.pearson_chi2,df=fit.df_resid,dispersion=phi,
        dispersion_p=stats.chi2.sf(fit.pearson_chi2,fit.df_resid),deviance=fit.deviance,
        converged=fit.converged,iterations=fit.fit_history['iteration'],robust_se=robust.bse[1],
        robust_lower=np.exp(robust.conf_int()[1,0]),robust_upper=np.exp(robust.conf_int()[1,1]),robust_p=robust.pvalues[1])

def main():
    rows,desc,counts=[],[],[]
    for family,keys in m.families.items():
        for key in keys:
            count=key.startswith('n_')
            a=d[key].to_numpy()
            for j,label in enumerate(m.periods):
                desc.append(dict(variable=key,period=label,**summary(a[late==j],count)))
            rows.append(dict(variable=key,family=family,**welch(a[late==0],a[late==1],count)))
    for expo in [False,True]:
        for key in m.primary:
            counts.append(dict(family='daily' if expo else 'winter',**poisson(key,'period',late,expo)))
    counts.append(dict(family='annual_x',**poisson(Y,X,x)))
    models=m.adjust(counts)
    models['robust_holm']=m.adjust(counts,'robust_p').p_holm
    m.save('count_regression',models)
    m.save('interdecadal_summary',desc)
    w=m.adjust(rows)
    m.save('welch_ttest',w)
    print(w[['variable','early_mean','late_mean','difference','relative_pct','lower','upper','t','df','p_raw','p_holm','hedges_g']].round(5).to_string(index=False))
    print(models[['variable','unit','irr','lower','upper','p_raw','p_holm','robust_holm','dispersion']].round(5))

if __name__=='__main__':
    main()
