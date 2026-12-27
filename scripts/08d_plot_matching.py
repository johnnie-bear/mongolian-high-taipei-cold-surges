"""Stage 8 descriptive diagnostics, using only recorded cases."""
from importlib import import_module
from datetime import datetime
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

x=import_module('08b_match_high_and_cold_surges')
m,P,R,day,D=x.m,x.P,x.R,x.day,x.D
out=Path('figures/stage8')
out.mkdir(exist_ok=True)
highs={r['high_id']:r for r in m.read(P/'high_cold_surge_matching.csv')}
types=x.track.types[:-1]
colors=['#cb4138','#216cbc','#e3b324','#178158']
ink='#20364a'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'axes.edgecolor':'#bcc9d0','text.color':ink,'axes.labelcolor':ink,'font.size':11,
                     'ytick.color':ink,'xtick.color':ink,'axes.axisbelow':True,'pdf.fonttype':42})


def save(fig,name):
    for ext in ('png','pdf'):
        fig.savefig(out/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.2,
                    metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(fig)


def summary():
    for j,(field,title,label) in enumerate([
        ('track_duration_hours','Distribution of Mongolian High Track Duration','Elapsed hours from first to last point'),
        ('last_relative_hour','Last Tracked Time Relative to Day 0','Hours after peak')],1):
        fig,ax=plt.subplots(figsize=(9,4.3))
        for i,(kind,color) in enumerate(zip(types,colors)):
            vals=[int(h[field]) for h in highs.values() if h['track_type']==kind]
            ax.boxplot(vals,positions=[i],vert=False,widths=.45,patch_artist=True,showfliers=False,
                boxprops=dict(facecolor=color,alpha=.35,edgecolor=color),medianprops=dict(color=ink,lw=2))
            for v in set(vals):
                n=vals.count(v)
                ax.scatter([v]*n,i+(np.arange(n)-(n-1)/2)*.041,color=color,s=8)
        if j==2:
            ax.axvline(120,ls='--',color=ink,label='Day +5 (120 h)')
            ax.legend(loc='lower right',frameon=False)
        ax.set_yticks(range(4),types)
        ax.set_ylim(3.55,-.55)
        ax.set_xticks(range(0,260 if j==1 else 169,24))
        ax.set_xlabel(label+'   /   ADV clock, including 4 uncertain endpoints')
        ax.grid(axis='x',alpha=.25)
        ax.set_title(title,loc='left',weight='bold',pad=16)
        save(fig,'S8-'+str(j)+'_'+field)
    data=m.read(R/'stage8_matching_sensitivity.csv')
    for j,keys,title in [(3,'A','Cold Surge Occurrence Probability by Track Type'),
                         (4,'ABC','Sensitivity to Matching Windows')]:
        fig,ax=plt.subplots(figsize=(10,4.7))
        for k,code in enumerate(keys):
            selected=[r for r in data if r['method']==code and r['sample']==('available' if j==3 else 'common') and r['track_type']!='Total']
            vals=[float(r['percentage']) for r in selected]
            bars=ax.bar(np.arange(4)+(k-(len(keys)-1)/2)*.275,vals,width=.56 if j==3 else .25,
                        color=colors,hatch=['','///','...'][k],edgecolor='white')
            for b,r,v in zip(bars,selected,vals):
                ax.text(b.get_x()+b.get_width()/2,v+.7,f"{v:.1f}%\n{r['numerator']}/{r['denominator']}",
                        ha='center',fontsize=10 if j==3 else 8.5)
        ax.set_xticks(range(4),types)
        ax.set_ylim(0,54)
        ax.grid(axis='y',alpha=.22)
        ax.set_ylabel('Highs with a cold surge onset (%)')
        ax.set_title(title,loc='left',weight='bold',pad=16)
        if j==4:
            ax.legend(handles=[Patch(facecolor=ink,edgecolor='white',hatch=h,label=l) for h,l in
                       zip(['','///','...'],['A   Fixed (-2 to +5)','B   Track-limited','C   Post-peak (0 to +5)'])],
                       title='Common sample of 265 highs',loc='upper center',bbox_to_anchor=(.5,-.1),ncol=3,frameon=False)
        save(fig,'S8-3_probability' if j==3 else 'S8-4_sensitivity')


def examples():
    cases=[('1986-8','Onset inside track'),('1979-2','No onset'),('1980-6','Pre-peak onset'),
           ('1979-3','Track ends before day +5'),('1979-4','Onset after track ends'),
           ('1979-5','Two onsets'),('1993-7','Shared onset • first high'),('1993-8','Shared onset • second high')]
    days,t,q=m.load()
    temp=dict(zip(days,t))
    events=m.read(P/'cold_surges_modified_rule_b.csv')
    fig,axes=plt.subplots(4,2,figsize=(13,12))
    for ax,(hid,title) in zip(axes.flat,cases):
        h=highs[hid]
        z=day(h['date_taipei'])
        color=colors[types.index(h['track_type'])]
        start,end=[(datetime.fromisoformat(h['track_'+k+'_taipei']).replace(tzinfo=None)-datetime.fromisoformat(str(z))).total_seconds()/86400-.5 for k in ['start','end']]
        left,right=-7,12
        ns=list(range(left,right+1))
        vals=[float(temp[z+i*D]) for i in ns]
        ax.axvspan(-2.5,5.5,color='#deebf5')
        ax.axvline(0,color=ink,ls='--',lw=1)
        ax.axhline(float(q[0]),color='#bb462d',ls=':',lw=1.5)
        ax.plot(ns,vals,'o-',ms=3,color=ink)
        ax.plot([start,end],[.07]*2,color=color,transform=ax.get_xaxis_transform(),lw=5,solid_capstyle='butt')
        for e in events:
            a,b=[(day(e[k])-z).days for k in ['onset_date','retreat_date']]
            if a>right or b<left:
                continue
            ax.plot([a-.5,b+.5],[.15]*2,color='#7852ab',transform=ax.get_xaxis_transform(),lw=4,solid_capstyle='butt')
            ax.scatter(a,float(temp[z+a*D]),marker='D',color='#7852ab',s=32,zorder=5)
        ax.set(xlim=(left-.5,right+.5),ylim=(min(vals+[11.5])-5,max(vals+[11.5])+2),xticks=[-7,-4,-2,0,2,5,8,10,12])
        ax.grid(axis='y',alpha=.2)
        ax.set_title(title+'   /   '+hid+'   ·   '+str(z),loc='left',weight='bold',fontsize=11)
    fig.subplots_adjust(hspace=.44,top=.89,bottom=.07)
    fig.suptitle('Examples of Temporal Matching',weight='bold',fontsize=18,y=.978)
    fig.legend(handles=[Line2D([],[],color=ink,marker='o',label='Daily Tmin'),Line2D([],[],color=ink,ls='--',label='Day 0'),
        Patch(color='#deebf5',label='Fixed window'),Line2D([],[],color='#bb462d',ls=':',label='PR10'),
        Line2D([],[],color='#7852ab',marker='D',ls='',label='Onset'),Line2D([],[],color='#7852ab',lw=4,label='Duration'),
        tuple(Line2D([],[],color=c,lw=5) for c in colors)],labels=['Daily Tmin','Day 0','Fixed window','PR10','Onset','Duration','Track (by type)'],
        handler_map={tuple:matplotlib.legend_handler.HandlerTuple(ndivide=None)},ncol=7,frameon=False,loc='upper center',bbox_to_anchor=(.5,.949),fontsize=10)
    fig.supylabel('Taipei daily minimum temperature (°C)',x=.06)
    fig.supxlabel('Days from local peak date   /   daily values centered on each date',y=.013)
    save(fig,'S8-5_examples')


if __name__=='__main__':
    summary()
    examples()
