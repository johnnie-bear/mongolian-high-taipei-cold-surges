from importlib import import_module
import numpy as np
import pandas as pd
from scipy import stats
m=import_module('12i_background_temperature')
h=pd.read_csv(m.path,float_precision='round_trip')
y=h[m.target].to_numpy()
late=(h.period=='Late').to_numpy(int)

from statsmodels.stats.proportion import proportion_confint
b=import_module('12b_interdecadal_comparison')
groupvars=[m.primary[0],m.primary[2],m.primary[1],'D_A_anomaly']

def summarize(v):
    return dict(**b.summary(v),q25=np.quantile(v,.25),q75=np.quantile(v,.75))

def weights():
    rng=np.random.default_rng(42)
    arrays=[]
    for years in [np.arange(1979,2002),np.arange(2002,2021)]:
        ids=rng.choice(years,(10000,len(years)))
        counts=np.stack([(ids==i).sum(1) for i in years],axis=1)
        assert np.all(counts.sum(1)==len(years))
        arrays.append(counts)
    return np.hstack(arrays)

def boot(w,mask,values):
    block=(np.arange(1979,2021)[:,None]==h.winter_year.to_numpy()[mask]).astype(float)
    den=w@block.sum(1)
    assert den.min()>0
    return (w@(block@values[mask]))/den[:,None]

def compare(w,keys,flag,labels,kind):
    v=h[keys].to_numpy(float)
    samples=[boot(w,flag==j,v) for j in [0,1]]
    observed=[v[flag==j].mean(0) for j in [0,1]]
    out=[]
    for label,vals,est in zip(labels,samples+[samples[1]-samples[0]],observed+[observed[1]-observed[0]]):
        l,u=np.percentile(vals,[2.5,97.5],axis=0)
        for i,key in enumerate(keys):
            out.append(dict(analysis=kind,variable=key,contrast=label,estimate=est[i],lower=l[i],upper=u[i],
                 contains_zero=l[i]<=0<=u[i],valid=np.isfinite(vals[:,i]).sum(),seed=42,reps=len(vals)))
    return pd.DataFrame(out)

def test(keys,flag,bootrows,kind):
    rows=[]
    for key in keys:
        a,c=[h.loc[flag==j,key] for j in [0,1]]
        res=b.welch(a,c)
        res.pop('relative_pct')
        if kind=='period':
            family='primary' if key in m.primary else 'secondary'
        else:
            family='onset'
            for src,dst in [('early','without'),('late','with')]:
                for suffix in ['_n','_mean']:
                    res[dst+suffix]=res.pop(src+suffix)
        z=bootrows[bootrows.variable==key].iloc[-1]
        rows.append(dict(variable=key,family=family,**res,welch_zero=res['lower']<=0<=res['upper'],
                bootstrap_lower=z.lower,bootstrap_upper=z.upper,bootstrap_zero=z.contains_zero))
    return b.m.adjust(rows)

def composites(w):
    q=m.points()
    rows,diffs=[],[]
    for key in ['temperature','temperature_anomaly','delta_t24']:
        mat=q.pivot(index='high_id',columns='relative_hour',values=key).loc[h.high_id,m.hours].to_numpy()
        assert np.isfinite(mat).all()
        means,samples=[],[]
        for j,p in enumerate(m.periods):
            v=mat[late==j]
            s=boot(w,late==j,mat)
            l,u=np.percentile(s,[2.5,97.5],axis=0)
            means.append(v.mean(0))
            samples.append(s)
            for i,t in enumerate(m.hours):
                a=v[:,i]
                rows.append(dict(variable=key,period=p,relative_hour=t,relative_day=t/24,n=len(a),
                    mean=a.mean(),median=np.median(a),sd=a.std(ddof=1),se=stats.sem(a),
                    lower=l[i],upper=u[i],valid=len(s)))
        diff=samples[1]-samples[0]
        l,u=np.percentile(diff,[2.5,97.5],axis=0)
        for i,t in enumerate(m.hours):
            diffs.append(dict(variable=key,relative_hour=t,relative_day=t/24,difference=means[1][i]-means[0][i],
                lower=l[i],upper=u[i],valid=len(diff),contains_zero=l[i]<=0<=u[i]))
    m.save('composite',rows)
    m.save('composite_difference',diffs)

def main():
    w=weights()
    desc,rates,months=[],[],[]
    for label,sub in [('Early',h[late==0]),('Late',h[late==1]),('All',h)]:
        for k in m.metrics:
            desc.append(dict(group=label,variable=k,**summarize(sub[k])))
        for k in m.rates:
            count=sub[k].sum()
            l,u=proportion_confint(count,len(sub),method='wilson')
            rates.append(dict(group=label,variable=k,n=len(sub),events=count,percentage=100*count/len(sub),
                wilson_lower=100*l,wilson_upper=100*u))
        for clock in ['utc_month','local_month']:
            for month in [12,1,2,3]:
                z=sub[sub[clock]==month]
                months.append(dict(period=label,clock=clock,month=month,n=len(z),percentage=100*len(z)/len(sub),
                   background=z.background_temperature.mean(),anomaly=z.background_anomaly.mean(),
                   climatology=z.background_climatology.mean(),matched=z[m.target].sum(),matched_pct=100*z[m.target].mean()))
    for j,label in enumerate(['Without','With']):
        for k in groupvars:
            desc.append(dict(group=label,variable=k,**summarize(h.loc[y==j,k])))
    m.save('temperature_summary',desc)
    m.save('rates',rates)
    m.save('monthly_distribution',months)
    # Symmetric decomposition of the fixed-climate term by original UTC month.
    mix=[]
    for k in m.climate:
        for month in [12,1,2]:
            shares,means=[],[]
            for period in m.periods:
                sub=h[h.period==period]
                g=sub[sub.utc_month==month]
                shares.append(len(g)/len(sub))
                means.append(g[k].mean())
            mix.append(dict(variable=k,utc_month=month,early_share=shares[0],late_share=shares[1],
                early_mean=means[0],late_mean=means[1],between_month=(shares[1]-shares[0])*np.mean(means),
                within_month=(means[1]-means[0])*np.mean(shares)))
    m.save('calendar_mix',mix)
    m.save('background_overlap',h.groupby(['period',m.target]).background_surge.agg(['size','sum','mean']).reset_index())
    bp=compare(w,m.metrics+m.rates,late,['Early','Late','Late-Early'],'period')
    bg=compare(w,groupvars,y,['Without','With','With-Without'],'onset')
    m.save('bootstrap_ci',pd.concat([bp,bg]))
    period=test(m.primary+m.secondary,late,bp,'period')
    onset=test(groupvars,y,bg,'onset')
    m.save('interdecadal_comparison',period)
    m.save('cold_surge_background',onset)
    for table in [period,onset]:
        print(table.round(5).to_string(index=False))
    dec=[]
    for k in m.metrics+m.rates:
        a,c=h.groupby('period')[k].mean()
        dec.append(dict(variable=k,early=a,late=c,difference=c-a))
    delta=pd.DataFrame(dec).set_index('variable')
    for part in ['background','postpeak']:
        m.close(delta.loc[part+'_temperature'],delta.loc[part+'_anomaly']+delta.loc[part+'_climatology'])
    for tag,k in [('raw','temperature'),('anomaly','anomaly')]:
        m.close(delta.loc['D_A_'+tag],delta.loc['background_'+k]-delta.loc['postpeak_'+k])
    m.save('climatology_decomposition',delta.reset_index())
    # Preserve the Stage 12 probability contrast and its original Holm family.
    ref=pd.read_csv(m.R/'stage12_conditional_probability.csv').query("track=='Southward' and event=='cold_surge'").iloc[0]
    tab=period[['variable','family','early_mean','late_mean','difference','lower','upper','p_raw','p_holm','reject']].copy()
    tab['unit']='degC'
    tab['method']='Welch'
    tab.loc[len(tab)]=[m.target,'stage12_southward',100*ref.early_p,100*ref.late_p,ref.difference_pp,
                        ref.lower_pp,ref.upper_pp,ref.p_raw,ref.p_holm,ref.reject,'percent / pp','z / Newcombe']
    m.save('main_table',tab)
    composites(w)

if __name__=='__main__':
    main()
