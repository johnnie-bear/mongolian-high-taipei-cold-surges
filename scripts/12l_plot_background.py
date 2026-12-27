"""Seven Southward figures. All intervals and contrasts come from saved tables."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from pathlib import Path
from importlib import import_module
import numpy as np
import pandas as pd
from scipy import stats
m=import_module('12i_background_temperature')
h=pd.read_csv(m.path,float_precision='round_trip')
y=h[m.target].to_numpy()
late=(h.period=='Late').to_numpy(int)

out=Path('figures/stage12_supplement')
out.mkdir(exist_ok=True)
ink='#182E43'
colors=['#186BB0','#DF6817']
shade=['#DFECE5','#EEE7F5']
plt.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False,
 'axes.edgecolor':'#acbccb','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,
 'axes.titleweight':'bold','axes.titlelocation':'left','axes.titlepad':10,'legend.frameon':False,
 'pdf.fonttype':42,'axes.axisbelow':True,'grid.color':'#e0e8ee','grid.linewidth':.8})

def layout(rows,cols,w,height,head=1.5,**kw):
    f,a=plt.subplots(rows,cols,figsize=(w,height),**kw)
    f.subplots_adjust(left=.1,right=.973,bottom=.8/height,top=1-head/height,hspace=.42,wspace=.32)
    return f,a

def save(f,name,title,subtitle,handles=None):
    top=.98
    ht=f.get_figheight()
    f.text(.055,top,title,fontsize=16,va='top',weight='bold')
    f.text(.055,top-.36/ht,subtitle,fontsize=10.5,va='top',color='#45627d')
    if handles:
        f.legend(handles=handles,loc='upper left',bbox_to_anchor=(.047,top-.59/ht),ncol=len(handles),fontsize=10)
    for ext in ['pdf','png']:
        f.savefig(out/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.23,
                  metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(f)

def lines():
    return [Line2D([],[],color=c,lw=2.5,label=l) for c,l in zip(colors,['Early  1979–2001  (48)','Late  2002–2020  (67)'])]

def evolution(diff):
    tab=m.load('composite_difference' if diff else 'composite')
    f,axs=layout(2,1,11.5,8,1.66,sharex=True)
    for i,(ax,key) in enumerate(zip(axs,['temperature','temperature_anomaly'])):
        sub=tab[tab.variable==key]
        ax.set_title(['(a)  Air temperature','(b)  Temperature anomaly'][i],fontsize=12)
        for a,c in zip([-5,0],shade):
            ax.axvspan(a,a+2,fc=c,zorder=-3)
        ax.axvline(0,ls='--',lw=1.2,color=ink)
        if i or diff:
            ax.axhline(0,color=ink,lw=.9)
        ax.grid(axis='y')
        ax.set(xlim=(-7,7),xticks=range(-7,8),ylabel='Difference (°C)' if diff else ['Temperature (°C)','Anomaly (°C)'][i])
        for j,g in enumerate([sub] if diff else [sub[sub.period==p] for p in m.periods]):
            c='#26677D' if diff else colors[j]
            ax.fill_between(g.relative_day.to_numpy(),g.lower.to_numpy(),g.upper.to_numpy(),color=c,alpha=.17,lw=0)
            ax.plot(g.relative_day,g['difference' if diff else 'mean'],color=c,lw=2.2)
    axs[-1].set_xlabel('Days relative to Mongolian High peak')
    handles=[Patch(fc=c,label=l) for c,l in zip(shade,['Background  [−5, −3)','Post-peak  [0, 2)'])]
    if diff:
        save(f,'S12-5_difference','Early and Late Composite Temperature Difference',
             'Late minus Early. Shaded bands show pointwise 95% winter bootstrap intervals for the difference.',handles)
    else:
        save(f,'Fig25_evolution','Interdecadal Changes in Southward Temperature Evolution',
             'Six-hourly means with pointwise 95% winter bootstrap intervals. The dashed line marks the peak.',lines()+handles)

def boxes(grouped):
    rng=np.random.default_rng(42)
    f,axs=layout(1 if grouped else 2,2,11,5.5 if grouped else 9,1.28)
    labels=['Without onset','With onset'] if grouped else m.periods
    keys=m.primary[::2] if grouped else m.primary
    palette=['#486581','#08786F'] if grouped else colors
    for i,(ax,key) in enumerate(zip(axs.flat,keys)):
        names=[]
        for j,label in enumerate(labels):
            v=h.loc[(y if grouped else late)==j,key]
            names.append(f'{label}  (n = {len(v)})')
            ax.boxplot(v,positions=[j],widths=.48,patch_artist=True,showfliers=False,
                       boxprops=dict(facecolor=palette[j],alpha=.18),medianprops=dict(color=ink,lw=1.6))
            ax.scatter(j+rng.uniform(-.18,.18,len(v)),v,color=palette[j],alpha=.67,s=19,edgecolor='white',lw=.3,zorder=3)
            ax.scatter(j,v.mean(),marker='D',color=ink,edgecolor='white',s=68,zorder=4)
            ax.text(j+.275,v.mean(),f'{v.mean():.2f}',fontsize=10,va='center',weight='bold',bbox=dict(fc='white',ec='none',pad=1.2))
        ax.set(xticks=[0,1],xticklabels=names,xlim=(-.46,1.65),ylabel='°C')
        ax.grid(axis='y')
        if 'anomaly' in key:
            ax.axhline(0,ls='--',lw=1,color='#7c8e9b')
        ax.set_title('('+chr(97+i)+')  '+key.replace('_',' ').replace('postpeak','post-peak').capitalize(),fontsize=12)
    if grouped:
        save(f,'S12-6_onset','Background Temperature With and Without Cold Surges',
            'Groups use a new onset on days −2 to +5. Diamonds mark means. Points show all 115 Southward highs.')
    else:
        save(f,'Fig26_distributions','Interdecadal Comparison of Background and Post-peak Temperatures',
            'Points show individual Southward highs. Boxes show quartiles and medians. Diamonds mark means.')

def discussion():
    tab=m.load('bootstrap_ci').query("analysis=='period'")
    f,axs=layout(1,3,12,5.6,1.4)
    for i,(ax,k,title,unit,bounds) in enumerate(zip(axs,['background_temperature','D_A_anomaly',m.target],
             ['(a)  Background','(b)  Cooling magnitude','(c)  Cold surge onset'],
             ['Air temperature (°C)','Anomaly decrease (°C)','Matched highs (%)'],[(15.5,19.5),(0,5),(0,100)])):
        for j,label in enumerate(m.periods):
            r=tab[(tab.variable==k)&(tab.contrast==label)].iloc[0]
            v,l,u=np.array([r.estimate,r.lower,r.upper])*(100 if i==2 else 1)
            ax.errorbar(j,v,yerr=[[v-l],[u-v]],fmt='o^'[j],ms=9,color=colors[j],lw=2.2,capsize=7,capthick=2)
            ax.text(j,u+.045*np.ptp(bounds),f'{v:.1f}%' if i==2 else f'{v:.2f}',weight='bold',ha='center',color=colors[j])
        ax.set_title(title,fontsize=12)
        ax.set(xlim=(-.5,1.5),xticks=[0,1],xticklabels=['Early\nn = 48','Late\nn = 67'],ylabel=unit,ylim=bounds)
        ax.grid(axis='y')
    save(f,'Fig27_discussion','Background Temperature, Cooling Magnitude and Cold Surge Occurrence',
         'Southward highs in 1979–2001 and 2002–2020. Each panel has its own scale. Intervals use 10,000 winter resamples.')

def logistic():
    f,(a,b)=layout(2,1,10.8,7,1.38,sharex=True,gridspec_kw={'height_ratios':[3,1]})
    f.subplots_adjust(hspace=.12)
    tab=m.load('estimated_probability')
    bins=np.arange(10,25)
    for i,label in enumerate(m.periods):
        g=tab[tab.period==label]
        a.plot(g.temperature,100*g.probability,color=colors[i],lw=2.3)
        a.fill_between(g.temperature.to_numpy(),100*g.lower.to_numpy(),100*g.upper.to_numpy(),color=colors[i],alpha=.16,lw=0)
        num,_=np.histogram(h.loc[late==i,'background_temperature'],bins)
        b.bar(bins[:-1]+.30+i*.40,num,width=.38,color=colors[i])
    a.set(ylim=(0,100),ylabel='Estimated probability (%)')
    b.set(xlim=(10,24),xticks=np.arange(10,25),xlabel='Background temperature (°C)',ylabel='Highs')
    for ax in [a,b]: ax.grid(axis='y')
    save(f,'S12-7_probability','Estimated Probability of Cold Surge Occurrence as a Function of Background Temperature',
         'Model 2 with pointwise 95% winter-cluster intervals. Lines stop at observed limits. Counts use 1 °C bins.',lines())

def monthly():
    f,axs=layout(1,2,11.5,5.8,1.6,sharey=True)
    tab=m.load('monthly_distribution')
    f.subplots_adjust(wspace=.08)
    for i,ax in enumerate(axs):
        for j,label in enumerate(m.periods):
            g=tab[(tab.period==label)&(tab.clock==['utc_month','local_month'][i])].iloc[:3+i]
            bars=ax.bar(np.arange(len(g))-.19+.38*j,g.percentage,width=.36,color=colors[j])
            ax.bar_label(bars,labels=[str(v) for v in g.n],padding=3,fontsize=10)
        ax.set(xticks=np.arange(3+i),xticklabels=['Dec','Jan','Feb','Mar'][:3+i],ylim=(0,50))
        ax.set_title(['(a)  Peak month in UTC','(b)  Peak month in Taipei (UTC+8)'][i],fontsize=12)
        ax.grid(axis='y')
    axs[0].set_ylabel('Share of period total (%)')
    save(f,'S12-8_months','Monthly Distribution of Southward Events',
         'Labels give event counts. Two February peaks fall on 1 March in Taipei. Winter assignments are unchanged.',lines())

if __name__=='__main__':
    evolution(False)
    boxes(False)
    discussion()
    evolution(True)
    boxes(True)
    logistic()
    monthly()
