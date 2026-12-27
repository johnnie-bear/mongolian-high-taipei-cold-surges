"""Stage 10: one record per high. Missing inputs never become zero."""
from collections import defaultdict
from datetime import datetime,timedelta
from decimal import Decimal
from importlib import import_module
import numpy as np

a=import_module('09_temperature_anomaly')
P,R,read,save,types=a.P,a.R,a.read,a.save,a.TYPES
groups=['All']+types
primary='D_A_anomaly'
metrics=['D_'+m+'_'+v for m in 'ABC' for v in ('raw','anomaly')]+['alternative_raw','alternative_anomaly','D_A_anomaly_31']
path=P/'high_cooling_metrics.csv'
bg=list(range(-120,-72,6))
post=list(range(0,48,6))
alt=list(range(-72,-24,6))
focus=list(range(-48,121,6))


def output(name):
    return R/('stage10_'+name+'.csv')


def subset(rows,g):
    return [r for r in rows if g=='All' or r['track_type']==g]


def values(rows,k):
    return np.array([float(r[k] or 'nan') for r in rows])


def classify(x):
    if not np.isfinite(x):
        return None,None
    return int(x>0),('Cooling' if x>0 else 'Warming' if x<0 else 'No change')


def event(h,points):
    row={k:h[k] for k in ('high_id','winter_year','period','track_type','wind_code','day0_utc',
         'day0_taipei','cold_surge_occurred','matched_cold_surge_count','matched_onset_dates','matched_lags','onset_group')}
    def series(key,window):
        return np.array([float(points[i][key] or 'nan') for i in window])
    def valid(window):
        return int(np.isfinite([series(k,window) for k in ('temperature','temperature_anomaly')]).all(0).sum())
    row.update(background_valid_n=valid(bg),postpeak_valid_n=valid(post),focus_valid_n=valid(focus),
               alternative_valid_n=valid(alt),fixed24_valid_n=valid([-12,12]))
    flags=[k for k,n in [('background',8),('postpeak',8),('focus',29),('alternative',8),('fixed24',2)]
           if row[k+'_valid_n']!=n]
    for key,tag,label in [('temperature','raw','temperature'),('temperature_anomaly','anomaly','anomaly')]:
        x,y,z=map(lambda window:series(key,window),[bg,post,focus])
        d=x.mean()-y.mean()
        if tag=='raw' and np.isfinite(d):
            units=[Decimal(points[i][key])*10 for i in bg+post]
            assert all(v==int(v) for v in units)
            exact=int(sum(units[:8])-sum(units[8:]))/80
            assert abs(d-exact)<1e-11 and (abs(d)<1e-11 or np.sign(d)==np.sign(exact))
            d=exact
        if abs(d)<1e-11:
            d=0.
        row['background_'+label]=x.mean()
        row['postpeak_'+label]=y.mean()
        row['D_A_'+tag]=d
        row['D_B_'+tag]=x.mean()-z.min()
        row['D_C_'+tag]=float(points[-12][key] or 'nan')-float(points[12][key] or 'nan')
        row['alternative_'+tag]=series(key,alt).mean()-y.mean()
        times=[i for i,v in zip(focus,z) if abs(v-z.min())<1e-11]
        row['minimum_'+label]=z.min()
        row['minimum_'+label+'_relative_hour']=times[0] if times else None
        row['minimum_'+label+'_hours']='|'.join(map(str,times))
        row['cooling_occurred_'+tag],row['state_'+tag]=classify(d)
    row['D_A_anomaly_31']=series('anomaly_31',bg).mean()-series('anomaly_31',post).mean()
    for j in [1,2,3,5]:
        row[f'cooling_ge_{j}']=int(row['D_A_raw']>=j) if row['state_raw'] else None
    if not np.isfinite(row['D_A_anomaly_31']):
        flags.append('climatology31')
    row['quality_flag']='|'.join(flags) or 'ok'
    return row


def main():
    highs={r['event_id']:r for r in read(P/'mongolian_high_events.csv')}
    chars={r['high_id']:r for r in read(P/'high_temperature_characteristics.csv')}
    clim={(int(r['month']),int(r['day']),int(r['local_hour'])):r for r in read(P/'taipei_temperature_climatology.csv')}
    hourly=defaultdict(dict)
    for r in read(P/'high_relative_temperature_anomaly.csv'):
        k,i=r['high_id'],int(r['relative_hour'])
        assert i not in hourly[k]
        d=datetime.fromisoformat(r['datetime_taipei'])
        u=datetime.fromisoformat(highs[k]['day0_utc'])+timedelta(hours=i)
        assert u.astimezone(a.LST).isoformat()==r['datetime_taipei'] and u.isoformat()==r['datetime_utc']
        c=clim[d.month,d.day,d.hour]
        for key,w in [('temperature_anomaly',15),('anomaly_31',31)]:
            if np.isfinite(float(r['temperature'] or 'nan')) and np.isfinite(float(r[key] or 'nan')):
                assert abs(float(r['temperature'])-float(c[f'climatology_{w}'])-float(r[key]))<1e-10
        hourly[k][i]=r
    assert set(hourly)==set(highs)==set(chars) and len(chars)==269
    rows,diagnosis=[],[]
    for h in read(P/'high_cold_surge_matching.csv'):
        k=h['high_id']
        assert all(highs[k][j]==h[j] for j in ['winter_year','track_type','day0_taipei','day0_utc'])
        p=hourly[k]
        assert sorted(p)==list(a.TAU)
        assert all(r['track_type']==h['track_type'] and r['cold_surge_occurred']==h['cold_surge_occurred'] for r in p.values())
        h['onset_group']=chars[k]['onset_group']
        r=event(h,p)
        for tag,col in [('raw','cooling_temperature'),('anomaly','cooling_temperature_anomaly')]:
            if np.isfinite(r['D_B_'+tag]):
                assert abs(r['D_B_'+tag]-float(chars[k][col]))<1e-10
        rows.append(r)
        if r['cooling_occurred_raw']==0 and h['cold_surge_occurred']=='1':
            diag=dict(r)
            for name,window in [('pre24',range(-24,0,6)),('first24',post[:4]),('second24',post[4:])]:
                diag[name]=np.mean([float(p[i]['temperature']) for i in window])
            diag['second_minus_first']=diag['second24']-diag['first24']
            diagnosis.append(diag)
    assert len(rows)==len({r['high_id'] for r in rows})==269
    save(path,rows)
    save(output('onset_without_cooling'),diagnosis)
    print('Events, matched without cooling:',len(rows),len(diagnosis))


if __name__=='__main__':
    main()
