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

def corr(a,b,control=0):
    n=len(a)
    u,v=a-a.mean(),b-b.mean()
    cov=u@v/(n-1)
    r=u@v/np.sqrt((u@u)*(v@v))
    df=n-2-control
    t=r*np.sqrt(df/(1-r*r))
    p=2*stats.t.sf(abs(t),df)
    lo,hi=np.tanh(np.arctanh(r)+np.array([-1,1])*stats.norm.ppf(.975)/np.sqrt(df-1))
    test=stats.pearsonr(a,b)
    np.testing.assert_allclose(r,test.statistic,atol=1e-12)
    if not control:
        np.testing.assert_allclose([p,lo,hi],[test.pvalue,*test.confidence_interval()],atol=1e-12)
    return dict(n=n,covariance=cov,r=r,r2=r*r,t=t,df=df,p_raw=p,lower=lo,upper=hi)

def main():
    pairs=[(X,Y,'A+B')]+[(X,k,'A') for k in m.families['climate']]
    pairs+=[(k,Y,'B') for k in m.families['other_highs'][:4]]
    pairs+=[(X,k,'C') for k in ['n_cooling_highs','n_southward_cooling','n_southward_with_cold_surge','n_non_southward_cooling']]
    assert len(set((a,b) for a,b,g in pairs))==len(pairs)==13
    raw,spearman,trends,partial=[],[],[],[]
    adjusted={}
    for key in dict.fromkeys(k for a,b,_ in pairs for k in (a,b)):
        v=d[key].to_numpy()
        fit=sm.OLS(v,sm.add_constant(years-1979)).fit()
        adjusted[key]=fit.resid
        assert abs(fit.resid.mean())<1e-10
        for year,obs,pred,res in zip(years,v,fit.fittedvalues,fit.resid):
            trends.append(dict(variable=key,winter_year=year,observed=obs,fitted=pred,residual=res,
                  intercept_1979=fit.params[0],trend_slope=fit.params[1],trend_p=fit.pvalues[1]))
    for a,b,g in pairs:
        base=dict(x=a,y=b,group=g,family='primary' if g=='A+B' else 'exploratory')
        u,v=d[a].to_numpy(),d[b].to_numpy()
        r=corr(u,v)
        raw.append(dict(**base,**r))
        rs,p=stats.spearmanr(u,v)
        spearman.append(dict(**base,n=len(u),rho=rs,p_raw=p))
        s=corr(adjusted[a],adjusted[b],1)
        test=sm.OLS(v,sm.add_constant(np.c_[u,years-1979])).fit()
        np.testing.assert_allclose([s['t'],s['p_raw']],[test.tvalues[1],test.pvalues[1]],atol=1e-11)
        partial.append(dict(**base,raw_r=r['r'],**s))
    m.save('pearson_correlation',m.adjust(raw))
    m.save('spearman_correlation',m.adjust(spearman))
    m.save('detrended_correlation',m.adjust(partial))
    m.save('detrended_series',trends)
    m.save('period_correlation',[dict(period=p,**corr(x[late==i],y[late==i])) for i,p in enumerate(m.periods)])
    print(m.adjust(raw).assign(detrended=pd.DataFrame(partial).r).round(5).to_string(index=False))

if __name__=='__main__':
    main()
