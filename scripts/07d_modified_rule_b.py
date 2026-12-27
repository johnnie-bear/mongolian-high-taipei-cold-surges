"""Rebuild from daily observations. Never modify Stage 7 products."""
from importlib import import_module
from collections import Counter
from statistics import mean,median,stdev
from datetime import date
from decimal import Decimal as D
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as md
from pathlib import Path

m=import_module('07_identify_cold_surges')
P,R=m.P,m.R
out=Path('figures/stage7_supplement')
out.mkdir(exist_ok=True)
days,t,q=m.load()
T=dict(zip(days,t))
low,warm,drop,rise=q
blue,red='#215888','#bc4521'
labels=['Rule B','Modified Rule B']


def finish(fig,name):
    for ext in ('png','pdf'):
        fig.savefig(out/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.16,
                    metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(fig)


def retreat(v,b):
    return m.classify(None if v is None or (b is None and v>=low) else v>=low and b>=rise,
                      None if v is None else v>warm,('recovery_only','warm_only'))


def events():
    assert [retreat(D(x),rise) for x in ('11.4','11.5','13.0','13.1')]==['none','recovery_only','recovery_only','both']
    assert retreat(warm,D('0'))=='none' and retreat(warm+D('.1'),D('0'))=='warm_only'
    f=m.flags(days,t,q)
    for r in f:
        r['old_retreat']=r['is_retreat']
        k=retreat(r['tmin'],r['R24'])
        r['retreat_type']=k
        r['is_retreat']=None if k=='unknown' else m.positive(k)
    all_events=m.identify(f,q,'MB')
    assert all(e['complete'] for e in all_events)
    new=[e for e in all_events if e['retained_modified_or']]
    # Independent candidate search by calendar date
    intervals=[]
    start=None
    for i,v in enumerate(t):
        if v is None:
            continue
        if start is None:
            if v<low or (i>=2 and t[i-2] is not None and t[i-2]-v>=drop):
                start=i
        elif v>=low and (v>warm or (t[i-1] is not None and v-t[i-1]>=rise)):
            if min(t[start-1:i+1])<low:
                intervals.append((days[start-1],days[i]))
            start=None
    assert intervals==[(e['onset_date'],e['retreat_date']) for e in new]
    membership={}
    for e in new:
        s,g,b=[e[k+'_date'] for k in ('onset','trigger','retreat')]
        assert g-s==m.DAY and b>g and T[b]>=low and len(m.dates(e))==(b-s).days+1
        assert min(T[d] for d in m.dates(e))==e['coldness']<low and T[s-m.DAY]-T[g]==e['intensity']
        for d in m.dates(e):
            membership.setdefault(d,[]).append(e['event_id'])
    for r in f:
        r['modified_ids']='|'.join(membership.get(r['date'],[]))
    m.save(P/'cold_surges_modified_rule_b.csv',new)
    m.save(P/'cold_surge_daily_flags_modified_rule_b.csv',f)
    old=[e for e in m.identify(m.flags(days,t,q),q,'B') if e['retained_modified_or']]
    prior=m.read(P/'cold_surges_modified_or_rule_B.csv')
    assert [{k:str(v) if v is not None else '' for k,v in e.items()} for e in old]==prior
    return old,new


def join(es,key):
    return '|'.join(str(e[key]) for e in es)


def summarize(old,new):
    runs=[]
    for d,v in T.items():
        if v is not None and v<low:
            if not runs or d-runs[-1][-1]!=m.DAY:
                runs.append([])
            runs[-1].append(d)
    def hits(e):
        return {r[0] for r in runs if r[0]<=e['retreat_date'] and r[-1]>=e['onset_date']}
    def touching(pool,run):
        return [e for e in pool if e['onset_date']<=run[-1] and e['retreat_date']>=run[0]]
    cases=[]
    for run in runs:
        a,b=touching(old,run),touching(new,run)
        assert len(b)==1
        if len(a)>1 and any(m.winter(d,'DJF') for d in run):
            row=dict(first=run[0],last=run[-1],resolved=True,multiple_runs_in_new=len(hits(b[0]))>1, newly_combined_runs=not any(hits(b[0])<=hits(x) for x in a),new_split=False)
            for tag,es in [('old',a),('new',b)]:
                row[tag+'_touching']=len(es)
                row[tag+'_triggers_in_run']=sum(e['trigger_date'] in run for e in es)
                for k in ['event_id','trigger_date','onset_date','retreat_date','duration_days']:
                    row[tag+'_'+k]=join(es,k)
            cases.append(row)
    assert len(cases)==9 and sum(r['old_triggers_in_run']==2 for r in cases)==6
    assert T[date(1981,1,14)]-T[date(1981,1,13)]==D('3.2')
    m.save(R/'stage7_modified_rule_b_special_cases.csv',cases)
    links=[]
    for e in new:
        h=hits(e)
        prev=[a for a in old if h & hits(a)]
        links.append(dict(event_id=e['event_id'],onset=e['onset_date'],end=e['retreat_date'],
            duration=e['duration_days'],djf=e['is_djf_onset'],runs=len(h),run_starts='|'.join(map(str,sorted(h))),
            prior_ids=join(prev,'event_id'),newly_combined=not any(h<=hits(a) for a in prev)))
    m.save(R/'stage7_modified_rule_b_run_audit.csv',links)
    print('multiple runs, newly combined',Counter((x['runs'],x['newly_combined']) for x in links if x['djf']))
    stats,annual,longest=[],[],[]
    for season in m.SEASONS:
        cal={d:m.winter(d,season) for d in days if m.winter(d,season)}
        assert all(T[d] is not None for d in cal)
        for name,pool in zip(labels,[old,new]):
            es=[e for e in pool if e['onset_date'] in cal]
            years=Counter(e['winter_year'] for e in es)
            cover=Counter(d for e in pool for d in m.dates(e) if d in cal)
            overlaps=sum(e['onset_date'] in cal and a['retreat_date']>=e['onset_date'] for a,e in zip(pool,pool[1:]))
            nums=[years[y] for y in m.YEARS]
            for y in m.YEARS:
                annual.append(dict(rule=name,season=season,winter_year=y,events=years[y],
                    unique_days=sum(cal[d]==y for d in cover),valid_days=sum(z==y for z in cal.values())))
            lengths=[e['duration_days'] for e in es]
            stats.append(dict(rule=name,season=season,total_events=len(es),mean_frequency=mean(nums),sd_frequency=stdev(nums),
                mean_duration=mean(lengths),median_duration=median(lengths),min_duration=min(lengths),max_duration=max(lengths),
                mean_coldness=mean(e['coldness'] for e in es),mean_intensity=mean(e['intensity'] for e in es),
                mean_lag=mean(e['lag_to_coldest_days'] for e in es),unique_days=len(cover),valid_days=len(cal),
                coverage_pct=m.pct(len(cover),len(cal)),negative=sum(e['intensity']<0 for e in es),
                overlaps_retained=overlaps,shared_previous_candidate=sum(e['shared_onset'] for e in es),
                split_runs=sum(len(touching(pool,r))>1 for r in runs if set(r)&cal.keys()),
                zero_winters=nums.count(0)))
            if name==labels[1]:
                longest.extend(dict(season=season,rank=i,**e) for i,e in enumerate(sorted(es,key=lambda a:-a['duration_days'])[:10],1))
            if season=='DJF' and name==labels[0]:
                assert (len(es),len(cover),mean(nums))==(189,1031,4.5)
    m.save(R/'stage7_rule_b_comparison.csv',stats)
    m.save(R/'stage7_modified_rule_b_annual_counts.csv',annual)
    m.save(R/'stage7_modified_rule_b_longest.csv',longest)
    return annual


def plots(old,new,annual):
    colors=[blue,red]
    fig,ax=plt.subplots(figsize=(11,4))
    for i,(name,c) in enumerate(zip(labels,colors)):
        ax.plot(list(m.YEARS),[r['events'] for r in annual if r['rule']==name and r['season']=='DJF'],
                label=name,color=c,marker='os'[i],ms=5-i*2,ls=['-','--'][i])
    ax.set(title='Cold surge frequency by retreat rule',xlabel='Winter year (December year)',ylabel='DJF events',ylim=(-.5,11))
    ax.legend(ncol=2,frameon=False)
    finish(fig,'S7S-1_frequency')
    fig,axes=plt.subplots(1,3,figsize=(12,4.2),layout='constrained')
    for ax,k,title in zip(axes,['duration_days','coldness','intensity'],['Duration (days)','Coldness (°C)','Intensity (°C)']):
        bp=ax.boxplot([[float(e[k]) for e in pool if e['is_djf_onset']] for pool in (old,new)],patch_artist=True,
                      medianprops=dict(color='white',lw=2),flierprops=dict(markersize=3))
        for p,c in zip(bp['boxes'],colors):
            p.set_facecolor(c)
        ax.set_xticks([1,2],labels)
        ax.set_ylabel(title)
    fig.suptitle('DJF cold surge characteristics by retreat rule',fontsize=15)
    finish(fig,'S7S-2_characteristics')
    fig,axes=plt.subplots(2,1,figsize=(10,6),layout='constrained')
    ds=[date(1981,1,i) for i in range(6,24)]
    for ax,pool,name,c in zip(axes,[old,new],labels,colors):
        ax.plot(ds,[float(T[d]) for d in ds],'o-',color='#24354c',ms=4)
        ax.axhline(float(low),ls='--',color=red,lw=1)
        for j,e in enumerate([e for e in pool if ds[0]<=e['onset_date']<=ds[-1]]):
            s,b=e['onset_date'],e['retreat_date']
            ax.axvspan(s,b,color=c,alpha=.10+.13*j)
            ax.text(s, .93,f"Jan {s.day}–{b.day}  ·  {e['duration_days']} days",transform=ax.get_xaxis_transform(),color=c,weight='bold')
        ax.axvline(ds[8],ls=':',color='gray')
        ax.set(title=name,ylabel='Daily Tmin (°C)',ylim=(4,20))
        ax.xaxis.set_major_formatter(md.DateFormatter('%b %d'))
    fig.suptitle('January 1981   |   Recovery on Jan 14 remained below PR10 (11.5 °C)')
    finish(fig,'S7S-3_january1981')


if __name__=='__main__':
    old,new=events()
    plots(old,new,summarize(old,new))
