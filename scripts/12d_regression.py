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

from statsmodels.stats.diagnostic import het_breuschpagan,linear_reset
from statsmodels.stats.stattools import durbin_watson
from statsmodels.tsa.stattools import acf

def main():
    model=sm.OLS(y,sm.add_constant(x)).fit()
    control=sm.OLS(y,sm.add_constant(np.c_[x,late])).fit()
    models={'OLS':model,'period_control':control}
    for lag in [1,2]:
        models['HAC'+str(lag)]=model.get_robustcov_results(cov_type='HAC',maxlags=lag,use_correction=True,use_t=True)
    out=[]
    for name,r in models.items():
        ci=r.conf_int()
        out.append(dict(model=name,n=int(r.nobs),intercept=r.params[0],intercept_se=r.bse[0],
           intercept_lower=ci[0,0],intercept_upper=ci[0,1],intercept_p=r.pvalues[0],slope=r.params[1],
           slope_se=r.bse[1],lower=ci[1,0],upper=ci[1,1],t=r.tvalues[1],p_raw=r.pvalues[1],
           F=r.fvalue,df1=r.df_model,df2=r.df_resid,F_p=r.f_pvalue,r2=r.rsquared,adj_r2=r.rsquared_adj,
           sse=r.ssr,ssr=r.ess,sst=r.centered_tss,rmse=np.sqrt(r.ssr/len(x)),residual_se=np.sqrt(r.mse_resid),
           period_beta=r.params[2] if len(r.params)>2 else None,period_p=r.pvalues[2] if len(r.params)>2 else None))
    m.save('linear_regression',out)
    r=model
    influence=r.get_influence()
    cooks=influence.cooks_distance[0]
    h=influence.hat_matrix_diag
    diag=pd.DataFrame(dict(winter_year=years,x=x,y=y,dx=x-x.mean(),dy=y-y.mean(),fitted=r.fittedvalues,
         residual=r.resid,studentized=influence.resid_studentized_external,leverage=h,cooks_d=cooks,
         cook_flag=cooks>4/len(x),leverage_flag=h>4/len(x)))
    m.save('regression_diagnostics',diag)
    bp=het_breuschpagan(r.resid,r.model.exog,robust=False)
    ko=het_breuschpagan(r.resid,r.model.exog)
    reset=linear_reset(r,power=2,use_f=True)
    sw=stats.shapiro(r.resid)
    ac=[]
    for k in list(dict.fromkeys(sum(m.families.values(),[])))+['residual']:
        v=r.resid if k=='residual' else d[k].to_numpy()
        lags=acf(v,nlags=5,fft=False,missing='conservative')[1:]
        ac.append(dict(variable=k,**{'acf'+str(i+1):q for i,q in enumerate(lags)}))
    ac=pd.DataFrame(ac).set_index('variable')
    m.save('autocorrelation',ac.reset_index())
    a=ac.loc[X,'acf1']*ac.loc[Y,'acf1']
    ne=len(x)*(1-a)/(1+a)
    pr=np.corrcoef(x,y)[0,1]
    m.save('diagnostic_tests',[dict(bp=bp[0],bp_p=bp[1],koenker_p=ko[1],shapiro=sw.statistic,shapiro_p=sw.pvalue,
          reset_F=reset.fvalue,reset_p=reset.pvalue,dw=durbin_watson(r.resid),residual_lag1=ac.loc['residual','acf1'],
          n_eff=ne,within_range=2<ne<=len(x),approx_p=2*stats.t.sf(abs(pr)*np.sqrt((ne-2)/(1-pr**2)),ne-2) if ne>2 else None)])
    leave=[]
    for yr in years:
        k=years!=yr
        b=stats.linregress(x[k],y[k])
        leave.append(dict(removed=yr,n=k.sum(),r=b.rvalue,slope=b.slope,p_raw=b.pvalue,delta_r=b.rvalue-pr,delta_slope=b.slope-r.params[1]))
    m.save('leave_one_out',leave)
    print(diag[diag.cook_flag|diag.leverage_flag].round(4).to_string(index=False))
    print(pd.DataFrame(leave).agg(['min','max']))
    print(ac.round(3))
if __name__=='__main__':
    main()
