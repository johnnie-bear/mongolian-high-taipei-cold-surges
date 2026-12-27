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

from statsmodels.stats.proportion import proportion_confint,confint_proportions_2indep,proportions_ztest
b=import_module('12b_interdecadal_comparison')
events={'cooling':'cooling_occurred_raw','cold_surge':'cold_surge_occurred'}

def main():
    rows,desc,change=[],[],[]
    h=m.highs()
    for track in m.tracks:
        g=h[h.track_type==track]
        a,l=[g[g.period==v] for v in m.periods]
        for name,key in events.items():
            n,k=len(a),len(l)
            u,v=a[key].sum(),l[key].sum()
            p,q=u/n,v/k
            pool=(u+v)/(n+k)
            se=np.sqrt(pool*(1-pool)*(1/n+1/k))
            z=(q-p)/se
            prob=2*stats.norm.sf(abs(z))
            np.testing.assert_allclose([z,prob],proportions_ztest([v,u],[k,n]))
            table=np.array([[v,k-v],[u,n-u]])
            expected=stats.contingency.expected_freq(table).min()
            exact=stats.fisher_exact(table).pvalue
            small=expected<5 or table.min()<5
            ll,lu=proportion_confint(v,k,method='wilson')
            el,eu=proportion_confint(u,n,method='wilson')
            low,high=confint_proportions_2indep(v,k,u,n,method='newcomb')
            rr=q/p if p else np.nan
            width=1.96*np.sqrt(1/u-1/n+1/v-1/k) if u*v else np.nan
            rows.append(dict(track=track,event=name,family='primary' if track=='Southward' else 'exploratory',
               early_n=n,early_events=u,early_p=p,early_lower=el,early_upper=eu,
               late_n=k,late_events=v,late_p=q,late_lower=ll,late_upper=lu,
               difference_pp=100*(q-p),lower_pp=100*low,upper_pp=100*high,rr=rr,
               rr_lower=rr*np.exp(-width),rr_upper=rr*np.exp(width),min_expected=expected,min_observed=table.min(),
               pool=pool,se=se,z=z,z_p=prob,fisher_p=exact,method='Fisher' if small else 'z',p_raw=exact if small else prob))
        if track=='Southward':
            for key in ['D_A_anomaly','D_A_raw']:
                for period,sub in zip(m.periods,[a,l]):
                    desc.append(dict(variable=key,period=period,**b.summary(sub[key])))
                change.append(dict(variable=key,**b.welch(a[key],l[key])))
    t=m.adjust(rows)
    for key in ['z','fisher']:
        t[key+'_holm']=m.adjust(rows,key+'_p').p_holm
    m.save('conditional_probability',t)
    m.save('southward_cooling_summary',desc)
    m.save('southward_cooling_change',change)
    print(t[['track','event','early_events','early_n','late_events','late_n','difference_pp','rr','method','p_raw','p_holm','z_holm']].round(5).to_string(index=False))
    print(pd.DataFrame(change).round(5).to_string(index=False))

if __name__=='__main__':
    main()
