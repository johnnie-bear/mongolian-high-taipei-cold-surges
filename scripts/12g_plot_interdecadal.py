"""English figures 18–24 and S12. Display offsets never enter the models."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from matplotlib.lines import Line2D
from pathlib import Path
from importlib import import_module
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
m=import_module('12_build_annual_statistics')
X,Y=m.X,m.Y
d=pd.read_csv(m.annual)
x,y=d[X].to_numpy(),d[Y].to_numpy()
late=(d.period=='Late').astype(int).to_numpy()
years=d.winter_year.to_numpy()

out=Path('figures/stage12')
out.mkdir(exist_ok=True)
ink='#182E43'
teal='#007971'
purple='#70559B'
colors=['#D62728','#1F77B4','#D49A00','#2CA02C']
period=['#186BB0','#DF6817']
plt.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False,
 'axes.edgecolor':'#acbccb','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,
 'axes.titleweight':'bold','axes.titlelocation':'left','axes.titlepad':10,'legend.frameon':False,
 'pdf.fonttype':42,'axes.axisbelow':True,'grid.color':'#e0e8ee','grid.linewidth':.8})
def layout(r=1,c=1,w=11,h=6,top=.78,**kwargs):
    f,a=plt.subplots(r,c,figsize=(w,h),**kwargs)
    f.subplots_adjust(left=.10,right=.965,bottom=.105,top=top,hspace=.45,wspace=.27)
    return f,a
def save(f,key,title,note):
    f.text(.06,.973,title,va='top',fontsize=16,weight='bold')
    f.text(.06,.973-.37/f.get_figheight(),note,va='top',fontsize=10.5,color='#476582')
    for ext in ['pdf','png']:
        f.savefig(out/(key+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.25,
                  metadata={'CreationDate':None} if ext=='pdf' else None)
    plt.close(f)
def legend(f,labels=m.periods,cols=period):
    f.legend([Line2D([],[],color=c,marker=k,ls='',ms=8) for c,k in zip(cols,'o^')],labels,
             loc='upper left',bbox_to_anchor=(.053,.973-.62/f.get_figheight()),ncol=2)
def calendar(ax):
    ax.set_xticks([1979,1985,1990,1995,2000,2005,2010,2015,2020])
    ax.set_xlim(1978.3,2020.7)
    ax.grid(axis='y')
    ax.axvline(2001.5,ls='--',color='#8494a4',lw=1.2)
def series(key,title,keys,labels,cols,units):
    f,axs=layout(len(keys),h=2.38*len(keys)+1,top=.835,sharex=True)
    for i,(ax,k,label,color,unit) in enumerate(zip(axs,keys,labels,cols,units)):
        calendar(ax)
        ax.plot(years,d[k],'-o',color=color,ms=4.8,lw=1.6)
        means=d.groupby('period')[k].mean().values
        ax.hlines(means,[1978.5,2001.5],[2001.5,2020.5],lw=2,color=ink,ls=':')
        ax.set_title('('+chr(97+i)+')  '+label,fontsize=12)
        ax.set_title('Early  %.2f     Late  %.2f'%tuple(means),loc='right',fontsize=11,weight='normal')
        ax.set_ylabel(unit)
        ax.yaxis.set_major_locator(MaxNLocator(5,integer=unit!='°C'))
        if unit!='°C':
            ax.set_ylim(-.06*d[k].max(),1.09*d[k].max())
    axs[-1].set_xlabel('Winter year')
    save(f,key,title,'Dotted lines show period means. The dashed divider separates 1979–2001 (23 winters) and 2002–2020 (19 winters).')

def frequencies():
    series('Fig18_tracks','Interannual Variations in Mongolian High Frequency',
           ['n_'+k.lower() for k in m.tracks],m.tracks,colors,['Events']*4)
    series('Fig19_events','Interannual Variations in Cooling and Cold Surge Frequency',[X,m.primary[1],Y],
           ['Southward highs','Southward highs with cooling','Independent Taipei cold surges'],
           [colors[0],teal,purple],['Highs','Highs','Onsets'])
    series('Fig22_temperature','Interannual Variations in Extreme Low Temperature',
           ['mean_djf_tmin','minimum_djf_tmin','n_extreme_low_days'],
           ['Winter mean of daily minima','Winter minimum temperature','Days with daily minimum below 11.5 °C'],
           [teal,'#3264A0',purple],['°C','°C','Days'])
    s=m.load('interdecadal_summary')
    w=m.load('welch_ttest')
    f,ax=layout(w=12,h=6.3,top=.76)
    f.subplots_adjust(left=.245,right=.69)
    legend(f,['Early (23 winters)','Late (19 winters)'])
    for i,k in enumerate(m.primary):
        for j,r in enumerate(s[s.variable==k].itertuples()):
            pos=3-i+.14-.28*j
            ax.errorbar(r.mean,pos,xerr=[[r.mean-r.lower],[r.upper-r.mean]],fmt='o^'[j],color=period[j],ms=8,capsize=4,lw=2)
            ax.text(r.upper+.14,pos,f'{r.mean:.2f}',color=period[j],va='center',weight='bold')
        r=w.iloc[i]
        ax.text(1.05,3-i,f'{r.difference:+.2f}   [{r.lower:+.2f}, {r.upper:+.2f}]     {r.p_holm:.4f}',
                transform=ax.get_yaxis_transform(),va='center',family='monospace',fontsize=10)
    ax.text(1.05,1.02,'Late − Early  [95% CI]       Holm p',transform=ax.transAxes,weight='bold')
    ax.set(yticks=range(3,-1,-1),yticklabels=['Southward','Southward with cooling','All highs with cooling','Independent cold surges'],
           ylim=(-.55,3.55),xlim=(0,7),xlabel='Mean events per winter')
    ax.grid(axis='x')
    save(f,'Fig20_change','Interdecadal Changes in Event Frequency',
         'Dots show means with 95% t intervals. Differences use Welch intervals and Holm adjustment across four tests.')

def scatter():
    f,ax=layout(h=6.8,top=.75)
    legend(f,['Early (1979–2001)','Late (2002–2020)'])
    grid=np.linspace(0,7,150)
    fit=sm.OLS(y,sm.add_constant(x)).fit()
    pred=fit.get_prediction(sm.add_constant(grid)).summary_frame()
    ax.fill_between(grid,pred.mean_ci_lower.to_numpy(),pred.mean_ci_upper.to_numpy(),color='#dce6ee')
    ax.plot(grid,pred['mean'],color=ink,lw=2)
    offsets=d.groupby([X,Y]).cumcount()-(d.groupby([X,Y])[X].transform('size')-1)/2
    for i in [0,1]:
        mask=late==i
        ax.scatter((x+.15*offsets)[mask],y[mask],marker='o^'[i],color=period[i],s=84,edgecolor='white',lw=.9,zorder=4)
    ax.grid()
    ax.set(xlim=(-.45,7.45),ylim=(-.5,9.8),xticks=range(8),yticks=range(10),
           xlabel='Southward events per winter',ylabel='Independent cold surge events per winter')
    r=m.load('pearson_correlation').iloc[0]
    ax.text(.97,.95,f'ŷ = {fit.params[0]:.3f} {fit.params[1]:+.3f}x     •     r = {r.r:.3f}\nR² = {r.r2:.4f}     •     p = {r.p_raw:.4f}     •     n = {len(x)}',
            transform=ax.transAxes,ha='right',va='top',linespacing=1.7,bbox=dict(fc='white',ec='#cadae5',pad=8))
    save(f,'Fig21_relationship','Relationship Between Southward High Frequency and Taipei Cold Surge Frequency',
         'OLS line with 95% mean confidence band. Identical coordinates are separated horizontally for display only.')

def conditional():
    f,axs=layout(1,2,w=12,h=6.3,top=.73,sharey=True)
    f.subplots_adjust(wspace=.09)
    legend(f)
    t=m.load('conditional_probability')
    for ax,key,title in zip(axs,['cooling','cold_surge'],['(a)  Cooling','(b)  Cold surge onset']):
        labels=[]
        for i,r in enumerate(t[t.event==key].itertuples()):
            labels.append(f'{r.track}\n{r.early_n} / {r.late_n}')
            for j,q in enumerate(['early','late']):
                p,l,u=[100*getattr(r,q+'_'+v) for v in ['p','lower','upper']]
                ax.errorbar(i-.15+.3*j,p,yerr=[[p-l],[u-p]],fmt='o^'[j],ms=8,lw=2,capsize=5,color=period[j])
        ax.set(xticks=range(4),xticklabels=labels,ylim=(0,100),xlim=(-.52,3.52))
        ax.set_title(title)
        ax.grid(axis='y')
    axs[0].set_ylabel('Occurrence probability (%)')
    save(f,'Fig23_probability','Changes in Conditional Occurrence Probability',
         'Wilson 95% intervals. Numbers below each track give Early / Late high counts.')
    f,ax=layout(w=9,h=6.4)
    h=m.highs().query("track_type=='Southward'")
    boot=m.load('bootstrap_ci')
    rng=np.random.default_rng(42)
    labels=[]
    for i,label in enumerate(m.periods):
        v=h[h.period==label].D_A_anomaly
        labels.append(f'{label}   (n = {len(v)})')
        r=boot[(boot.variable=='D_A_anomaly')&(boot.contrast==label)].iloc[0]
        ax.boxplot(v,positions=[i],widths=.28,patch_artist=True,showfliers=False,boxprops=dict(facecolor=period[i],alpha=.18),
                   medianprops=dict(color=ink,lw=2))
        ax.scatter(i+rng.uniform(-.115,.115,len(v)),v,color=period[i],alpha=.65,s=24,zorder=3)
        ax.errorbar(i+.22,r.estimate,yerr=[[r.estimate-r.lower],[r.upper-r.estimate]],fmt='D',color=ink,capsize=5,lw=2)
        ax.text(i+.28,r.estimate,f'{r.estimate:.2f}',va='center',weight='bold')
    ax.axhline(0,color='#8c9aaa',ls='--')
    ax.grid(axis='y')
    ax.set(xticks=[0,1],xticklabels=labels,xlim=(-.42,1.53),ylabel='Cooling anomaly (°C)')
    save(f,'Fig24_magnitude','Changes in Southward Cooling Magnitude',
         'Points show highs. Boxes show quartiles and median. Diamonds show means with winter bootstrap 95% intervals.')

def other():
    s=m.load('detrended_series')
    f,axs=layout(2,h=7)
    for i,(ax,key) in enumerate(zip(axs,['observed','residual'])):
        calendar(ax)
        for j,k in enumerate([X,Y]):
            g=s[s.variable==k]
            ax.plot(years,g[key],'-o',ms=4,color=[colors[0],purple][j],label=['Southward','Cold surges'][j])
            if i==0:
                ax.plot(years,g.fitted,ls=':',color=[colors[0],purple][j])
        if i: ax.axhline(0,color=ink,lw=.8)
        r=m.load(['pearson_correlation','detrended_correlation'][i]).iloc[0]
        ax.set_title(['(a)  Original counts','(b)  Linear trend removed'][i]+f'     r = {r.r:.3f}     p = {r.p_raw:.4f}',fontsize=12)
        ax.set_ylabel(['Events','Residual (events)'][i])
    axs[-1].set_xlabel('Winter year')
    f.legend(*axs[0].get_legend_handles_labels(),ncol=2,loc='upper left',bbox_to_anchor=(.05,.89))
    save(f,'S12-1_detrended','Raw vs Detrended Correlation','Dotted lines show individual time trends. Partial correlation controls for winter year (39 df).')
    z=m.load('regression_diagnostics')
    f,axs=layout(2,2,w=12,h=8,top=.83)
    a,b,c,e=axs.flat
    a.scatter(z.fitted,z.residual,color=teal,alpha=.75)
    a.axhline(0,color=ink,ls='--')
    a.set(xlabel='Fitted events',ylabel='Residual')
    (q,v),(slope,inter,_)=stats.probplot(z.residual)
    b.scatter(q,v,color=teal)
    b.plot(q,q*slope+inter,color=ink)
    b.set(xlabel='Theoretical normal quantile',ylabel='Ordered residual')
    c.plot(years,z.residual,'o-',ms=4,color=teal)
    c.axhline(0,color=ink,ls='--')
    c.set(xlabel='Winter year',ylabel='Residual')
    e.vlines(years,0,z.cooks_d,color=ink,lw=2)
    e.axhline(4/len(d),ls='--',color=colors[0])
    for r in z[z.cook_flag].itertuples():
        e.text(r.winter_year,r.cooks_d+.004,str(r.winter_year),ha='center')
    e.set(xlabel='Winter year',ylabel="Cook’s distance",ylim=(0,z.cooks_d.max()*1.25))
    for ax,title in zip(axs.flat,['(a)  Residuals vs fitted','(b)  Normal Q–Q','(c)  Residual time series','(d)  Influence by winter']):
        ax.set_title(title,fontsize=12)
        ax.grid()
    save(f,'S12-2_diagnostics','Regression Diagnostics','Southward highs and independent cold surge onsets. Red line marks the Cook’s distance screening threshold of 4/n.')
    cols=['n_'+k.lower() for k in m.tracks]+[Y,'n_extreme_low_days','mean_djf_tmin']
    a=d[cols].corr()
    m.save('correlation_matrix',a.rename_axis('variable').reset_index())
    labels=m.tracks+['Cold surges','Low days','Mean Tmin']
    f,ax=layout(w=9,h=8,top=.84)
    im=ax.imshow(a,cmap='RdBu_r',vmin=-1,vmax=1)
    for i,j in np.ndindex(a.shape):
        v=a.iloc[i,j]
        ax.text(j,i,f'{v:.2f}',ha='center',va='center',color='white' if abs(v)>.55 else ink)
    ax.set(xticks=range(7),yticks=range(7),yticklabels=labels)
    ax.set_xticklabels(labels,rotation=35,ha='right')
    f.colorbar(im,ax=ax,shrink=.8,label='Pearson r')
    save(f,'S12-3_matrix','Correlation Matrix','First five variables: events per winter. Low days: days below 11.5 °C. Mean Tmin: °C.')
    t=m.load('leave_one_out')
    f,axs=layout(2,h=6.7)
    for ax,k,title,base in zip(axs,['r','slope'],['(a)  Pearson r','(b)  OLS slope'],[np.corrcoef(x,y)[0,1],stats.linregress(x,y).slope]):
        ax.plot(years,t[k],'o-',color=teal,lw=1.25,ms=4)
        ax.axhline(base,color=ink,ls='--')
        ax.set_title(title+f'     Range  {t[k].min():.3f} to {t[k].max():.3f}',fontsize=12)
        ax.grid()
    axs[-1].set_xlabel('Winter omitted')
    save(f,'S12-4_leave_one_out','Leave-one-winter-out Sensitivity','Each point uses 41 winters. Dashed lines give the full-sample estimates.')

if __name__=='__main__':
    frequencies()
    scatter()
    conditional()
    other()
