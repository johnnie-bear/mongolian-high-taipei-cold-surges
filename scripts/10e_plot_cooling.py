"""Plot the fixed analysis. Use --diagnostics before hypothesis testing."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
m=import_module('10_cooling_metrics')
out=Path('figures/stage10')
out.mkdir(exist_ok=True)
colors=['#D62728','#1F77B4','#D49A00','#2CA02C']
ink='#182E43'
plt.rcParams.update({'font.size':12,'axes.spines.right':False,'axes.spines.top':False,
    'axes.edgecolor':'#bac6d0','axes.labelcolor':ink,'text.color':ink,'xtick.color':ink,'ytick.color':ink,
    'legend.frameon':False,'axes.titleweight':'bold','pdf.fonttype':42})
events=list(m.read(m.path))
data=[m.values(m.subset(events,g),m.primary) for g in m.types]
pos=np.arange(4)
labels=[f'{k}\n(n={len(y)})' for k,y in zip(m.types,data)]


def save(fig,name,title,sub):
    fig.text(.07,.965,title,weight='bold',fontsize=17,va='top')
    fig.text(.07,.901,sub,color='#496078',fontsize=11,va='top')
    for ext in ['png','pdf']:
        fig.savefig(out/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.21,
            metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(fig)


def single():
    fig,ax=plt.subplots(figsize=(11,6.4))
    fig.subplots_adjust(left=.09,right=.97,bottom=.14,top=.80)
    ax.set_xticks(pos,labels)
    return fig,ax


def zero(ax):
    ax.axhline(0,ls='--',color='#768795',lw=1,zorder=0)


def diagnostics():
    fig,ax=single()
    rng=np.random.default_rng(42)
    zero(ax)
    for i,(v,c) in enumerate(zip(data,colors)):
        ax.boxplot(v,positions=[i],widths=.4,patch_artist=True,showfliers=False,manage_ticks=False,
                   boxprops=dict(facecolor=c,alpha=.16,edgecolor=c),medianprops=dict(color=ink,lw=2))
        ax.scatter(i+rng.uniform(-.17,.17,len(v)),v,c=c,s=23,alpha=.55,edgecolors='none')
        ax.scatter(i,v.mean(),c=ink,marker='D',edgecolor='white',s=65,zorder=5)
    ax.set(xlim=(-.5,3.5),ylabel='Cooling magnitude (°C)')
    save(fig,'Fig8_distribution','Distribution of Cooling Magnitude by Track Type',
         'Method A anomalies   /   Diamond = mean     ·     Line = median     ·     Each dot represents one high')
    fig,axes=plt.subplots(2,4,figsize=(13,7.4),sharey='row',sharex='row')
    fig.subplots_adjust(left=.07,right=.98,top=.78,bottom=.1,hspace=.43,wspace=.15)
    for i,(v,c,k) in enumerate(zip(data,colors,m.types)):
        ax,q=axes[:,i]
        ax.hist(v,bins=np.arange(-14,17,2),color=c,alpha=.8,edgecolor='white')
        ax.axvline(0,color=ink,ls='--',lw=1)
        ax.set_title(f'{k} (n={len(v)})',fontsize=12)
        ax.set_xlabel('Cooling (°C)')
        (x,y),(s,b,_)=stats.probplot(v)
        q.plot(x,s*x+b,color=ink,lw=1)
        q.scatter(x,y,color=c,s=15,alpha=.8)
        q.set_xlabel('Normal quantile')
    axes[0,0].set_ylabel('Number of highs')
    axes[1,0].set_ylabel('Observed quantile (°C)')
    save(fig,'S10-1_diagnostics','Distribution and Normal Q-Q Diagnostics',
         'Method A anomalies   /   Common 2 °C bins and fitted normal reference lines')


def load(key):
    return list(m.read(m.output(key)))


def estimates(ax,key,offset=0,method='boot',open_marker=False):
    for i,c in enumerate(colors):
        r=next(r for r in boot if r['metric']==key and r['group1']==m.types[i] and not r['group2'])
        v,l,u=[float(r[k]) for k in ['estimate',method+'_lower',method+'_upper']]
        ax.errorbar(i+offset,v,yerr=[[v-l],[u-v]],fmt='o',ms=9,color=c,mfc='white' if open_marker else c,
                    mew=1.8,elinewidth=2.2,capsize=6)
        if offset==0:
            ax.annotate(f'{v:.2f}',(i,u),xytext=(0,9),textcoords='offset points',ha='center',weight='bold')


def compare(key,name,title,subtitle,legend,first='boot'):
    fig,ax=single()
    ax.set(ylabel='Mean cooling magnitude (°C)',ylim=(-1.25,5.25),xlim=(-.55,3.55))
    zero(ax)
    estimates(ax,key,-.11,first,True)
    estimates(ax,m.primary,.11)
    ax.legend(handles=[Line2D([],[],color=ink,marker='o',ls='',mfc=fc,label=lab)
        for fc,lab in zip(['white',ink],legend)],ncol=2,loc='upper center')
    save(fig,name,title,subtitle)


def forest():
    fig,ax=plt.subplots(figsize=(12,5.4))
    fig.subplots_adjust(left=.262,right=.665,bottom=.17,top=.715)
    ax.set(xlim=(-1.3,4.5),ylim=(-.6,2.6),xlabel='Mean difference (°C)')
    ax.set_yticks([2,1,0],['Southward − '+k for k in m.types[1:]])
    ax.axvline(0,ls='--',lw=1,color='#738191')
    for i,r in enumerate(load('welch_ttest')[:3]):
        d,l,u,p=[float(r[k]) for k in ['mean_difference','ci_lower','ci_upper','p_holm']]
        ax.errorbar(d,2-i,xerr=[[d-l],[u-d]],fmt='o',color=ink,capsize=6,lw=2.3,ms=9)
        for x,s in zip([1.055,1.545],[f'{d:.2f}  [{l:.2f}, {u:.2f}]',f'{p:.4g}']):
            ax.text(x,2-i,s,transform=ax.get_yaxis_transform(),va='center')
    for x,s in zip([1.055,1.545],['Difference [95% CI]','Holm p']):
        ax.text(x,2.59,s,transform=ax.get_yaxis_transform(),weight='bold')
    save(fig,'Fig10_forest','Pairwise Differences in Mean Cooling Magnitude',
         'Method A anomalies   /   Individual Welch 95% intervals and two-sided p-values adjusted across three primary comparisons')


def bars():
    fig,ax=single()
    ax.set_ylim(0,115)
    ax.set_ylabel('Percentage of highs')
    ax.yaxis.set_major_formatter(PercentFormatter(100))
    for j,(key,lab) in enumerate([('raw_cooling','Actual cooling'),('cold_surge_occurred','Cold surge onset')]):
        for i,(c,r) in enumerate(zip(colors,occ)):
            v=float(r[key+'_pct'])
            x=i+(j-.5)*.36
            ax.bar(x,v,width=.315,color=c if not j else 'white',edgecolor=c,hatch='////' if j else '',lw=1.6)
            ax.text(x,v+1.7,f"{v:.1f}%\n{r[key]}/{r['total']}",ha='center',fontsize=10)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=ink,label='Actual cooling'),Patch(facecolor='white',hatch='////',edgecolor=ink,
              label='Cold surge onset')],ncol=2,loc='upper center')
    save(fig,'Fig11_occurrence','Cooling Occurrence and Cold Surge Occurrence',
         'All tracks: 200/269 highs with lower mean air temperature and 111/269 with a cold surge onset in the matching window.')


def definitions():
    fig,axes=plt.subplots(1,3,figsize=(13,6.2),sharey=True)
    fig.subplots_adjust(left=.07,right=.985,top=.74,bottom=.21,wspace=.13)
    for ax,letter,desc in zip(axes,'ABC',['48 h mean difference','Background minus minimum','−12 h minus +12 h']):
        ax.set_title(f'({letter.lower()})  Method {letter}\n{desc}',fontsize=12)
        zero(ax)
        estimates(ax,'D_'+letter+'_anomaly')
        ax.set_xticks(pos,m.types,rotation=32,ha='right',fontsize=10)
        ax.set(xlim=(-.5,3.5),ylim=(-1.2,8.3))
    axes[0].set_ylabel('Mean cooling magnitude (°C)')
    save(fig,'Fig12_definitions','Cooling Magnitude under Different Definitions',
         'Temperature anomalies and 95% winter block bootstrap intervals   /   Method B selects minima. Method C is exploratory.')


def raw():
    fig,axes=plt.subplots(1,2,figsize=(12,6))
    fig.subplots_adjust(left=.07,right=.98,top=.72,bottom=.2,wspace=.22)
    for j,ax in enumerate(axes):
        for i,(r,c) in enumerate(zip(occ,colors)):
            for k,label in enumerate(['raw','anomaly']):
                x=i+(k-.5)*.36
                if j:
                    v=float(r[label+'_cooling_pct'])
                else:
                    v=float(next(t['mean'] for t in load('cooling_summary') if t['track_type']==m.types[i] and t['metric']=='D_A_'+label))
                ax.bar(x,v,width=.31,facecolor=c if k==0 else 'white',edgecolor=c,hatch='////' if k else '',lw=1.6)
                ax.text(x,v+(.06 if not j else 1.3),f'{v:.1f}%' if j else f'{v:.2f}',ha='center',fontsize=9)
        ax.set_title(['(a)  Mean cooling (°C)','(b)  Highs with positive cooling (%)'][j],fontsize=12)
        ax.set_xticks(pos,m.types,rotation=25,ha='right',fontsize=11)
        ax.set_ylim(0,[3.8,100][j])
    save(fig,'S10-3_raw','Raw Temperature vs Temperature Anomaly',
         'Solid bars: raw air temperature     /     Striped bars: local-hour anomaly     ·     Both use Method A')


if __name__=='__main__':
    diagnostics()
    if '--diagnostics' not in sys.argv:
        boot=load('bootstrap_ci')
        occ=load('cooling_occurrence')[1:]
        fig,ax=single()
        zero(ax)
        ax.set(ylabel='Mean cooling magnitude (°C)',ylim=(-1.15,4.5),xlim=(-.5,3.5))
        estimates(ax,m.primary)
        save(fig,'Fig9_mean','Mean Cooling Magnitude and 95% Confidence Intervals',
             'Method A anomalies   /   Winter block bootstrap, 10,000 resamples of 42 winters')
        compare(m.primary,'Fig9_intervals','Mean Cooling Magnitude and 95% Confidence Intervals',
            'Method A anomalies   /   Conventional and whole-winter uncertainty estimates',["Student’s t","Winter block bootstrap"],'t')
        forest()
        bars()
        definitions()
        compare('alternative_anomaly','S10-2_background','Sensitivity to Background Period',
            'Mean anomaly difference and 95% winter block bootstrap intervals   /   Post-peak period fixed at [0, 48) h',
            ['Alternative [−72, −24) h','Primary [−120, −72) h'])
        raw()
