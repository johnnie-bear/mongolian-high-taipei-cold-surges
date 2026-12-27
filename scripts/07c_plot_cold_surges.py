"""Stage 7 diagnostics, fixed provisional Rule B, English labels."""
from importlib import import_module
from datetime import date
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

m=import_module('07_identify_cold_surges')
out=Path('figures/stage7')
out.mkdir(exist_ok=True)
blue,orange,ink,red,green='#24659b','#bf5424','#163148','#a62d55','#087567'
colors=[blue,orange]
names=['Original OR','Modified OR']
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
    'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':'#899aa5','axes.titleweight':'bold',
    'axes.titlepad':12,'pdf.fonttype':42,'axes.axisbelow':True,'axes.grid':True,
    'grid.color':'#e3e9ec','axes.grid.axis':'y'})
days,t,q=m.load()
low,warm=map(float,q[:2])
series={d:float(v) for d,v in zip(days,t) if v is not None}
orig=[r for r in m.read(m.P/'cold_surges_original_or.csv') if r['is_djf_onset']=='True']
mod=[e for e in orig if e['retained_modified_or']=='True']
removed=[e for e in orig if e not in mod]


def finish(fig,n,slug):
    for fmt in ('png','pdf'):
        fig.savefig(out/f'S7-{n}_{slug}.{fmt}',dpi=320,bbox_inches='tight',pad_inches=.17,
                    metadata={'CreationDate':None} if fmt=='pdf' else None)
    plt.close(fig)


def thresholds(ax,vals):
    for v,c,name in vals:
        ax.axvline(v,color=c,ls='--',lw=2,label=f'{name}  {v:g} °C')
    ax.legend(frameon=False,loc='upper right')


fig,ax=plt.subplots(figsize=(8.4,4.5))
x=[float(r['tmin']) for r in m.read(m.P/'taipei_winter_temperature.csv')]
ax.hist(x,bins=np.arange(3.75,26.5,.5),color=blue,ec='white',lw=.6)
ax.set(title='Distribution of Daily Minimum Temperature',xlabel='Daily minimum temperature (°C)',ylabel='Days')
ax.text(.02,.93,f'November–March\nN = {len(x):,} days',transform=ax.transAxes,va='top')
thresholds(ax,[(low,red,'PR10'),(warm,green,'PR20')])
finish(fig,1,'daily_minimum')

fig,ax=plt.subplots(figsize=(7.3,4.35))
bars=ax.bar(names,[len(orig),len(mod)],width=.53,color=colors)
ax.bar_label(bars,padding=5,fontsize=13,weight='bold')
ax.set(title='Comparison of Cold Surge Definitions',ylabel='DJF events across 42 winters',ylim=(0,len(orig)*1.24))
ax.text(1,len(orig)*.88,f'{1-len(mod)/len(orig):.2%} reduction',ha='center',color=orange,weight='bold')
finish(fig,2,'definitions')

fig,ax=plt.subplots(figsize=(12,4.3))
annual=m.read(m.R/'cold_surge_annual_counts.csv')
for name,color,marker in zip(names,colors,['o','s']):
    values=[int(r['events']) for r in annual if r['season']=='DJF' and r['rule']=='B' and r['method']==name]
    ax.plot(list(m.YEARS),values,label=name,color=color,marker=marker,ms=4,lw=1.6)
ax.set(xticks=list(range(1979,2020,4))+[2020],xlabel='Winter year (December year)',ylabel='DJF events',title='Annual Cold Surge Frequency',ylim=(-.5,15),xlim=(1978,2021))
ax.set_xticks(list(range(1979,2019,4))+[2020])
ax.legend(frameon=False,ncol=2,loc='upper left')
finish(fig,3,'annual_frequency')

fig,axes=plt.subplots(1,3,figsize=(12.6,4.6))
for ax,k,title,unit in zip(axes,['coldness','intensity','duration_days'],['(a) Coldness','(b) Intensity','(c) Duration'],['°C','°C','days']):
    boxes=ax.boxplot([[float(e[k]) for e in group] for group in [orig,mod]],patch_artist=True,
                    widths=.52,medianprops=dict(color='white',lw=2),flierprops=dict(markersize=4))
    for patch,c in zip(boxes['boxes'],colors):
        patch.set_facecolor(c)
    ax.set_xticks([1,2],names)
    ax.set(title=title,ylabel=title[4:]+' ('+unit+')')
fig.suptitle('Distribution of Cold Surge Characteristics',weight='bold',fontsize=15)
fig.tight_layout()
finish(fig,4,'characteristics')

fig,ax=plt.subplots(figsize=(8.2,4.5))
ax.hist([float(e['coldness']) for e in removed],bins=np.arange(11.25,18.6,.5),color=blue,edgecolor='white')
ax.set(title='Distribution of Minimum Temperature for Removed Events',
       xlabel='Event minimum temperature (°C)',ylabel='Removed DJF events',xlim=(10.8,20.5))
ax.yaxis.set_major_locator(MaxNLocator(integer=True))
thresholds(ax,[(low,red,'PR10'),(14,green,'Reference'),(17,orange,'Reference')])
ax.text(.96,.69,f'N = {len(removed)}',transform=ax.transAxes,ha='right')
finish(fig,5,'removed')

# Select actual records; keep coincident milestones visible on separate tracks.
examples=[]
for label,kind,flag in [('Low only · retained','low_only',True),
        ('Rapid drop only · later low','rapid_drop_only',True),
        ('Rapid drop only · removed','rapid_drop_only',False),('Both · retained','both',True)]:
    pool=[e for e in orig if e['trigger_type']==kind and (e in mod)==flag and e['coldest_count']=='1'
          and e['shared_onset']=='False' and e['winter_year']!='2015' and int(e['lag_to_coldest_days'])>=1
          and (kind!='rapid_drop_only' or not flag or int(e['days_to_extreme_low'])>1)]
    examples.append((label,min(pool,key=lambda e:(e['trigger_retreat_same_day']=='True',abs(int(e['duration_days'])-5)))))
examples.append(('Trigger and retreat criteria coincide',next(e for e in mod if e['event_id']=='B-1990-02-24')))
fig,axes=plt.subplots(5,1,figsize=(11,14))
fig.subplots_adjust(hspace=.83,top=.92,left=.125,right=.96,bottom=.055)
fig.suptitle('Examples of Cold Surge Identification',y=.99,fontsize=17,weight='bold')
for j,(ax,(label,e)) in enumerate(zip(axes,examples)):
    start=date.fromisoformat(e['onset_date'])
    length=int(e['duration_days'])
    x=np.arange(-4,length+4)
    y=[series[start+int(i)*m.DAY] for i in x]
    ax.axvspan(0,length-1,color='#dfebf4',alpha=.8,label='Event')
    ax.plot(x,y,'o-',ms=4,color=blue,label='Daily Tmin')
    for v,c,name in [(low,red,'PR10'),(warm,green,'PR20')]:
        ax.axhline(v,color=c,ls='--',lw=1.3,label=f'{name} {v:g} °C')
    ax.set_xticks(x,[(start+int(i)*m.DAY).strftime('%m/%d') for i in x],fontsize=9)
    ax.set_title(f'({chr(97+j)})  {label}    |    {start} to {e["retreat_date"]}',loc='left',fontsize=11)
    ax.set_ylabel('Tmin (°C)')
    ax.set_xlim(x[0]-.4,x[-1]+.4)
    ax.set_ylim(min(min(y),low)-1,max(max(y),warm)+1)
    milestones={}
    for day,name in [(0,'Onset'),(1,'Trigger'),(int(e['lag_to_coldest_days']),'Coldest'),(length-1,'Retreat')]:
        milestones.setdefault(day,[]).append(name)
    for day,labels in milestones.items():
        ax.text(day,-.24,'\n'.join(labels),transform=ax.get_xaxis_transform(),ha='center',va='top',
                fontsize=9,weight='bold',color=ink)
        ax.scatter(day,y[day+4],s=52,color=ink,edgecolor='white',zorder=4)
    print(label,e['event_id'])
fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.97),ncol=4,frameon=False)
fig.text(.5,.006,'Local calendar date (month/day)   •   Rule B',ha='center')
finish(fig,6,'examples')
