"""Construct local-hour NDJFM normals and peak-relative Taipei observations."""
import csv
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import numpy as np

P,R=Path('data/processed'),Path('results')
H=timedelta(hours=1)
LST=timezone(8*H)
TAU=np.arange(-168,169,6)
TYPES=['Southward','Eastward','Stationary','Omission']
KEYS=['temperature','temperature_anomaly','delta_t24','delta_t24_anomaly']
TIMING=['pre_only','post_inclusive','no_onset']


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f)


def save(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def normal():
    daily=defaultdict(lambda: np.full(24,np.nan))
    prev=datetime(1979,1,1,tzinfo=LST)
    for i,r in enumerate(read(P/'taipei_hourly_temperature.csv'),1):
        d=datetime.fromisoformat(r['datetime_lst'])
        assert d==prev+H and d.isoformat()==(prev+H).isoformat()
        prev=d
        if r['is_reference_period']=='True':
            assert d.month in [11,12,1,2,3] and 1979<=int(r['winter_year'])<=2020
            if r['is_missing']=='False':
                daily[d.date()][d.hour]=float(r['temperature'])
    assert i==376944 and len(daily)==6353
    centers=defaultdict(list)
    for d in daily:
        centers[d.month,d.day].append(d)
    rows,clim=[],{}
    for md,dates in centers.items():
        fields={}
        for w in (15,31):
            pool=[daily[d+timedelta(days=j)] for d in dates for j in range(-(w//2),w//2+1)
                  if d+timedelta(days=j) in daily]
            fields[f'n_{w}']=np.isfinite(pool).sum(0)
            fields[f'climatology_{w}']=np.nanmean(pool,axis=0)
        for h in range(24):
            row=dict(month=md[0],day=md[1],local_hour=h,centers=len(dates),
                     **{k:v[h] for k,v in fields.items()})
            rows.append(row)
            clim[md+(h,)]=row
    save(P/'taipei_temperature_climatology.csv',rows)
    return daily,clim


def main():
    daily,clim=normal()
    six={}
    for r in read(P/'taipei_6hourly_temperature.csv'):
        u=datetime.fromisoformat(r['datetime_utc'])
        assert u.hour in [0,6,12,18] and u.astimezone(LST).isoformat()==r['datetime_lst']
        assert u not in six
        six[u]=r
    assert len(six)==62824
    def observation(u):
        t=u.astimezone(LST)
        v=float(six[u]['temperature'])
        assert daily[t.date()][t.hour]==v and np.isfinite(v)
        c=clim[t.month,t.day,t.hour]
        return v,c['climatology_15'],c['climatology_31']

    align={r['event_id']:r for r in read(R/'stage6_alignment.csv')}
    tracks={r['high_id']:r for r in read(P/'mongolian_high_track_duration.csv')}
    matches={r['high_id']:r for r in read(P/'high_cold_surge_matching.csv')}
    lags=defaultdict(list)
    for r in read(P/'high_cold_surge_pairs.csv'):
        lags[r['high_id']].append(int(r['lag']))
    assert len(align)==len(tracks)==len(matches)==269
    rows=[]
    for r in sorted(read(P/'mongolian_high_events.csv'),key=lambda x:x['day0_utc']):
        hid=r['event_id']
        t,a,b=tracks[hid],align[hid],matches[hid]
        assert all(t[k]==b[k]==r[k] for k in ('day0_utc','day0_taipei','track_type','winter_year'))
        assert a['valid_6h_points']=='57' and a['day0_utc']==r['day0_utc']
        assert int(b['cold_surge_occurred'])==bool(lags[hid])
        assert int(b['post_peak_match'])==any(j>=0 for j in lags[hid])
        group=TIMING[1 if b['post_peak_match']=='1' else 0 if lags[hid] else 2]
        peak=datetime.fromisoformat(r['day0_utc'])
        for k in TAU.tolist():
            u=peak+k*H
            d=u.astimezone(LST)
            v,c,c31=observation(u)
            old,base,_=observation(u-24*H)
            before=k<int(t['first_relative_hour'])
            after=k>int(t['last_relative_hour'])
            rows.append(dict(high_id=hid,winter_year=r['winter_year'],track_type=r['track_type'],
                cold_surge_occurred=b['cold_surge_occurred'],onset_group=group,relative_hour=k,relative_day=k/24,
                datetime_utc=u.isoformat(),datetime_taipei=d.isoformat(),local_hour=d.hour,
                station_id=six[u]['station_id'],source_file=six[u]['source_file'],
                temperature=v,climatology=c,temperature_anomaly=v-c,climatology_31=c31,anomaly_31=v-c31,
                delta_t24=round(v-old,1),delta_t24_anomaly=(v-c)-(old-base),
                within_actual_track=int(not before and not after),before_track_start=int(before),
                after_track_end=int(after),track_quality=t['quality_flag']))
    assert len(rows)==15333
    save(P/'high_relative_temperature_anomaly.csv',rows)
    print(len(rows),Counter(r['track_type'] for r in rows if r['relative_hour']==0))


if __name__=='__main__':
    main()
