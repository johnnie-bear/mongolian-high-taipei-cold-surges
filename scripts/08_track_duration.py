"""Check the six-hour track clock against every ADV and TIME label."""
from importlib import import_module
from collections import Counter
from statistics import mean,median
from datetime import datetime,timedelta,timezone
from pathlib import Path
import re

m=import_module('07_identify_cold_surges')
P,R=m.P,m.R
root=Path('data/raw/mongolian_high')
types=['Southward','Eastward','Stationary','Omission','Total']
local=timezone(timedelta(hours=8))


def hour(label):
    if label=='00/00Z':
        return 0
    sign,d,k=re.fullmatch(r'(-?)(\d\d)/0([1-4])Z',label).groups()
    return (-1 if sign else 1)*((int(d)-1)*4+int(k))*6


def main():
    highs=m.read(P/'mongolian_high_events.csv')
    assert len(highs)==len({h['event_id'] for h in highs})==269
    assert Counter(h['track_type'] for h in highs)==dict(zip(types,[115,27,83,44]))
    indices={}
    for line in (root/'case_over_zero2.txt').read_text().splitlines()[:-1]:
        y,n,*ts=map(int,line.split())
        assert len(ts)==n
        for j,k in enumerate(ts,1):
            indices[f'{y}-{j}']=k
    durations,conflicts=[],[]
    for h in highs:
        y=int(h['winter_year'])
        hid=h['event_id']
        p=root/h['source_file']
        assert p.stem==hid and indices[hid]==int(h['day0_index'])
        peak=datetime.fromisoformat(h['day0_utc'])
        assert peak==datetime(y,10,1,tzinfo=timezone.utc)+timedelta(hours=6*(indices[hid]-1))
        assert peak.astimezone(local).isoformat()==h['day0_taipei']
        lines=p.read_text().splitlines()
        assert "6hr" in lines[1]
        points=[r.split() for r in lines[2:] if r.strip() and not r.startswith("ADV")]
        adv=[int(x[0]) for x in points]
        assert adv==sorted(set(adv)) and adv.count(29)==1
        offsets=[6*(i-29) for i in adv]
        a,b=offsets[0],offsets[-1]
        gaps=sorted(set(range(a,b+1,6))-set(offsets))
        mismatch=[]
        for row,k in zip(points,offsets):
            assert row[4]==h['wind'] and -90<=float(row[1])<=90 and 0<=float(row[2])<360
            if k==0:
                assert row[3]=='00/00Z' and list(map(float,row[1:3]))==[float(h['day0_lat']),float(h['day0_lon'])]
            if hour(row[3])!=k:
                mismatch.append(k)
                conflicts.append(dict(high_id=hid,adv=row[0],label=row[3],adv_hour=k,label_hour=hour(row[3]),
                                      source_file=h['source_file']))
        assert not mismatch or mismatch==[b]
        start,end=[peak+timedelta(hours=i) for i in (a,b)]
        alt=peak+timedelta(hours=hour(points[-1][3]))
        assert -168<=a<=0<=b<=168
        flags=(['last_label_conflict'] if mismatch else [])+(['internal_gap'] if gaps else [])
        if not lines[2].startswith("ADV"):
            flags.append("missing_column_header")
        elif lines[2].endswith("STATH"):
            flags.append("column_header_typo")
        durations.append(dict(high_id=hid,winter_year=y,period='Early' if y<2002 else 'Late',track_type=h['track_type'],
            wind_code=h['wind'],day0_utc=h['day0_utc'],day0_taipei=h['day0_taipei'],date_taipei=h['date_taipei'],
            track_start_utc=start.isoformat(),track_end_utc=end.isoformat(),
            track_start_taipei=start.astimezone(local).isoformat(),track_end_taipei=end.astimezone(local).isoformat(),
            first_relative_hour=a,last_relative_hour=b,track_duration_hours=b-a,track_duration_days=(b-a)/24,
            number_of_track_points=len(adv),reaches_day_minus_2=a<=-48,reaches_day_plus_3=b>=72,
            reaches_day_plus_5=b>=120,reaches_day_plus_7=b>=168,
            full_track_window_minus2_plus5=set(range(-48,121,6))<=set(offsets),
            full_track_minus7_plus7=set(range(-168,169,6))<=set(offsets),internal_missing_track_points=len(gaps),
            missing_offsets='|'.join(map(str,gaps)),quality_flag='|'.join(flags) or 'ok',
            header_present=lines[2].startswith("ADV"),first_label=points[0][3],last_label=points[-1][3],label_end_taipei=alt.astimezone(local).isoformat(),
            time_confirmed=not mismatch,track_end_reason='unknown',source_file=h['source_file']))
    m.save(P/'mongolian_high_track_duration.csv',durations)
    m.save(R/'stage8_track_label_conflicts.csv',conflicts)
    rows=[]
    for kind in types:
        group=[x for x in durations if kind=='Total' or x['track_type']==kind]
        vals=[x['track_duration_hours'] for x in group]
        s=dict(track_type=kind,n=len(vals),mean_hours=mean(vals),median_hours=median(vals),min_hours=min(vals),max_hours=max(vals),
               mean_days=mean(vals)/24,median_days=median(vals)/24,conflicts=sum(not x['time_confirmed'] for x in group),
               internal_gaps=sum(x['internal_missing_track_points'] for x in group))
        for key in ['reaches_day_minus_2','reaches_day_plus_3','reaches_day_plus_5','reaches_day_plus_7',
                    'full_track_window_minus2_plus5','full_track_minus7_plus7']:
            s['not_'+key]=sum(not x[key] for x in group)
        rows.append(s)
    m.save(R/'stage8_track_duration_summary.csv',rows)


if __name__=='__main__':
    main()
