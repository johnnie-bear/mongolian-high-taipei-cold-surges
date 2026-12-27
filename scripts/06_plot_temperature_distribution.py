"""Figure 1. Read computed thresholds, never predefined cutoffs."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator, FormatStrFormatter

SIZE=(17,5.95)
DPI=360
BIN=0.5
BLUE='#3779aa'
INK='#142e46'
GRID='#dae3eb'
ZERO='#7b8895'
COLORS={'PR10':'#a42e5c','PR20':'#00765d','D48':'#bd4b08','R24':'#713d9d'}
LINE=2.0
STYLE={'font.family':'DejaVu Sans','font.size':11,'axes.labelsize':12,
       'axes.titlesize':14,'axes.titleweight':'bold','axes.titlepad':14,
       'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8194a5',
       'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'text.color':INK,
       'pdf.fonttype':42,'figure.facecolor':'white','axes.facecolor':'white'}
TITLE='Statistical Distributions of Wintertime Temperature and Temperature Changes in Taipei'
PANELS=[('Tmin','Daily Minimum Temperature'),('D48','48-h Temperature Decrease'),
        ('R24','24-h Temperature Increase')]
FONTS={'title':18,'subtitle':12,'legend':11,'count':10.5}
MARGINS=dict(left=.055,right=.99,bottom=.155,top=.68,wspace=.27)
BASE=Path('figures/Fig01_temperature_distributions')


def main():
    with open('data/processed/taipei_winter_temperature.csv') as f:
        data=list(csv.DictReader(f))
    with open('results/cold_surge_thresholds.csv') as f:
        limits=list(csv.DictReader(f))
    plt.rcParams.update(STYLE)
    fig,axes=plt.subplots(1,3,figsize=SIZE)
    fig.subplots_adjust(**MARGINS)
    fig.suptitle(TITLE,y=.962,fontsize=FONTS['title'],weight='bold')
    years=sorted({r['winter_year'] for r in data})
    fig.text(.5,.844,f'November–March   •   {years[0]}/{int(years[0])+1} to {years[-1]}/{int(years[-1])+1}   •   {len(years)} winters   •   Bin width {BIN:g} °C',
             ha='center',fontsize=FONTS['subtitle'],color='#47627b')
    with open('results/fig01_density_check.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['variable','n','bin_width_c','bins','area'])
        for letter,ax,(key,label) in zip('abc',axes,PANELS):
            x=np.array([float(r['tmin' if key=='Tmin' else key]) for r in data])
            x=x[np.isfinite(x)]
            # Half-bin offsets center zero and keep 0.1-degree observations off edges.
            edges=np.arange(np.floor(x.min()/BIN)-.5,np.ceil(x.max()/BIN)+1.5)*BIN
            density,edges,_=ax.hist(x,bins=edges,density=True,color=BLUE,edgecolor='white',linewidth=.48)
            area=density@np.diff(edges)
            assert abs(area-1)<1e-12
            w.writerow([key,len(x),BIN,len(density),area])
            ax.set_axisbelow(True)
            ax.grid(axis='y',color=GRID,linewidth=.65)
            if key!='Tmin':
                ax.axvline(0,color=ZERO,lw=1)
            for r in limits:
                if r['variable']!=key:
                    continue
                v=float(r['threshold_c'])
                pr=r['percentile']
                ax.axvline(v,color=COLORS[pr if key=='Tmin' else key],lw=LINE,ls=(0,(4,2)),
                           label=f'{pr} = {v:.1f} °C',ymax=.80)
            ax.set_ylim(0,density.max()*1.34)
            ax.set_xlim(edges[0],edges[-1])
            ax.set_title(f'({letter})  {label}',loc='left',color=INK)
            ax.set_xlabel(label+' (°C)',labelpad=10)
            ax.set_ylabel('Probability Density (°C⁻¹)',labelpad=8)
            ax.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
            ax.yaxis.set_major_locator(MaxNLocator(6))
            ax.legend(loc='upper left',frameon=False,fontsize=FONTS['legend'])
            ax.text(.975,.945,f'N = {len(x):,}',ha='right',va='center',transform=ax.transAxes,fontsize=FONTS['count'])
    for ext in ('png','pdf'):
        fig.savefig(BASE.with_suffix('.'+ext),dpi=DPI)
    plt.close(fig)


if __name__=='__main__':
    main()
