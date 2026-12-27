"""English, print-ready Stage 9 diagnostics and presentation variant."""
from importlib import import_module
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

b=import_module('09b_temperature_composite')
a=b.a
out=Path('figures/stage9')
out.mkdir(exist_ok=True)
ink='#182E43'
colors=['#D62728','#1F77B4','#D49A00','#2CA02C']
x=b.H/24
xlabel='Days relative to Mongolian High peak'
an='Temperature anomaly (°C)'
change='24-hour temperature change (°C)'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.right':False,
 'axes.spines.top':False,'axes.edgecolor':'#bac6d0','axes.labelcolor':ink,'text.color':ink,
 'xtick.color':ink,'ytick.color':ink,'axes.titleweight':'bold','pdf.fonttype':42,
 'legend.frameon':False,'axes.titlelocation':'left','axes.titlepad':9,'lines.linewidth':2.2})


def data(name,kind,group='all',variable=None):
    rows=[r for r in a.read(a.R/('stage9_'+name+'.csv')) if r['track_type']==kind and
          r.get('group','all')==group and (not variable or r['variable']==variable)]
    assert [int(r['relative_hour']) for r in rows]==list(b.H)
    return rows


def col(rows,key):
    return np.array([float(r[key]) for r in rows])


def line(ax,r,c,label,ci=True,style='-',key='mean'):
    y=col(r,key)
    ax.plot(x,y,style,color=c,label=label+' (n='+r[0]['n']+')')
    if ci:
        ax.fill_between(x,col(r,'bootstrap_ci_lower'),col(r,'bootstrap_ci_upper'),color=c,alpha=.15,lw=0)
    return y


def setup(ax,zero=True):
    ax.set_xlim(-7,7)
    ax.set_xticks(range(-7,8))
    ax.tick_params(length=3,labelsize=10)
    ax.axvline(0,color='#71818f',ls='--',lw=1.2,zorder=0)
    if zero:
        ax.axhline(0,color='#82909b',ls='--',lw=1,zorder=0)


def save(fig,name,title,subtitle):
    fig.text(.085,.963,title,fontsize=17,weight='bold',va='top')
    fig.text(.085,.908,subtitle,fontsize=10.5,va='top',color='#506779')
    for ext in ('png','pdf'):
        fig.savefig(out/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.2,
                    metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(fig)


def single(name,table,title,ylabel,note,ci=False):
    fig,ax=plt.subplots(figsize=(11,6.2))
    fig.subplots_adjust(left=.085,right=.975,bottom=.135,top=.755)
    setup(ax,table not in ['temperature_composite','tracking_availability'])
    for kind,c in zip(b.types,colors):
        line(ax,data(table,kind),c,kind,ci,key='percent_tracked' if table=='tracking_availability' else 'mean')
    ax.legend(ncol=4,loc='lower center',bbox_to_anchor=(.5,1.015),fontsize=10.5)
    ax.set(xlabel=xlabel,ylabel=ylabel)
    if table=='anomaly_composite':
        ax.set_ylim(-4.4,3.5)
    save(fig,name,title,note)


def panels(mode):
    fig,axes=plt.subplots(2,2,figsize=(12,8.2),sharex=True,sharey=True)
    fig.subplots_adjust(left=.085,right=.98,top=.79,bottom=.115,hspace=.29,wspace=.1)
    for i,(ax,kind,c) in enumerate(zip(axes.flat,b.types,colors)):
        setup(ax)
        r=data('anomaly_composite',kind)
        title=f"({'abcd'[i]})  {kind}   ·   n={r[0]['n']}"
        ax.set_title(title,fontsize=12)
        if mode==3:
            y=line(ax,r,c,kind)
            j=y.argmin()
            ax.scatter(x[j],y[j],s=48,c=c,zorder=4,edgecolors='white')
            ax.annotate(f'{y[j]:.2f} °C at {b.H[j]:+d} h',(x[j],y[j]),xytext=(-36,-18),
                        textcoords='offset points',ha='right',fontsize=10,weight='bold',bbox=dict(fc='white',ec='none',pad=1.5))
            ax.set_ylim(-4.85,3.6)
        elif mode==5:
            for g,label,color,ls in [('matched','With onset','#174F99','-'),('unmatched','No onset','#B54A19','--')]:
                line(ax,data('cold_surge_comparison',kind,g),color,label,True,ls)
            ax.legend(loc='lower left',ncol=2,fontsize=9,columnspacing=1)
            ax.set_ylim(-8.4,5)
        else:
            r=data('climatology_sensitivity',kind)
            ax.plot(x,col(r,'mean_15'),color=c,label='15 days')
            ax.plot(x,col(r,'mean_31'),color=ink,ls='--',lw=1.55,label='31 days')
            ax.set_ylim(-4.6,3)
    fig.supxlabel(xlabel,y=.035,fontsize=12)
    fig.supylabel(an,x=.02,fontsize=12)
    if mode==3:
        save(fig,'Fig3_panels','Temperature Anomaly Composites by Track Type',
             'Dots mark the lowest composite means. Shading shows pointwise 95% winter block bootstrap intervals.')
    elif mode==5:
        save(fig,'Fig5_onset','Temperature Anomalies With and Without Cold Surges',
             'Groups use onset dates from day −2 through +5. Shading shows pointwise 95% winter block bootstrap intervals.')
    else:
        save(fig,'S9-1_sensitivity','Climatology Window Sensitivity',
             'Solid color: 15-day normal     /     Dashed navy: 31-day normal     ·     Both use the same local hour.')


def heat():
    meta,X=b.matrix()
    y=X[b.keys[1]]
    lim=np.ceil(abs(y).max())
    fig,axes=plt.subplots(4,1,figsize=(11,11),sharex=True,gridspec_kw={'height_ratios':[115,27,83,44]})
    fig.subplots_adjust(left=.16,right=.86,top=.845,bottom=.09,hspace=.16)
    for ax,k in zip(axes,b.types):
        z=y[[r['track_type']==k for r in meta]]
        n=len(z)
        im=ax.pcolormesh(np.arange(-7.125,7.13,.25),np.arange(n+1)+.5,z,vmin=-lim,vmax=lim,cmap='RdBu_r')
        ax.set_ylim(n+.5,.5)
        ax.set_yticks([1,n])
        ax.set_ylabel(k+'\nn='+str(n),rotation=0,ha='right',va='center',labelpad=10,fontsize=10,weight='bold')
        ax.set_xticks(range(-7,8))
        ax.axvline(0,color=ink,lw=1.25,ls='--')
        ax.tick_params(labelsize=9)
    fig.colorbar(im,cax=fig.add_axes([.889,.205,.018,.52]),label=an)
    axes[-1].set_xlabel(xlabel)
    save(fig,'Fig4_heatmap','Individual Temperature Anomalies',
         'One row per high, ordered by peak time within each track type. Earliest cases appear at the top.')


def timing():
    fig,axes=plt.subplots(2,1,figsize=(11,8),sharex=True)
    fig.subplots_adjust(left=.085,right=.975,bottom=.1,top=.775,hspace=.32)
    for ax,key,title,unit in zip(axes,b.keys[1:3],['(a)  Temperature anomaly','(b)  24-hour temperature change'],['Anomaly (°C)','Change (°C)']):
        setup(ax)
        ax.set_title(title,fontsize=12)
        ax.set_ylabel(unit)
        for g,label,c,ls in zip(a.TIMING,['Pre-peak onset only','Onset day 0 to +5','No onset in window'],
                ['#99264D','#1162A1','#50836B'],['-','--','-.']):
            line(ax,data('southward_timing_comparison','Southward',g,key),c,label,True,ls)
    fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.52,.876),ncol=3,fontsize=10)
    axes[1].set_xlabel(xlabel)
    save(fig,'Fig7_southward','Southward Temperature Evolution by Cold Surge Timing',
         'Groups use local calendar dates. Curves align to exact peaks with pointwise 95% winter block bootstrap intervals.')


if __name__=='__main__':
    single('Fig1_temperature','temperature_composite','Composite Evolution of Taipei Air Temperature',
           'Air temperature (°C)','Observed air temperature at six-hour intervals, aligned to each peak.')
    for ci in [True,False]:
        single('Fig2_anomaly' if ci else 'Fig2_clean','anomaly_composite','Composite Evolution of Taipei Temperature Anomalies',
               an,'Shading shows pointwise 95% winter block bootstrap intervals (10,000 resamples).' if ci else
               'Relative to the 42-winter local-hour climatology, smoothed over 15 days.',ci)
    panels(3)
    heat()
    panels(5)
    single('Fig6_change','temperature_change_composite','Composite 24-hour Temperature Change',change,
           'Negative values indicate cooling over the preceding 24 hours. Positive values indicate warming.')
    timing()
    panels(31)
    single('S9-2_tracking','tracking_availability','Tracking Availability Relative to Day 0',
           'Highs still tracked (%)','Track coverage from ADV indices, including four uncertain endpoints. Temperature coverage is 100%.')
