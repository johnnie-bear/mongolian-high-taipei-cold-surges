"""Stage 11 English figures, conventional and winter-block uncertainty."""
from importlib import import_module
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter,NullLocator
import numpy as np
m=import_module('11_occurrence_probability')
out=Path('figures/stage11')
out.mkdir(exist_ok=True)
ink='#182E43'
colors=['#D62728','#1F77B4','#D49A00','#2CA02C']
titles=['Cooling','Cold surge onset']
plt.rcParams.update({'font.size':11.5,'axes.spines.right':False,'axes.spines.top':False,
    'axes.edgecolor':'#bac6d0','axes.labelcolor':ink,'text.color':ink,'xtick.color':ink,'ytick.color':ink,
    'legend.frameon':False,'axes.titleweight':'bold','pdf.fonttype':42,'axes.titlepad':12})
probs=m.load('probability_summary')
cells=m.load('cell_residuals')
pairs=m.load('pairwise_proportions')
xx=np.arange(4)


def save(fig,name,title,note):
    fig.text(.08,.97,title,weight='bold',fontsize=17,va='top')
    fig.text(.08,.905,note,color='#496078',fontsize=11,va='top')
    for ext in ['png','pdf']:
        fig.savefig(out/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.21,
                    metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(fig)


def legend(fig,names,marks):
    fig.legend(handles=[Line2D([],[],ls='',marker=c,mfc=ink if i!=1 else 'white',mec=ink,ms=8,label=n)
            for i,(n,c) in enumerate(zip(names,marks))],ncol=len(names),loc='upper center',bbox_to_anchor=(.52,.867))


def dot(ax,x,rec,ci,c,j,mark):
    p,l,u=[float(rec[k])*100 for k in ['proportion',ci+'_lower',ci+'_upper']]
    ax.errorbar(x,p,yerr=[[p-l],[u-p]],color=c,fmt=mark,mfc='white' if j==1 else c,
                ms=8,mew=1.8,elinewidth=2,capsize=5)
    return p,l,u


def occurrence():
    fig,ax=plt.subplots(figsize=(11.7,7))
    fig.subplots_adjust(left=.09,right=.97,bottom=.1,top=.78)
    legend(fig,titles,'os')
    for i,g in enumerate(m.types):
        for j,event in enumerate(m.outcomes):
            r=next(t for t in probs if t['track_type']==g and t['event']==event)
            x=i+(j-.5)*.39
            p,l,u=dot(ax,x,r,'boot',colors[i],j,'os'[j])
            ax.annotate(f"{p:.1f}%\n{r['events']}/{r['n']}",(x,l if j or u>86 else u),
                     xytext=(0,-8 if j or u>86 else 8),textcoords='offset points',
                     va='top' if j or u>86 else 'bottom',ha='center',fontsize=10)
    ax.set(xticks=xx,xticklabels=m.types,xlim=(-.54,3.54),ylim=(0,100),ylabel='Occurrence probability (%)')
    ax.yaxis.set_major_formatter(PercentFormatter(100))
    save(fig,'Fig13_occurrence','Cooling and Cold Surge Occurrence by Track Type',
         'Percentage of highs with each outcome   /   95% winter block bootstrap intervals, 10,000 paired resamples')


def heat():
    fig,axes=plt.subplots(1,2,figsize=(11.6,6.3),sharey=True)
    fig.subplots_adjust(left=.165,right=.871,bottom=.11,top=.756,wspace=.11)
    for j,(ax,event) in enumerate(zip(axes,m.outcomes)):
        rr=[r for r in cells if r['event']==event]
        vals=np.array([float(r['adjusted']) for r in rr]).reshape(4,2)
        im=ax.imshow(vals,cmap='RdBu_r',vmin=-4.6,vmax=4.6,aspect='auto')
        ax.set(xticks=[0,1],xticklabels=['Event','No event'],yticks=xx,yticklabels=m.types)
        ax.set_title('('+('ab'[j])+')  '+titles[j])
        for k,r in enumerate(rr):
            ax.text(k%2,k//2,f"{r['observed']}   /   {float(r['expected']):.2f}",ha='center',va='center',
                color='white' if abs(float(r['adjusted']))>3 else ink,weight='bold',fontsize=12)
    fig.colorbar(im,cax=fig.add_axes([.898,.11,.016,.646]),label='Adjusted standardized residual')
    save(fig,'Fig14_frequencies','Observed and Expected Frequencies',
         'Observed / expected counts   ·   Red indicates more highs than expected under independence, blue indicates fewer.')


def forest(ratio=False):
    fig,axes=plt.subplots(1,2,figsize=(13,6),sharey=True)
    fig.subplots_adjust(left=.206,right=.975,top=.738,bottom=.16,wspace=.15)
    for j,(ax,event) in enumerate(zip(axes,m.outcomes)):
        ax.set_title('('+('ab'[j])+')  '+titles[j])
        if ratio:
            ax.set_xscale('log')
            ax.set_xlim(.4,2.8)
            ax.set_xticks([.5,.75,1,1.5,2,2.5],['0.5','0.75','1','1.5','2','2.5'])
            ax.xaxis.set_minor_locator(NullLocator())
        else:
            ax.set_xlim(-30,60)
        ax.axvline(1 if ratio else 0,color='#697e93',lw=1.2,ls='--')
        ax.set(ylim=(-.52,2.75),xlabel='Occurrence ratio (log scale)' if ratio else 'Difference (percentage points)')
        ax.set_yticks([2,1,0],['Southward '+('/ ' if ratio else '− ')+k for k in m.types[1:]])
        keys=['rr','rr_lower','rr_upper'] if ratio else ['rd_pp','newcombe_lower_pp','newcombe_upper_pp']
        for i,r in enumerate([r for r in pairs if r['event']==event and r['family']=='primary']):
            mid,l,u=[float(r[k]) for k in keys]
            ax.errorbar(mid,2-i,xerr=[[mid-l],[u-mid]],fmt='os'[j],ms=8,mfc=ink if j==0 else 'white',
                        color=ink,capsize=5,lw=2,mew=1.6)
            desc=f'{mid:.2f}  [{l:.2f}, {u:.2f}]' if ratio else f"{mid:+.2f} pp   ·   Holm p = {float(r['p_holm']):#.4g}" if float(r['p_holm'])<1 else f'{mid:+.2f} pp   ·   Holm p = 1.000'
            ax.text(.5,2.25-i,desc,ha='center',transform=ax.get_yaxis_transform(),fontsize=10.5,
                    bbox=dict(fc='white',ec='none',pad=1))
    if ratio:
        save(fig,'S11-1_ratios','Risk Ratio for Cooling and Cold Surge Occurrence',
             'Southward / comparison group   ·   Individual 95% log-scale intervals. Ratios describe observed proportions.')
    else:
        save(fig,'Fig15_differences','Pairwise Differences in Occurrence Probability',
             'Newcombe–Wilson 95% intervals   /   Two-sided pooled z tests with Holm adjustment within each set of three comparisons')


def strength():
    fig,ax=plt.subplots(figsize=(11.8,5))
    fig.subplots_adjust(left=.185,right=.955,top=.75,bottom=.2)
    ax.set(yticks=[1,0],yticklabels=titles,xlim=(0,.62),ylim=(-.55,1.55),xlabel="Cramér’s V")
    for j,r in enumerate(m.load('chi_square')):
        v=float(r['cramers_v'])
        ax.barh(1-j,v,height=.38,facecolor=ink if not j else 'white',edgecolor=ink,hatch='////' if j else '')
        ax.text(v+.012,1-j,f"V = {v:.4f}\nχ²(3) = {float(r['chi2']):.4f}    p = {float(r['p_raw']):.4g}",va='center')
    save(fig,'Fig16_strength','Association Between Track Type and Event Occurrence',
         'Descriptive comparison of association strengths   /   Raw p-values from separate Pearson tests')


def sensitivity():
    fig,ax=plt.subplots(figsize=(12,7))
    fig.subplots_adjust(left=.085,right=.97,bottom=.1,top=.775)
    legend(fig,['A   Fixed (−2 to +5)','B   Track-limited','C   Post-peak (0 to +5)'],'os^')
    rows=m.load('matching_sensitivity')
    for i,g in enumerate(m.types):
        for j,method in enumerate('ABC'):
            r=next(s for s in rows if s['sample']=='available' and s['track_type']==g and s['method']==method)
            x=i+(j-1)*.268
            p,l,u=dot(ax,x,r,'wilson',colors[i],j,'os^'[j])
            ax.annotate(f"{p:.1f}%\n{r['events']}/{r['n']}",(x,u),xytext=(0,8),textcoords='offset points',ha='center',fontsize=9.5)
    ax.set(xticks=xx,xticklabels=m.types,xlim=(-.5,3.5),ylim=(0,80),ylabel='Highs with a cold surge onset (%)')
    ax.yaxis.set_major_formatter(PercentFormatter(100))
    save(fig,'Fig17_windows','Sensitivity to Cold Surge Matching Windows',
         'Wilson 95% intervals and available denominators   /   Four uncertain endpoints are excluded only from the track-limited window.')


def extra(contribution):
    fig,axes=plt.subplots(1,2,figsize=(12.7,6.6),sharey=True)
    fig.subplots_adjust(left=.08,right=.985,top=.76 if contribution else .71,bottom=.18,wspace=.09)
    for j,(ax,event) in enumerate(zip(axes,m.outcomes)):
        ax.set_title('('+('ab'[j])+')  '+titles[j])
        ax.set_xticks(xx,m.types,rotation=21,ha='right')
        ax.set_xlim(-.5,3.5)
        ax.set_ylim(0,52 if contribution else 100)
        ax.yaxis.set_major_formatter(PercentFormatter(100))
        for i,g in enumerate(m.types):
            if contribution:
                pct=sum(float(r['percent']) for r in cells if r['event']==event and r['track_type']==g)
                ax.bar(i,pct,facecolor=colors[i] if not j else 'white',edgecolor=colors[i],hatch='///' if j else '',width=.6)
                ax.text(i,pct+1,f'{pct:.1f}%',ha='center')
            else:
                r=next(r for r in probs if r['event']==event and r['track_type']==g)
                for z,k in enumerate(['wald','wilson','boot']):
                    dot(ax,i+(z-1)*.2,r,k,colors[i],z,'os^'[z])
    if contribution:
        axes[0].set_ylabel('Share of total chi-square (%)')
        save(fig,'S11-3_contributions','Contribution to Pearson Chi-square',
             'Each bar sums the event and non-event cells. Shares total 100% within each panel, with different chi-square totals.')
    else:
        axes[0].set_ylabel('Occurrence probability (%)')
        legend(fig,['Normal approximation','Wilson score','Winter block bootstrap'],'os^')
        save(fig,'S11-2_intervals','Comparison of Proportion Confidence Intervals',
             'Individual 95% intervals for the same proportions. Winter resampling retains shared observations within each winter.')


if __name__=='__main__':
    occurrence()
    heat()
    forest()
    strength()
    sensitivity()
    forest(True)
    extra(False)
    extra(True)
