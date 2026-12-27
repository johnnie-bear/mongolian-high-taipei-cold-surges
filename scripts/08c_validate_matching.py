"""Independent calendar lookup, provenance and synthetic boundary tests."""
from importlib import import_module
from collections import Counter
from decimal import Decimal
from pathlib import Path
import csv
x=import_module('08b_match_high_and_cold_surges')
P,R,m,D,day=x.P,x.R,x.m,x.D,x.day


def tests():
    h=day('1999-12-31')
    a,b,c=x.windows(h,h-D,h+D,True)
    valid={h+i*D for i in range(-3,7)}
    es=[(h+i*D,) for i in [-3,-2,0,5,6]]
    assert x.match(a,es,valid)==(1,es[1:4])
    assert x.match(b,es,valid)==(1,es[2:3])
    assert x.match(c,es,valid)==(1,es[2:4])
    assert x.match(a,[],valid)==(0,[])
    assert x.match(a,[],valid-{h})==(None,[])
    assert x.match(x.windows(h,h,h,False)[1],[],valid)==(None,[])
    for peak,onset in [('1999-12-01','1999-11-29'),('2000-02-28','2000-02-29'),('2000-02-29','2000-03-05'),('2001-02-28','2001-03-05')]:
        h=day(peak)
        for z in [h,day(onset)]:
            assert x.match(x.windows(z,z,z,True)[0],[(day(onset),)],set())[0]==1


def main():
    tests()
    daily=m.read(P/'taipei_daily_tmin.csv')
    raw={}
    for d in daily:
        f=d['source_file']
        assert f==d['station_id']+'-'+d['date'][:7]+'.csv'
        if f not in raw:
            with (Path('data/raw/taipei_temperature')/f).open(encoding='utf-8-sig') as src:
                next(src)
                raw[f]={int(r['ObsTime']):r['T Min'] for r in csv.DictReader(src)}
        v=raw[f][int(d['day'])]
        if d['is_missing']=='False':
            assert Decimal(d['tmin'])==Decimal(v)
        else:
            assert v=='--'
    assert len(raw)==516
    h=m.read(P/'high_cold_surge_matching.csv')
    pairs=m.read(P/'high_cold_surge_pairs.csv')
    c=m.read(P/'cold_surge_high_matching.csv')
    assert len(h)==len(set(t['high_id'] for t in h))==269
    assert len(c)==len(set(t['event_id'] for t in c))==221
    lookup={day(e['onset_date']):e['event_id'] for e in c}
    assert len(lookup)==len(c)
    expected=set()
    for t,orig in zip(h,m.read(P/'mongolian_high_events.csv')):
        assert t['high_id']==orig['event_id']
        for k in ['winter_year','date_taipei','day0_utc','day0_taipei','track_type']:
            assert orig[k]==t[k]
        assert {'1':'Eastward','2':'Southward','4':'Stationary','6':'Omission'}[t['wind_code']]==t['track_type']
        z=day(t['date_taipei'])
        days=[z+i*D for i in range(-2,6)]
        assert days[0]==day(t['window_start']) and days[-1]==day(t['window_end']) and int(t['window_days'])==8
        sub=[d for d in days if day(t['track_start'])<=d<=day(t['track_end'])]
        for k,pool,ids in zip(x.methods,[days,sub,days[2:]],['matched_event_ids','track_limited_ids','post_peak_ids']):
            if k=='track_limited_match':
                if t['time_confirmed']=='False':
                    assert t[k]==t['effective_days']==''
                    continue
                assert int(t['effective_days'])==len(pool)
            hits=[lookup[d] for d in pool if d in lookup]
            assert t[ids]=='|'.join(hits) and int(t[k])==int(bool(hits))
        for d in days:
            if d in lookup:
                expected.add((t['high_id'],lookup[d],(d-z).days))
    assert len(pairs)==len(expected)
    assert expected=={(p['high_id'],p['event_id'],int(p['lag'])) for p in pairs}
    for p in pairs:
        assert day(p['onset_date'])-day(p['date_taipei'])==int(p['lag'])*D
        assert (day(p['track_start'])<=day(p['onset_date'])<=day(p['track_end']))==(p['inside_actual_track']=='True')
    for e in c:
        hs=[p['high_id'] for p in pairs if p['event_id']==e['event_id']]
        assert len(hs)==int(e['number_of_matched_highs']) and e['matched_high_ids']=='|'.join(hs)
    for s in m.read(R/'stage8_matching_sensitivity.csv'):
        key=x.methods['ABC'.index(s['method'])]
        g=[r for r in h if s['track_type'] in ('Total',r['track_type']) and r[key] and
           (s['sample']=='available' or r['track_limited_match'])]
        n=sum(int(r[key]) for r in g)
        assert len(g)==int(s['denominator']) and n==int(s['numerator']) and n/len(g)==float(s['probability'])
        assert sum(r[key]!=r[x.methods[0]] for r in g)==int(s['changed_vs_A'])
    assert m.read(R/'stage8_matching_summary.csv')==m.read(R/'stage8_matching_sensitivity.csv')[:15:3]
    assert m.read(R/'stage8_outside_track_matches.csv')==[p for p in pairs if p['position']!='inside']
    for r in h:
        ps=[p for p in pairs if p['high_id']==r['high_id']]
        assert len(ps)==int(r['matched_cold_surge_count'])
        assert any(p['position']!='inside' for p in ps)==(r['outside_actual_track_flag']=='True')
        assert any(int(p['number_of_matched_highs'])>1 for p in ps)==(r['shared_cold_surge_flag']=='True')
        assert 6*(int(r['number_of_track_points'])-1)==int(r['track_duration_hours'])
    seasons=[]
    for name,months in [('November',[11]),('DJF',[12,1,2]),('March',[3]),('All',range(1,13))]:
        sub=[p for p in pairs if day(p['onset_date']).month in months]
        seasons.append(dict(onset_group=name,highs=len(set(p['high_id'] for p in sub)),
            distinct_events=len(set(p['event_id'] for p in sub)),pairs=len(sub)))
    m.save(R/'stage8_onset_groups.csv',seasons)
    print('PASS',len(h),len(c),len(expected),Counter(p['position'] for p in pairs))


if __name__=='__main__':
    main()
