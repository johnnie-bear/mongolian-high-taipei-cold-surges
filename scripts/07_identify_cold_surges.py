"""Taipei daily event catalogue. B is provisional, A is a sensitivity run."""
import csv
from collections import Counter
from datetime import date,timedelta
from decimal import Decimal as D
from pathlib import Path
from statistics import mean,median,stdev

P=Path('data/processed')
R=Path('results')
DAY=timedelta(days=1)
YEARS=range(1979,2021)
SEASONS={'NDJFM':(11,12,1,2,3),'DJF':(12,1,2)}
TYPES=('low_only','rapid_drop_only','both')


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def save(p,rows):
    rows=list(rows)
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def winter(d,season):
    y=d.year-int(d.month<=3)
    return y if d.month in SEASONS[season] and y in YEARS else None


def load():
    q={(r['variable'],r['percentile']):D(r['threshold_c']) for r in read(R/'cold_surge_thresholds.csv')}
    limits=tuple(q[k] for k in [('Tmin','PR10'),('Tmin','PR20'),('D48','PR90'),('R24','PR90')])
    rows=read(P/'taipei_daily_tmin.csv')
    days=[date.fromisoformat(r['date']) for r in rows]
    assert len(days)==15706 and all(b-a==DAY for a,b in zip(days,days[1:]))
    return days,[None if r['is_missing']=='True' else D(r['tmin']) for r in rows],limits


def classify(a,b,names):
    if None in (a,b):
        return 'unknown' if not (a or b) else 'partial_positive'
    return 'both' if a and b else names[0] if a else names[1] if b else 'none'


def positive(x):
    return x not in ('none','unknown')


def flags(days,t,q):
    low,warm,drop,rise=q
    rows=[]
    for i,(d,v) in enumerate(zip(days,t)):
        a=t[i-2]-v if i>=2 and None not in (t[i-2],v) else None
        b=v-t[i-1] if i and None not in (t[i-1],v) else None
        g=classify(None if v is None else v<low,None if a is None else a>=drop,TYPES)
        r=classify(None if b is None else b>=rise,None if v is None else v>warm,
                   ('recovery_only','warm_only'))
        rows.append(dict(date=d,tmin=v,D48=a,R24=b,is_missing=v is None,
                         incomplete_inputs=None in (a,b),trigger_type=g,retreat_type=r,
                         is_trigger=None if g=='unknown' else positive(g),
                         is_retreat=None if r=='unknown' else positive(r),
                         ndjfm_year=winter(d,'NDJFM'),djf_year=winter(d,'DJF')))
    return rows


def identify(f,q,rule):
    start=None
    events=[]
    for i,row in enumerate(f):
        g,r=row['is_trigger'],row['is_retreat']
        before=start is not None
        if not before and g:
            start=i
        # An unknown predicate never causes a transition. Audit the uncertainty.
        close=start is not None and r and (before or rule=='A')
        row['state_before_'+rule]='active' if before else 'inactive'
        row['action_'+rule]=('close' if before else 'open_close') if close else (
            'open' if start==i else 'uncertain' if (r if before else g) is None else 'continue' if before else 'idle')
        row['active_conflict_'+rule]=bool(before and g and r)
        if start is None or (not close and i!=len(f)-1):
            continue
        k=start
        start=None
        s=max(0,k-1)
        segment=f[s:i+1]
        onset=f[k]['date']-DAY
        end=row['date']
        bad=any(x['incomplete_inputs'] for x in f[k:i+1]) or f[s]['is_missing']
        ok=bool(close and k>0 and not bad)
        temps=[x['tmin'] for x in segment if not x['is_missing']]
        cold=min(temps) if temps else None
        minima=[x['date'] for x in segment if x['tmin']==cold]
        lows=[x['date'] for x in segment if x['tmin'] is not None and x['tmin']<q[0]]
        shared=bool(events and events[-1]['retreat_date']==onset)
        repeats=[j for j in range(k+1,i+1) if f[j]['is_trigger']]
        checks=dict(trigger_retreat_same_day=bool(f[k]['is_retreat']),
            active_conflict=bool(i>k and g and r),shared_onset=shared,
            immediate_retrigger=bool(i+1<len(f) and f[i+1]['is_trigger']),
            consecutive_triggers=any(f[j-1]['is_trigger'] for j in repeats),
            retrigger_inside=bool(repeats),tied_minimum=len(minima)>1,
            crosses_month=onset.month!=end.month,crosses_year=onset.year!=end.year,
            crosses_djf=winter(onset,'DJF')!=winter(end,'DJF'),
            crosses_ndjfm=winter(onset,'NDJFM')!=winter(end,'NDJFM'),
            includes_feb29=any((x['date'].month,x['date'].day)==(2,29) for x in segment),
            data_boundary=k<2 or not close,missing_uncertain=bad and k>=2,
            onset_only_low=bool(lows==[onset]),unique_min_onset_no_later_low=minima==[onset] and not any(d>onset for d in lows),negative_intensity=f[k]['D48'] is not None and f[k]['D48']<0)
        event=dict(event_id=f"{rule}-{f[k]['date']}",identification_rule=rule,
            winter_year=winter(onset,'NDJFM'),onset_date=onset,trigger_date=f[k]['date'],
            retreat_date=end if close else None,duration_days=(end-onset).days+1 if ok else None,
            date_difference_days=(end-onset).days if ok else None,
            trigger_type=f[k]['trigger_type'],retreat_type=row['retreat_type'] if close else None,
            onset_tmin=f[s]['tmin'] if k else None,trigger_tmin=f[k]['tmin'],
            retreat_tmin=row['tmin'] if close else None,intensity=f[k]['D48'],
            coldness=cold if ok else None,coldest_date=minima[0] if ok else None,
            coldest_dates='|'.join(map(str,minima)) if ok else None,coldest_count=len(minima) if ok else None,
            lag_to_coldest_days=(minima[0]-onset).days if ok else None,
            first_extreme_low_date=lows[0] if lows and ok else None,
            days_to_extreme_low=(lows[0]-onset).days if lows and ok else None,
            extreme_low_day_count=len(lows) if ok else None,reaches_extreme_low=bool(lows) if ok else None,
            retained_modified_or=bool(lows) if ok else None,is_djf_onset=winter(onset,'DJF') is not None,
            is_ndjfm_onset=winter(onset,'NDJFM') is not None,complete=ok,
            quality_flag='|'.join(key for key,v in checks.items() if v) or 'ok',**checks)
        events.append(event)
    return events


def dates(e):
    return {e['onset_date']+j*DAY for j in range(e['duration_days'])}


def pct(a,b):
    return round(100*a/b,6) if b else None


def summary(f,catalogs,limits):
    daily,annual,stats,removed,triggers,special,changes=[],[],[],[],[],[],[]
    for season in SEASONS:
        calendar={x['date']:winter(x['date'],season) for x in f if winter(x['date'],season)}
        valid=[x for x in f if x['date'] in calendar and not x['incomplete_inputs']]
        assert len(valid)==len(calendar)
        counts=Counter(x['trigger_type'] for x in valid)
        day=dict(season=season,total_days=len(calendar),valid_days=len(valid),excluded=len(calendar)-len(valid))
        for key,n in [(k,counts[k]) for k in TYPES]+[('original_or',sum(counts[k] for k in TYPES)),
                                                    ('below_pr10',counts['low_only']+counts['both'])]:
            day[key]=n
            day[key+'_pct']=pct(n,len(valid))
        daily.append(day)
        for rule,all_events in catalogs.items():
            key=dict(season=season,rule=rule)
            orig=[e for e in all_events if e['onset_date'] in calendar]
            assert all(e['complete'] for e in orig)
            mod=[e for e in orig if e['retained_modified_or']]
            rem=[e for e in orig if not e['retained_modified_or']]
            for name in TYPES:
                a=[e for e in orig if e['trigger_type']==name]
                b=[e for e in a if e['retained_modified_or']]
                later=sum(e['days_to_extreme_low']>1 for e in b)
                triggers.append(dict(**key,trigger_type=name,n=len(a),retained=len(b),removed=len(a)-len(b),
                    retention_pct=pct(len(b),len(a)),first_low_after_trigger=later,later_pct=pct(later,len(a)),
                    onset_only_low=sum(e['onset_only_low'] for e in b)))
            cs=[e['coldness'] for e in rem]
            row=dict(**key,n=len(rem),mean_coldness=mean(cs),min_coldness=min(cs),max_coldness=max(cs),
                     mean_intensity=mean(e['intensity'] for e in rem),mean_duration=mean(e['duration_days'] for e in rem))
            for name in TYPES:
                row[name]=sum(e['trigger_type']==name for e in rem)
            for name,n in [('gt14',sum(c>14 for c in cs)),('ge14',sum(c>=14 for c in cs)),
                           ('gt17',sum(c>17 for c in cs)),('eq_pr10',sum(c==limits[0] for c in cs))]:
                row[name]=n
                row[name+'_pct']=pct(n,len(rem))
            for m in range(1,13):
                row[f'month_{m:02}']=sum(e['onset_date'].month==m for e in rem)
            removed.append(row)
            for method,events in [('Original OR',orig),('Modified OR',mod)]:
                group=dict(**key,method=method)
                pool=[e for e in all_events if e['complete'] and (method=='Original OR' or e['retained_modified_or'])]
                covered=set().union(*(dates(e) for e in pool)) & calendar.keys()
                freq=Counter(e['winter_year'] for e in events)
                byyear=Counter(calendar[d] for d in covered)
                denom=Counter(calendar.values())
                for y in YEARS:
                    annual.append(dict(**group,winter_year=y,events=freq[y],unique_days=byyear[y],valid_days=denom[y],
                                       coverage_pct=pct(byyear[y],denom[y])))
                nums=[freq[y] for y in YEARS]
                s=dict(**group,n=len(events),winters=len(nums),mean_frequency=mean(nums),sd_frequency=stdev(nums),
                       median_frequency=median(nums),min_frequency=min(nums),max_frequency=max(nums),
                       zero_winters=nums.count(0),unique_days=len(covered),valid_days=len(valid),
                       coverage_pct=pct(len(covered),len(valid)),retention_pct=pct(len(mod),len(orig)),
                       reduction_pct=pct(len(rem),len(orig)),extreme_pct=pct(sum(e['reaches_extreme_low'] for e in events),len(events)))
                for field in ('duration_days','coldness','intensity','lag_to_coldest_days'):
                    values=[e[field] for e in events]
                    s['mean_'+field]=mean(values)
                    s['median_'+field]=median(values)
                stats.append(s)
                special.append(dict(**group,n=len(events),**{k:sum(e[k] for e in events) for k in list(events[0])[list(events[0]).index('trigger_retreat_same_day'):]}))
        for method in ('Original OR','Modified OR'):
            pools={r:{e['trigger_date']:e for e in es if e['complete'] and (method=='Original OR' or e['retained_modified_or'])} for r,es in catalogs.items()}
            a,b=pools.values()
            for d in sorted(a.keys()|b.keys()):
                if d-DAY not in calendar:
                    continue
                status='A_only' if d not in b else 'B_only' if d not in a else 'same' if a[d]['retreat_date']==b[d]['retreat_date'] else 'changed_end'
                changes.append(dict(season=season,method=method,trigger_date=d,status=status,
                    **{r+'_retreat':pool.get(d,{}).get('retreat_date') for r,pool in pools.items()}))
    paper=dict(source='Lu and Lee (2009), p.7',season='NDJFM',period='1951-2007',winters=56,
               n='unavailable',mean_frequency='about 4',mean_duration_days='unavailable',
               mean_coldness='unavailable',mean_intensity='unavailable')
    comparison=[paper]
    for s in stats:
        if s['rule']=='B':
            comparison.append({k:({'source':s['method']+' (Rule B)','period':'1979-2021'}.get(k,s.get(k))) for k in paper})
    save(R/'cold_surge_lu_lee_comparison.csv',comparison)
    for name,rows in [('daily_statistics',daily),('annual_counts',annual),('definition_comparison',[s for s in stats if s['rule']=='B']),
                      ('rule_sensitivity',stats),('trigger_comparison',triggers),('removed_summary',removed),
                      ('special_summary',special),('rule_changes',changes)]:
        save(R/f'cold_surge_{name}.csv',rows)


if __name__=='__main__':
    days,t,limits=load()
    f=flags(days,t,limits)
    catalogs={r:identify(f,limits,r) for r in 'AB'}
    for rule,events in catalogs.items():
        membership={}
        for e in events:
            if e['complete']:
                for d in dates(e):
                    membership.setdefault(d,[]).append(e)
        for row in f:
            group=membership.get(row['date'],[])
            row['original_ids_'+rule]='|'.join(e['event_id'] for e in group)
            row['modified_ids_'+rule]='|'.join(e['event_id'] for e in group if e['retained_modified_or'])
    save(P/'cold_surge_daily_flags.csv',f)
    for rule,events in catalogs.items():
        for method in ('original_or','modified_or'):
            rows=[e for e in events if method=='original_or' or e['retained_modified_or']]
            save(P/f'cold_surges_{method}_rule_{rule}.csv',rows)
            if rule=='B':
                save(P/f'cold_surges_{method}.csv',rows)
    save(R/'cold_surge_removed_events.csv',[e for e in catalogs['B'] if e['retained_modified_or'] is False])
    save(R/'cold_surge_special_cases.csv',[e for es in catalogs.values() for e in es if e['quality_flag']!='ok'])
    summary(f,catalogs,limits)
