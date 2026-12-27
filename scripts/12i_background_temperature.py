"""Southward-only checks against locked Stage 7–12 data and daily windows."""
from pathlib import Path
import numpy as np
import pandas as pd

P,R=Path('data/processed'),Path('results')
path=P/'southward_background_temperature.csv'
periods=['Early','Late']
primary=['background_temperature','postpeak_temperature','background_anomaly','postpeak_anomaly']
secondary=['D_A_raw','D_A_anomaly','minimum_temperature','minimum_anomaly','minimum_daily_tmin']
climate=['background_climatology','postpeak_climatology']
metrics=primary+climate+secondary+['extreme_low_days']
target='cold_surge_occurred'
rates=['cooling_occurred_raw',target,'any_extreme_low']
hours=np.arange(-168,169,6)

def read(name):
    return pd.read_csv(P/(name+'.csv'),float_precision='round_trip')

def save(name,rows):
    pd.DataFrame(rows).to_csv(R/f'stage12s_{name}.csv',index=False)

def load(name):
    return pd.read_csv(R/f'stage12s_{name}.csv',float_precision='round_trip')

def close(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-10)

def points():
    q=read('high_relative_temperature_anomaly').query("track_type=='Southward'").copy()
    q['local']=pd.to_datetime(q.datetime_taipei)
    q['date']=q.local.dt.strftime('%Y-%m-%d')
    return q.sort_values(['high_id','relative_hour'])

def main():
    h=read('high_cooling_metrics').query("track_type=='Southward'").copy()
    orig=read('mongolian_high_events').rename(columns={'event_id':'high_id'})
    match=read('high_cold_surge_matching')
    keys=['high_id','track_type','winter_year','day0_utc','day0_taipei']
    h=h.merge(orig[keys],on=keys,validate='1:1')
    keys+=['period',target,'matched_cold_surge_count']
    h=h.merge(match[keys+['window_start','window_end','matched_event_ids']],on=keys,validate='1:1')
    assert h.high_id.nunique()==len(h)==115
    assert h.groupby('period').size().tolist()==[48,67] and h.groupby('period')[target].sum().tolist()==[24,24]
    annual=read('annual_winter_statistics')
    assert annual.winter_year.tolist()==list(range(1979,2021))
    close(h.groupby('winter_year').size().reindex(annual.winter_year,fill_value=0),annual.n_southward)
    q=points()
    c=read('taipei_temperature_climatology').set_index(['month','day','local_hour'])
    ci=pd.MultiIndex.from_arrays([q.local.dt.month,q.local.dt.day,q.local.dt.hour])
    close(q.climatology,c.climatology_15.reindex(ci))
    close(q.temperature,q.climatology+q.temperature_anomaly)
    dates=read('taipei_daily_tmin').set_index('date').tmin
    flags=read('cold_surge_daily_flags_modified_rule_b').set_index('date').modified_ids
    events=read('cold_surges_modified_rule_b')
    groups=dict(tuple(q.groupby('high_id')))
    rows=[]
    for r in h.itertuples():
        z=groups[r.high_id]
        assert np.array_equal(z.relative_hour,hours) and z.winter_year.eq(r.winter_year).all()
        assert z[target].eq(getattr(r,target)).all()
        peak=pd.Timestamp(r.day0_taipei)
        utc=pd.Timestamp(r.day0_utc)
        assert peak==utc and peak.utcoffset().total_seconds()==28800
        assert (z.local==peak+pd.to_timedelta(hours,unit='h')).all()
        bg=z[z.relative_hour.between(-120,-78)]
        post=z[z.relative_hour.between(0,42)]
        focus=z[z.relative_hour.between(-48,120)]
        assert (len(bg),len(post),len(focus))==(8,8,29)
        for k,col in [('temperature','temperature'),('anomaly','temperature_anomaly')]:
            for label,val in [('background',bg[col].mean()),('postpeak',post[col].mean()),('minimum',focus[col].min())]:
                close(getattr(r,label+'_'+k),val)
        close(bg.temperature.mean()-post.temperature.mean(),r.D_A_raw)
        close(bg.temperature_anomaly.mean()-post.temperature_anomaly.mean(),r.D_A_anomaly)
        ds=(peak+pd.to_timedelta(np.arange(-2,6),unit='D')).strftime('%Y-%m-%d')
        assert (ds[0],ds[-1])==(r.window_start,r.window_end)
        daily=dates.loc[ds]
        assert daily.notna().sum()==8
        low=daily[daily<11.5]
        cold=daily[daily==daily.min()]
        hits=events[events.onset_date.between(ds[0],ds[-1])]
        assert len(hits)==r.matched_cold_surge_count and (len(hits)>0)==bool(getattr(r,target))
        prior=flags.loc[bg.date]
        ids=events.loc[(events.onset_date<=bg.date.max())&(events.retreat_date>=bg.date.min()),'event_id']
        assert bool(len(ids))==prior.notna().any()
        rows.append(dict(high_id=r.high_id,utc_month=utc.month,local_month=peak.month,
              background_climatology=bg.climatology.mean(),postpeak_climatology=post.climatology.mean(),
              minimum_daily_tmin=daily.min(),daily_valid=len(daily),extreme_low_days=len(low),
              any_extreme_low=int(len(low)>0),first_extreme_low_date=low.index[0] if len(low) else None,
              coldest_date=cold.index[0],coldest_dates='|'.join(cold.index),background_surge_points=prior.notna().sum(),
              background_surge_days=prior.dropna().index.nunique(),background_surge_ids='|'.join(ids),
              background_surge=int(len(ids)>0)))
    keep=keys+['wind_code','window_start','window_end','matched_event_ids','background_valid_n','postpeak_valid_n',
               'focus_valid_n','cooling_occurred_raw']+primary+secondary[:-1]
    out=h[keep].merge(pd.DataFrame(rows),on='high_id',validate='1:1')
    out.to_csv(path,index=False)
    print(out.groupby('period')[metrics+rates].mean().T.round(5))
    print(pd.crosstab([out.period,out[target]],out.background_surge))
    print(pd.crosstab([out.period,out.utc_month],out.local_month))

if __name__=='__main__':
    main()
