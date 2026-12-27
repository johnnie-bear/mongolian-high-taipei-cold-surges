"""Inclusive local calendar windows. Preserve the full many-to-many relation."""
from datetime import date
from importlib import import_module
from statistics import mean
from collections import defaultdict

track=import_module('08_track_duration')
m,P,R=track.m,track.P,track.R
D=m.DAY
methods=['cold_surge_occurred','track_limited_match','post_peak_match']


def day(s):
    return date.fromisoformat(s[:10])


def join(values):
    return '|'.join(map(str,values))


def windows(h,a,b,confirmed):
    return [(h-2*D,h+5*D),(max(a,h-2*D),min(b,h+5*D)) if confirmed else None,(h,h+5*D)]


def match(interval,events,valid):
    if interval is None:
        return None,[]
    l,r=interval
    hits=[e for e in events if l<=e[0]<=r]
    if hits:
        return 1,hits
    return (0 if all(l+i*D in valid for i in range((r-l).days+1)) else None),[]


def summarize(rows):
    out=[]
    for sample in ('available','common'):
        for kind in track.types:
            pool=[r for r in rows if kind=='Total' or r['track_type']==kind]
            for code,key,length in zip('ABC',methods,['window_days','effective_days','post_peak_days']):
                sub=[r for r in pool if r[key]!=None and (sample=='available' or all(r[k]!=None for k in methods))]
                n=len(sub)
                yes=sum(r[key] for r in sub)
                diff=[r['high_id'] for r in sub if r[methods[0]]!=None and r[key]!=r[methods[0]]]
                out.append(dict(sample=sample,method=code,track_type=kind,cold_surge=yes,no_cold_surge=n-yes,
                    total=n,numerator=yes,denominator=n,excluded=len(pool)-n,probability=yes/n if n else None,
                    percentage=m.pct(yes,n),changed_vs_A=len(diff),changed_ids=join(diff),
                    mean_days=mean(r[length] for r in sub) if n else None,exposure_days=sum(r[length] for r in sub)))
    m.save(R/'stage8_matching_sensitivity.csv',out)
    m.save(R/'stage8_matching_summary.csv',out[0:15:3])


def main():
    events=[(day(e['onset_date']),day(e['retreat_date']),e) for e in m.read(P/'cold_surges_modified_rule_b.csv')]
    days,t,_=m.load()
    valid={d for d,v in zip(days,t) if v is not None}
    # An onset requires information on both sides of its date.
    valid={d for d in valid if d-D in valid and d+D in valid}
    rows,pairs,reverse=[],[],defaultdict(list)
    for x in m.read(P/'mongolian_high_track_duration.csv'):
        h,a,b,alt=[day(x[k]) for k in ('date_taipei','track_start_taipei','track_end_taipei','label_end_taipei')]
        assert h==day(x['day0_taipei'])
        A,B,C=windows(h,a,b,x['time_confirmed']=='True')
        assert min(b,A[1])==min(alt,A[1])
        (hit,es),(limited,bs),(post,cs)=[match(w,events,valid) for w in (A,B,C)]
        l,r=A
        ids=[e['event_id'] for _,_,e in es]
        row=dict(**x,track_start=a,track_end=b,window_start=l,window_end=r,window_days=(r-l).days+1,
            cold_surge_occurred=hit,matched_cold_surge_count=len(es),matched_event_ids=join(ids),
            matched_onset_dates=join(s for s,_,_ in es),matched_lags=join((s-h).days for s,_,_ in es),
            multiple_cold_surges_flag=len(es)>1,outside_actual_track_flag=any(not a<=s<=b for s,_,_ in es),
            after_track_flag=any(s>b for s,_,_ in es),before_track_flag=any(s<a for s,_,_ in es),
            ongoing_cold_surge_at_window_start=any(s<l<=u for s,u,_ in events),
            ongoing_cold_surge_at_day0=any(s<h<=u for s,u,_ in events),
            any_cold_surge_overlap=any(s<=r and u>=l for s,u,_ in events),
            track_limited_match=limited,effective_start=B[0] if B else None,effective_end=B[1] if B else None,
            effective_days=(B[1]-B[0]).days+1 if B else None,track_limited_ids=join(e['event_id'] for _,_,e in bs),
            post_peak_match=post,post_peak_days=6,post_peak_ids=join(e['event_id'] for _,_,e in cs))
        rows.append(row)
        for s,u,e in es:
            reverse[e['event_id']].append(x['high_id'])
            pairs.append(dict(high_id=x['high_id'],winter_year=x['winter_year'],period=x['period'],track_type=x['track_type'],
                date_taipei=h,window_start=l,window_end=r,track_start=a,track_end=b,quality_flag=x['quality_flag'],
                event_id=e['event_id'],onset_date=s,trigger_date=e['trigger_date'],retreat_date=u,
                cold_winter_year=e['winter_year'],is_djf_onset=e['is_djf_onset'],lag=(s-h).days,
                inside_actual_track=a<=s<=b,position='before' if s<a else 'after' if s>b else 'inside',
                multiple_cold_surges_flag=len(es)>1))
    cold=[]
    for _,_,e in events:
        hs=reverse[e['event_id']]
        cold.append(dict(**e,matched_high_ids=join(hs),number_of_matched_highs=len(hs),shared_cold_surge_flag=len(hs)>1))
    for p in pairs:
        hs=reverse[p['event_id']]
        p.update(matched_high_ids=join(hs),number_of_matched_highs=len(hs),shared_cold_surge_flag=len(hs)>1)
    for row in rows:
        row['shared_cold_surge_flag']=any(len(reverse[k])>1 for k in row['matched_event_ids'].split('|') if k)
    m.save(P/'high_cold_surge_matching.csv',rows)
    m.save(P/'high_cold_surge_pairs.csv',pairs)
    m.save(P/'cold_surge_high_matching.csv',cold)
    m.save(R/'stage8_multiple_matches.csv',[p for p in pairs if p['multiple_cold_surges_flag'] or p['shared_cold_surge_flag']])
    m.save(R/'stage8_outside_track_matches.csv',[p for p in pairs if not p['inside_actual_track']])
    summarize(rows)


if __name__=='__main__':
    main()
