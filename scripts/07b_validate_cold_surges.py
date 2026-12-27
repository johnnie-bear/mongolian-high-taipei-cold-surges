"""Independent event checks using sorted candidate lists; no synthetic data in outputs."""
from importlib import import_module
from bisect import bisect_left
from datetime import date,timedelta
from decimal import Decimal as D
from statistics import quantiles
from collections import Counter

m=import_module('07_identify_cold_surges')
P,R=m.P,m.R
days,t,q=m.load()
low,warm,drop,rise=q
dates={d:i for i,d in enumerate(days)}
T=dict(zip(days,t))
F=m.read(P/'cold_surge_daily_flags.csv')
assert len(F)==15706
ref=m.read(P/'taipei_winter_temperature.csv')
assert len(ref)==6353
for k,p,v in zip(('tmin','tmin','D48','R24'),(10,20,90,90),q):
    assert quantiles([D(r[k]) for r in ref],n=100,method='inclusive')[p-1]==v
for x in ref:
    r=F[dates[date.fromisoformat(x['date'])]]
    assert all(D(x[k])==D(r[k]) for k in ('tmin','D48','R24'))
assert [d.isoformat() for d,v in T.items() if v is None]==['1979-07-01','1979-08-01','1979-09-01']


def sample(seq,rule='B'):
    # Dedicated synthetic dates outside the observational period.
    ds=[date(1900,1,1)+i*m.DAY for i in range(len(seq))]
    return m.identify(m.flags(ds,[D(str(v)) if v is not None else None for v in seq],q),q,rule)


def test_cases():
    assert not sample([14,14,11.5,14])
    assert not sample([16,16,12.5,14])
    assert sample([16,16,12.4,14])[0]['trigger_type']=='rapid_drop_only'
    assert sample([13,13,11,13,13.2])[0]['duration_days']==4
    a=sample([13,13,11,11,13.2])[0]
    assert a['trigger_type']=='low_only' and a['coldest_count']==2 and a['retreat_type']=='both'
    assert a['consecutive_triggers'] and a['lag_to_coldest_days']==1
    b=sample([18,18,9,11.2,10,14])
    assert b[0]['active_conflict'] and b[0]['retreat_type']=='recovery_only'
    assert b[0]['trigger_type']=='both' and b[1]['shared_onset']
    seq=[22,21,17,10,10,15]
    a,b=sample(seq,'A'),sample(seq)
    assert len(a)==2 and a[0]['duration_days']==2 and len(b)==1 and b[0]['days_to_extreme_low']==2
    assert sample([22,21,17,17])[0]['retreat_type']=='warm_only'
    assert not sample([18,18,10,None,15])[0]['complete']
    assert sample([18,18,10])[0]['data_boundary']
    assert sample([10,15,16])[0]['data_boundary']
    assert sample([15,14,11.4,13.6])[0]['retreat_type']=='both'


test_cases()
starts=[]
ends=[]
for i,d in enumerate(days):
    v=T[d]
    a,b=T.get(d-2*m.DAY),T.get(d-m.DAY)
    if v is None:
        assert F[i]['is_trigger']==F[i]['is_retreat']==''
        continue
    if v<low or (a is not None and a-v>=drop):
        starts.append(i)
    if v>warm or (b is not None and v-b>=rise):
        ends.append(i)


def independent(rule,first):
    pairs=[]
    while True:
        j=bisect_left(starts,first)
        if j==len(starts):
            return pairs
        k=starts[j]
        i=ends[bisect_left(ends,k+int(rule=='B'))]
        pairs.append((k-1,i))
        first=i+1


def idx(r,key):
    return dates[date.fromisoformat(r[key])]


def window(r):
    return range(idx(r,'onset_date'),idx(r,'retreat_date')+1)


def incl(r,s):
    return r['is_'+s.lower()+'_onset']=='True'


def cat(rule,method):
    name='original_or' if method=='Original OR' else 'modified_or'
    path=P/f'cold_surges_{name}_rule_{rule}.csv'
    if rule=='B':
        assert path.read_bytes()==(P/f'cold_surges_{name}.csv').read_bytes()
    return m.read(path)


methods=['Original OR','Modified OR']
annual=m.read(R/'cold_surge_annual_counts.csv')
summary=m.read(R/'cold_surge_rule_sensitivity.csv')
special=m.read(R/'cold_surge_special_cases.csv')
changes=m.read(R/'cold_surge_rule_changes.csv')
splits=[]
runs=[]
for i in range(len(t)):
    if t[i] is not None and t[i]<low:
        if not runs or i>runs[-1][-1]+1:
            runs.append([])
        runs[-1].append(i)
for season,months in m.SEASONS.items():
    cal={i for i,d in enumerate(days) if date(1979,11,1)<=d<=date(2021,3,31) and d.month in months}
    assert len(cal)==42*(151 if season=='NDJFM' else 90)+sum(days[i].month==2 and days[i].day==29 for i in cal)
    day=next(r for r in m.read(R/'cold_surge_daily_statistics.csv') if r['season']==season)
    counts=Counter((t[i]<low,t[i-2]-t[i]>=drop) for i in cal)
    expected=[counts[True,False],counts[False,True],counts[True,True]]
    assert expected==[int(day[k]) for k in m.TYPES]
    if season=='NDJFM':
        assert expected==[408,454,210] and sum(expected)==1072 and expected[0]+expected[2]==618
    for k in (*m.TYPES,'original_or','below_pr10'):
        assert float(day[k+'_pct'])==m.pct(int(day[k]),len(cal))
    for rule in 'AB':
        orig,mod=[cat(rule,method) for method in methods]
        assert len({e['event_id'] for e in orig})==len(orig)
        pairs=independent(rule,0)
        assert pairs==[(window(e).start,window(e).stop-1) for e in orig]
        assert independent(rule,dates[date(1979,10,1)])==[(s,i) for s,i in pairs if days[s+1]>=date(1979,10,1)]
        assert [e for e in orig if D(e['coldness'])<low]==mod
        if rule=='B':
            assert [e for e in orig if D(e['coldness'])>=low]==m.read(R/'cold_surge_removed_events.csv')
        assert [e for e in orig if e['quality_flag']!='ok']==[e for e in special if e['identification_rule']==rule]
        for j,e in enumerate(orig):
            w=window(e)
            s,i=w.start,w.stop-1
            k=s+1
            assert idx(e,'trigger_date')==k and i>=k and k in starts and i in ends
            assert int(e['duration_days'])==len(w)==int(e['date_difference_days'])+1
            assert D(e['intensity'])==t[s-1]-t[k] and D(e['coldness'])==min(t[h] for h in w)
            assert idx(e,'coldest_date')==min(w,key=t.__getitem__)
            assert int(e['lag_to_coldest_days'])==idx(e,'coldest_date')-s
            lows=[h for h in w if t[h]<low]
            assert int(e['extreme_low_day_count'])==len(lows)
            assert e['first_extreme_low_date']==(str(days[lows[0]]) if lows else '')
            assert e['days_to_extreme_low']==(str(lows[0]-s) if lows else '')
            assert (e['retained_modified_or']=='True')==bool(lows)
            assert (e['active_conflict']=='True')==(i>k and i in starts)
            assert (e['shared_onset']=='True')==bool(j and pairs[j-1][1]==s)
            assert (e['immediate_retrigger']=='True')==(i+1 in starts)
            assert (e['tied_minimum']=='True')==(sum(t[h]==D(e['coldness']) for h in w)>1)
            assert (e['crosses_year']=='True')==(days[s].year!=days[i].year)
            assert (e['crosses_month']=='True')==(days[s].month!=days[i].month)
            assert (e['crosses_'+season.lower()]=='True')==((s in cal)!=(i in cal))
            assert incl(e,season)==(s in cal)
            assert not j or s>=pairs[j-1][1]
        for method,pool in zip(methods,[orig,mod]):
            chosen=[e for e in pool if incl(e,season)]
            coverage={i for e in pool for i in window(e)} & cal
            match=lambda r:r['season']==season and r['method']==method and r['rule']==rule
            y=[r for r in annual if match(r)]
            z=next(r for r in summary if match(r))
            assert [int(r['winter_year']) for r in y]==list(m.YEARS)
            assert sum(int(r['events']) for r in y)==int(z['n'])==len(chosen)
            assert sum(int(r['unique_days']) for r in y)==int(z['unique_days'])==len(coverage)
            assert sum(int(r['valid_days']) for r in y)==int(z['valid_days'])==len(cal)
            assert float(z['coverage_pct'])==m.pct(len(coverage),len(cal))
            if method=='Modified OR':
                assert all(i in coverage for i in cal if t[i]<low)
                for run in runs:
                    if not cal.intersection(run):
                        continue
                    hits=[e for e in pool if set(run).intersection(window(e))]
                    splits.append(dict(season=season,rule=rule,first=days[run[0]],last=days[run[-1]],
                          events_touching=len(hits),events_with_distinct_triggers=sum(idx(e,'trigger_date') in run for e in hits),
                          event_ids='|'.join(e['event_id'] for e in hits)))
        print(season,rule,len(orig),len(mod),Counter(r['status'] for r in changes if r['season']==season and r['method']=='Modified OR'))
m.save(R/'cold_surge_low_runs.csv',splits)
for season in m.SEASONS:
    for rule in 'AB':
        sub=[x for x in splits if x['season']==season and x['rule']==rule]
        print(season,rule,len(sub),sum(x['events_touching']>1 for x in sub))
print('All checks passed')
# Link retained A/B intervals by identical sets of observed extreme days.
links=[]
for season in m.SEASONS:
    for method in methods:
        a,b=[cat(r,method) for r in 'AB']
        for event in b:
            if not incl(event,season):
                continue
            w=window(event)
            hits=[e for e in a if idx(e,'trigger_date') in range(w.start+1,w.stop)]
            if method=='Modified OR':
                assert len(hits)==1
                assert {i for i in w if t[i]<low}=={i for i in window(hits[0]) if t[i]<low}
            links.append(dict(season=season,method=method,b_id=event['event_id'],
                a_count=len(hits),a_ids='|'.join(e['event_id'] for e in hits),
                onset_advance_days=idx(hits[0],'onset_date')-w.start if hits else None,
                end_change_days=w.stop-window(hits[-1]).stop if hits else None))
        print(season,method,Counter((x['a_count'],x['onset_advance_days'],x['end_change_days']) for x in links if x['season']==season and x['method']==method))
m.save(R/'cold_surge_rule_links.csv',links)
for z in summary:
    method=z['method']
    season=z['season']
    rule=z['rule']
    orig=[r for r in cat(rule,methods[0]) if incl(r,season)]
    retained=[r for r in orig if r['retained_modified_or']=='True']
    assert float(z['retention_pct'])==m.pct(len(retained),len(orig))
    assert float(z['reduction_pct'])==m.pct(len(orig)-len(retained),len(orig))
    assert int(z['n'])==len(orig if method==methods[0] else retained)
    field=('original' if method==methods[0] else 'modified')+'_ids_'+rule
    assert sum(bool(r[field]) for r in F if r[season.lower()+'_year'])==int(z['unique_days'])
    for e in orig:
        assert (e['consecutive_triggers']=='True')==any(i in starts and i-1 in starts for i in list(window(e))[2:])
        assert (e['includes_feb29']=='True')==any(days[i].strftime('%m%d')=='0229' for i in window(e))
        assert (e['trigger_retreat_same_day']=='True')==(idx(e,'trigger_date') in ends)
        assert int(e['coldest_count'])==len(e['coldest_dates'].split('|'))
        assert all(e['event_id'] in F[i]['original_ids_'+rule].split('|') for i in window(e))
print('Coverage, flags and denominators verified')
