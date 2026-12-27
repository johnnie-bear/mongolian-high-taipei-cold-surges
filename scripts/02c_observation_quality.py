"""Audit the two CODiS products on their original calendar labels."""
import csv
from collections import Counter
from datetime import date,datetime,timedelta
from importlib import import_module
from pathlib import Path

dl = import_module('02_download_taipei_temperature')
OUT = Path('results')
BASE = dl.RAW


def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def write(name,header,rows):
    with (OUT/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)


def span(start,n):
    return [(start+timedelta(days=i)).isoformat() for i in range(n)]


def product(hourly):
    dl.HOURLY=hourly
    dl.RAW=BASE/'hourly' if hourly else BASE
    dl.audit()
    label='hourly' if hourly else 'daily'
    data={}
    gaps=[]
    logs=(['hourly_download_log'] if hourly else ['download_log','daily_supplement_log'])
    recorded={(r['station'],r['month'],r['sha256']) for log in logs
              for r in read(OUT/(log+'.csv')) if r['status'] in ('matched','downloaded')}
    counts=Counter()
    checks=[]
    for m in dl.MONTHS:
        path=dl.target(m)
        station=dl.station(m)
        vals={}
        raw={}
        if path.exists():
            vals,cols,digest=dl.validate(path,m)
            if (station,m,digest) not in recorded:
                raise ValueError(f'No matching verified SHA-256 for {path}')
            with path.open(encoding='utf-8-sig',newline='') as f:
                rows=list(csv.reader(f))
            if hourly:
                raw={f'{m}-{int(r[0]):02} H{h:02}':r[h] for r in rows[1:-1] for h in range(1,25)}
            else:
                i,j=map(rows[1].index,('ObsTime','T Min'))
                raw={f'{m}-{int(r[i]):02}':r[j] for r in rows[2:]}
            assert raw.keys()==vals.keys()
            counts[station]+=1
        for d in range(1,dl.days(m)+1):
            day=f'{m}-{d:02}'
            assert day not in data
            data[day]=[]
            for h in (range(1,25) if hourly else [None]):
                key=day+(f' H{h:02}' if hourly else '')
                v=vals.get(key)
                data[day].append(v)
                if v is None:
                    gaps.append([station,path.name,day,h,raw.get(key,''),'no_file' if not vals else 'missing_or_invalid'])
                elif not -5<=v<=45:
                    checks.append([station,path.name,day,h,v])
    write(label+'_missing_data','station_id source_file date hour_label original reason',gaps)
    write(label+'_range_flags','station_id source_file date hour_label value',checks)
    print(label,counts,'gaps',len(gaps),'flags',len(checks),'codes',Counter(r[4] for r in gaps))
    return data


def totals(data,months):
    values=[v for m in months for i in range(1,dl.days(m)+1) for v in data[f'{m}-{i:02}']]
    n=sum(v is not None for v in values)
    return [len(values),n,round(100*n/len(values),5)]


def quality():
    daily=product(False)
    hourly=product(True)
    assert len(daily)==len(hourly)==15706
    rows=[]
    for label,data in [('daily',daily),('hourly',hourly)]:
        for year in range(1979,2022):
            rows.append([label,year,*totals(data,[m for m in dl.MONTHS if m.startswith(str(year))])])
        for a,b in [('1979-01','1989-12'),('1992-02','1997-08'),('1979-01','2021-12')]:
            print(label,a,b,totals(data,[m for m in dl.MONTHS if a<=m<=b]))
    write('annual_observation_availability','product year expected valid percent',rows)
    seasons=[]
    for y in range(1979,2021):
        for season,start,end in [('DJF',12,2),('NDJFM',11,3)]:
            months=[m for m in dl.MONTHS if f'{y}-{start:02}'<=m<=f'{y+1}-{end:02}']
            seasons.append([y,season,*totals(daily,months),*totals(hourly,months)])
    write('winter_observation_availability','winter_year season daily_expected daily_valid daily_pct hourly_expected hourly_valid hourly_pct',seasons)
    print('Incomplete seasons',[r[:2] for r in seasons if r[2]!=r[3] or r[5]!=r[6]])
    pairs=[]
    for day,(v,) in daily.items():
        obs=hourly[day]
        m=day[:7]
        st=dl.station(m)
        full=v is not None and None not in obs
        result=('lower' if v<min(obs) else 'higher' if v>min(obs) else 'equal') if full else 'incomplete'
        pairs.append([day,st,f'{st}-{m}.csv',f'{st}-{m}-AirTemperature-hour.csv',v,
                      min(obs) if full else None,result])
    print('Official vs hourly',Counter(r[-1] for r in pairs))
    write('daily_hourly_minimum_check','date station_id daily_source_file hourly_source_file official_tmin hourly_min comparison',pairs)
    # Confirm every relevant monthly CODiS label before counting hourly coverage.
    metadata={(r['station_id'],r['month']):r for r in read(OUT/'hourly_time_metadata.csv')}
    labels=[f'{h:02}:00:00' for h in range(1,24)]+['23:59:00']
    confirmed=set()
    for m in dl.MONTHS:
        meta=metadata.get((dl.station(m),m),{})
        if (meta.get('timezone')=='+08:00' and meta.get('clock_labels','').split('|')==labels
                and 'Instantaneous' in meta.get('variable_keys','').split('|')
                and m not in ('1979-07','1979-08','1979-09')):
            confirmed.add(m)
    groups=Counter()
    details=[]
    events=read(Path('data/processed/mongolian_high_events.csv'))
    assert len(events)==len({e['event_id'] for e in events})==269
    for event in events:
        period='1979-2001' if int(event['winter_year'])<2002 else '2002-2020'
        key=(period,event['track_type'])
        dates=span(date.fromisoformat(event['date_taipei'])-timedelta(days=7),15)
        n=sum(daily[d][0] is not None for d in dates)
        groups[key,'total']+=1
        groups[key,'daily']+=int(n==15)
        center=datetime.fromisoformat(event['day0_taipei'])
        assert center.utcoffset()==timedelta(hours=8) and center.hour in (2,8,14,20)
        # Membership only. CODiS labels midnight as 24 of the previous row.
        coverage=[]
        for lag in range(-168,169):
            local=center+timedelta(hours=lag)
            day=(local.date()-timedelta(days=int(local.hour==0))).isoformat()
            if day[:7] not in confirmed:
                coverage=None
                break
            coverage.append(hourly[day][(local.hour or 24)-1] is not None)
        if coverage is None:
            groups[key,'pending']+=1
            h=six='pending'
        else:
            h,six=sum(coverage),sum(coverage[::6])
            groups[key,'hourly']+=int(h==337)
            groups[key,'six']+=int(six==57)
        details.append([event['event_id'],*key,n,h,six])
    write('high_event_coverage_detail','event_id period track_type daily_valid hourly_valid six_hourly_valid',details)
    rows=[]
    for key in sorted({k for k,t in groups}):
        pending=groups[key,'pending']
        rows.append([*key,groups[key,'total'],groups[key,'daily'],
                     'pending' if pending else groups[key,'hourly'],
                     'pending' if pending else groups[key,'six'],pending])
    print(rows)
    write('high_event_data_availability','period track_type total daily_15 hourly_337 six_hourly_57 pending_time',rows)


if __name__=='__main__':
    quality()
