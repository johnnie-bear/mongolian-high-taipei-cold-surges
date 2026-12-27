"""Stage 12: fixed DJF calendar, separate high, onset and covered-day units."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

P,R=Path('data/processed'),Path('results')
annual=P/'annual_winter_statistics.csv'
tracks=['Southward','Eastward','Stationary','Omission']
periods=['Early','Late']
X,Y='n_southward','n_independent_cold_surges'
primary=[X,'n_southward_cooling','n_cooling_highs',Y]
families={'primary':primary,'other_highs':['n_high_total','n_eastward','n_stationary','n_omission',
          'n_highs_with_cold_surge','n_southward_with_cold_surge','n_non_southward_cooling'],
          'climate':['n_unique_cold_surge_days','n_extreme_low_days','mean_djf_tmin','minimum_djf_tmin'],
          'surge_features':['mean_cold_surge_duration','mean_cold_surge_coldness','mean_cold_surge_intensity']}
def data(name):
    return pd.read_csv(P/(name+'.csv'))
def load(name):
    return pd.read_csv(R/('stage12_'+name+'.csv'))
def save(name,rows):
    pd.DataFrame(rows).to_csv(R/('stage12_'+name+'.csv'),index=False)
def adjust(rows,key='p_raw',out='p_holm'):
    d=pd.DataFrame(rows)
    d[out]=d.groupby('family')[key].transform(lambda p:multipletests(p,method='holm')[1])
    d['reject']=d[out]<.05
    return d

def highs():
    h=data('high_event_occurrence')
    assert len(h)==h.high_id.nunique()==269
    for src,cols in [('mongolian_high_events',['day0_utc']),('high_cooling_metrics',['D_A_raw','D_A_anomaly']),
                     ('high_cold_surge_matching',['cold_surge_occurred','matched_cold_surge_count'])]:
        s=data(src).rename(columns={'event_id':'high_id'})
        k=['track_type','winter_year']+cols
        pd.testing.assert_frame_equal(h.set_index('high_id')[k].sort_index(),s.set_index('high_id')[k].sort_index())
    assert (h.cooling_occurred_raw==(h.D_A_raw>0)).all()
    assert (h.cold_surge_occurred==(h.matched_cold_surge_count>0)).all()
    assert (h.period==np.where(h.winter_year<2002,'Early','Late')).all()
    return h

def main():
    h=highs()
    c=data('cold_surges_modified_rule_b')
    assert c.event_id.is_unique and len(c)==221
    covered=set()
    for e in c.itertuples():
        dates=pd.date_range(e.onset_date,e.retreat_date)
        assert len(dates)==e.duration_days
        covered.update(dates)
    t=data('taipei_daily_tmin').set_index('date').tmin
    flags=data('cold_surge_daily_flags_modified_rule_b').set_index('date')
    assert t.index.is_unique and flags.index.is_unique
    np.testing.assert_allclose(t,flags.tmin.reindex(t.index),equal_nan=True)
    out=[]
    for y in range(1979,2021):
        days=pd.date_range(f'{y}-12-01',f'{y+1}-03-01',inclusive='left')
        a,b=days[0].date().isoformat(),days[-1].date().isoformat()
        temp=t.loc[a:b]
        assert list(temp.index)==list(days.strftime('%Y-%m-%d')) and temp.notna().all()
        sub=c[c.onset_date.between(a,b)]
        assert sub.is_djf_onset.all() and sub.winter_year.eq(y).all()
        count=len(covered.intersection(days))
        assert flags.loc[a:b].modified_ids.notna().sum()==count
        g=h[h.winter_year==y]
        row=dict(winter_year=y,period=periods[int(y>=2002)],winter_start=a,winter_end=b,
          total_djf_days=len(days),valid_djf_days=temp.count(),missing_djf_days=temp.isna().sum(),
          n_independent_cold_surges=len(sub),n_unique_cold_surge_days=count,cold_surge_day_fraction=count/temp.count(),
          mean_cold_surge_duration=sub.duration_days.mean(),mean_cold_surge_coldness=sub.coldness.mean(),
          mean_cold_surge_intensity=sub.intensity.mean(),minimum_cold_surge_temperature=sub.coldness.min(),
          mean_djf_tmin=temp.mean(),minimum_djf_tmin=temp.min(),n_extreme_low_days=(temp<11.5).sum(),
          extreme_low_day_fraction=(temp<11.5).mean())
        for track in ['All']+tracks:
            k=track.lower()
            u=g if k=='all' else g[g.track_type==track]
            row['n_high_total' if k=='all' else 'n_'+k]=len(u)
            row['n_cooling_highs' if k=='all' else f'n_{k}_cooling']=u.cooling_occurred_raw.sum()
            row['n_highs_with_cold_surge' if k=='all' else f'n_{k}_with_cold_surge']=u.cold_surge_occurred.sum()
            row['cooling_rate_'+k]=u.cooling_occurred_raw.mean()
            row['cold_surge_rate_'+k]=u.cold_surge_occurred.mean()
            for v in ['raw','anomaly']:
                row[f'mean_cooling_{v}_{k}']=u['D_A_'+v].mean()
        row['n_non_southward_cooling']=row['n_cooling_highs']-row['n_southward_cooling']
        out.append(row)
    d=pd.DataFrame(out)
    assert d.period.value_counts().tolist()==[23,19] and d.winter_year.is_unique
    cols=['n_'+k.lower() for k in tracks]
    np.testing.assert_array_equal(d.groupby('period')[cols+['n_high_total']].sum(),[[48,18,60,23,149],[67,9,23,21,120]])
    for suffix,key,ref in [('_cooling','n_cooling_highs',[101,15,47,37,200]),
                           ('_with_cold_surge','n_highs_with_cold_surge',[48,10,36,17,111])]:
        np.testing.assert_array_equal(d[[k+suffix for k in cols]+[key]].sum(),ref)
    check=[Y,'n_unique_cold_surge_days','valid_djf_days','n_extreme_low_days']
    np.testing.assert_array_equal(d[check].sum(),[179,1047,3791,534])
    prior=pd.read_csv(R/'stage7_modified_rule_b_annual_counts.csv').query("season=='DJF' and rule=='Modified Rule B'").sort_values('winter_year')
    np.testing.assert_array_equal(d[['winter_year']+check[:3]],prior[['winter_year','events','unique_days','valid_days']])
    for k in cols:
        for stem in ['cooling_rate','cold_surge_rate','mean_cooling_raw','mean_cooling_anomaly']:
            assert d[stem+k[1:]].isna().equals(d[k]==0)
    print(d.groupby('period')[cols+check+primary[1:3]].sum().T)
    d.to_csv(annual,index=False)

if __name__=='__main__':
    main()
