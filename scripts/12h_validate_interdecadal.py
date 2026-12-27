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

from pathlib import Path
from hashlib import sha256
from PIL import Image
close=np.testing.assert_allclose

def previous(h):
    for stage in range(7,12):
        for line in (m.R/f'stage{stage}_sha256.txt').read_text().splitlines():
            digest,file=line.split(maxsplit=1)
            assert sha256(Path(file).read_bytes()).hexdigest()==digest,file
    stage8=pd.read_csv(m.R/'stage8_matching_summary.csv').query("sample=='available' and method=='A'").set_index('track_type')
    stage9=pd.read_csv(m.R/'stage9_cooling_summary.csv').query("variable=='background_temperature'").set_index('track_type')
    stage10=pd.read_csv(m.R/'stage10_main_table.csv').set_index('track_type')
    stage11=pd.read_csv(m.R/'stage11_integrated_summary.csv').set_index('track_type')
    metrics=m.data('high_cooling_metrics')
    for k,g in h.groupby('track_type'):
        n,c,s=len(g),g.cooling_occurred_raw.sum(),g.cold_surge_occurred.sum()
        close([s,n],stage8.loc[k,['numerator','denominator']].to_numpy(float))
        close([n,metrics[metrics.track_type==k].background_temperature.mean()],stage9.loc[k,['n','mean']].to_numpy(float))
        close([n,c,s],stage10.loc[k,['total','raw_cooling','cold_surge_occurred']].to_numpy(float))
        close([n,c,s,g.D_A_anomaly.mean()],stage11.loc[k,['n','cooling','cold_surge','mean_D_A_anomaly']].to_numpy(float))
    print('Previous manifests and track summaries verified')

def resampling(h):
    rng=np.random.default_rng(42)
    keys=sum(m.families.values(),[])
    both=[]
    for j in [0,1]:
        ids=years[late==j]
        draws=rng.choice(ids,(10000,len(ids)))
        sub=d.set_index('winter_year')
        ans={(k,'Annual'):np.nanmean(sub[k].to_numpy()[draws-1979],axis=1) for k in keys}
        blocks={i:np.where(h.winter_year==i)[0] for i in ids}
        track=pd.Categorical(h.track_type,categories=m.tracks).codes
        cols=['cooling_occurred_raw','cold_surge_occurred','D_A_raw','D_A_anomaly']
        values=h[cols].to_numpy()
        estimates=[]
        for draw in draws:
            ii=np.concatenate([blocks[i] for i in draw])
            g=track[ii]
            den=np.bincount(g,minlength=4)
            v=values[ii]
            with np.errstate(invalid='ignore'):
                estimates.append(np.r_[100*np.bincount(g,v[:,0],4)/den,100*np.bincount(g,v[:,1],4)/den,v[g==0,2:].mean(0)])
        for i,c in enumerate(np.array(estimates).T):
            k=('cooling','cold_surge')[i//4] if i<8 else cols[i-6]
            ans[k,m.tracks[i%4] if i<8 else 'Southward']=c
        both.append(ans)
    boot=m.load('bootstrap_ci')
    assert len(boot)==3*len(both[0])
    for row in boot.itertuples():
        a,b=[ans[row.variable,row.track] for ans in both]
        v={'Early':a,'Late':b,'Late-Early':b-a}[row.contrast]
        assert row.valid==np.isfinite(v).sum()
        close(np.nanpercentile(v,[2.5,97.5]),[row.lower,row.upper],rtol=0,atol=1e-10)
    print('Independent direct resampling verified',len(boot),'intervals')

def main():
    h=m.highs()
    previous(h)
    assert np.array_equal(years,np.arange(1979,2021)) and late.sum()==19
    assert d.valid_djf_days.sum()==3791 and not d.missing_djf_days.any()
    assert d.n_high_total.sum()==269 and d.n_cooling_highs.sum()==200 and d.n_highs_with_cold_surge.sum()==111
    assert y.sum()==179 and d.n_extreme_low_days.sum()==534 and d.n_unique_cold_surge_days.sum()==1047
    assert d.loc[y==0,'winter_year'].tolist()==[2018]
    assert d.loc[y==0,m.families['surge_features']+['minimum_cold_surge_temperature']].isna().all().all()
    assert d.loc[x==0,'winter_year'].tolist()==[1981]
    c=m.data('cold_surges_modified_rule_b')
    assert c.is_djf_onset.sum()==179
    for i,year in enumerate(years):
        days=d.iloc[i]
        hits=c[c.onset_date.between(days.winter_start,days.winter_end)]
        assert len(hits)==y[i] and hits.event_id.is_unique
        assert len(h[h.winter_year==year])==days.n_high_total
    a,b=x-x.mean(),y-y.mean()
    slope=(a@b)/(a@a)
    intercept=y.mean()-slope*x.mean()
    res=y-intercept-slope*x
    se=np.sqrt(res@res/(len(a)-2)/(a@a))
    fit=m.load('linear_regression').iloc[0]
    r=m.load('pearson_correlation').iloc[0]
    close([slope,intercept,se,res@res,slope/se,r.r**2,r.p_raw,r.t**2],
          [fit.slope,fit.intercept,fit.slope_se,fit.sse,fit.t,fit.r2,fit.p_raw,fit.F])
    close(res,m.load('regression_diagnostics').residual,atol=1e-11)
    close(m.load('detrended_series').groupby('variable').residual.mean(),0,atol=1e-10)
    for name in ['welch_ttest','conditional_probability','pearson_correlation','detrended_correlation']:
        for _,g in m.load(name).groupby('family'):
            g=g.sort_values('p_raw')
            close(np.minimum(1,np.maximum.accumulate(g.p_raw.to_numpy()*np.arange(len(g),0,-1))),g.p_holm,atol=1e-14)
    for row in m.load('count_regression').query("family=='winter'").itertuples():
        v=d[row.variable]
        close(v[late==1].mean()/v[late==0].mean(),row.irr)
    resampling(h)
    figs=list(Path('figures/stage12').glob('*.png'))
    assert len(figs)==11
    for f in figs:
        with Image.open(f) as image:
            assert min(image.info['dpi'])>=300
            image.verify()
        assert f.with_suffix('.pdf').read_bytes().startswith(b'%PDF')
    m.save('table_A',m.load('welch_ttest'))
    raw=m.load('pearson_correlation')
    partial=m.load('detrended_correlation')[['x','y','r','p_raw','df']].rename(
        columns={'r':'detrended_r','p_raw':'partial_p','df':'partial_df'})
    m.save('table_B',raw.merge(partial,on=['x','y'],validate='1:1'))
    cond=m.load('conditional_probability')
    table=pd.concat([cond[cond.event==event].set_index('track')[['early_n','late_n','early_p','late_p',
          'difference_pp','method','p_holm']].add_prefix(event+'_') for event in ['cooling','cold_surge']],axis=1)
    m.save('table_C',table.reset_index())
    print('Stage 12 checks passed')

if __name__=='__main__':
    main()
