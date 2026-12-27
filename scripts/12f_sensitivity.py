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

events=import_module('12e_conditional_probability').events
def main():
    h=m.highs()
    rng=np.random.default_rng(42)
    weights=[]
    for n in [23,19]:
        idx=rng.integers(n,size=(10000,n))
        weights.append(np.array([np.bincount(i,minlength=n) for i in idx]))
    rows,robust=[],[]
    def compute(key,track,num,den,scale=1):
        samples=[]
        estimates=[]
        for j in [0,1]:
            u,v=num[late==j],den[late==j]
            a,b=weights[j]@u,weights[j]@v
            samples.append(scale*np.divide(a,b,out=np.full(len(a),np.nan),where=b>0))
            estimates.append(scale*u.sum()/v.sum())
        for label,est,s in zip(m.periods+['Late-Early'],estimates+[estimates[1]-estimates[0]],
                            samples+[samples[1]-samples[0]]):
            low,high=np.nanpercentile(s,[2.5,97.5])
            rows.append(dict(variable=key,track=track,contrast=label,estimate=est,lower=low,upper=high,
                valid=np.isfinite(s).sum(),reps=10000,seed=42,scale=scale))
        # Delta method for period-specific ratios. Keep calendar gaps as zero scores.
        scores=np.zeros(len(d))
        for j in [0,1]:
            mask=late==j
            scores[mask]=(2*j-1)*(scale*num[mask]-estimates[j]*den[mask])/den[mask].sum()
        nobs=int((den>0).sum())
        for lag in [1,2]:
            var=scores@scores+2*sum((1-i/(lag+1))*scores[i:]@scores[:-i] for i in range(1,lag+1))
            se=np.sqrt(var*nobs/(nobs-2))
            diff=estimates[1]-estimates[0]
            ci=stats.t.ppf(.975,nobs-2)*se
            family=next((k for k,v in m.families.items() if key in v),None)
            if not family:
                family=('rates_s' if track=='Southward' else 'rates_other') if key in events else key
            robust.append(dict(variable=key,track=track,lag=lag,family=family+str(lag),valid_winters=nobs,
               difference=diff,se=se,df=nobs-2,lower=diff-ci,upper=diff+ci,p_raw=2*stats.t.sf(abs(diff/se),nobs-2)))
            if np.all(den==1):
                fit=sm.OLS(num,sm.add_constant(late)).fit(cov_type='HAC',cov_kwds=dict(maxlags=lag,use_correction=True))
                np.testing.assert_allclose(se,fit.bse[1])
    for key in sum(m.families.values(),[]):
        compute(key,'Annual',d[key].fillna(0).to_numpy(),d[key].notna().to_numpy(int))
    for track in m.tracks:
        g=h[h.track_type==track].groupby('winter_year')
        n=g.size().reindex(years,fill_value=0).to_numpy()
        def sums(key):
            return g[key].sum().reindex(years,fill_value=0).to_numpy()
        for name,key in events.items():
            compute(name,track,sums(key),n,100)
        if track=='Southward':
            for key in ['D_A_raw','D_A_anomaly']:
                compute(key,track,sums(key),n)
    m.save('bootstrap_ci',rows)
    m.save('period_hac',m.adjust(robust))
    print(pd.DataFrame(rows).query("contrast=='Late-Early'").round(4).to_string(index=False))
    print(m.adjust(robust).query("family in ['primary1','primary2','climate1','rates_s1']").round(5).to_string(index=False))

if __name__=='__main__':
    main()
