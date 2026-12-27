"""Stage 9 trajectory statistics. Run from project root, with 09c helper."""
from collections import defaultdict
from importlib import import_module
import numpy as np

a=import_module('09_temperature_anomaly')
boot=import_module('09c_composite_bootstrap')
P,R,H,types,keys=a.P,a.R,a.TAU,a.TYPES,a.KEYS
windows={'full':np.ones(len(H),bool),'focus':(H>=-48)&(H<=120)}
background=(H>=-120)&(H< -72)


def minimum(y,mask):
    value=y[mask].min()
    times=H[mask & np.isclose(y,value,atol=1e-11,rtol=0)]
    return dict(minimum=value,hour=times[0],day=times[0]/24,hours='|'.join(map(str,times)))


def matrix():
    rows=list(a.read(P/'high_relative_temperature_anomaly.csv'))
    data={k:np.array([float(r[k]) for r in rows]).reshape(269,57)
          for k in keys+['anomaly_31','within_actual_track']}
    assert all(np.isfinite(v).all() for v in data.values())
    return rows[::57],data


def individuals(meta,X):
    rows=[]
    for i,r in enumerate(meta):
        d={k:r[k] for k in ['high_id','winter_year','track_type','cold_surge_occurred','onset_group']}
        for k in keys[:2]:
            y=X[k][i]
            d['background_'+k]=y[background].mean()
            for name,mask in windows.items():
                d.update({name+'_'+k+'_'+f:v for f,v in minimum(y,mask).items()})
            d['cooling_'+k]=d['background_'+k]-d['focus_'+k+'_minimum']
        rows.append(d)
    a.save(P/'high_temperature_characteristics.csv',rows)
    return rows


def statistics(x,years,w):
    n=np.isfinite(x).sum(0)
    mean=x.mean(0)
    sd=x.std(0,ddof=1)
    se=sd/np.sqrt(n)
    q1,med,q3=np.percentile(x,[25,50,75],axis=0)
    half=se*np.array([boot.critical(int(i)-1) for i in n])
    lo,hi,b=boot.interval(x,years,w)
    for j,h in enumerate(H):
        yield dict(relative_hour=h,relative_day=h/24,n=len(x),n_valid=n[j],n_winters=len(set(years)),
            mean=mean[j],median=med[j],variance=sd[j]**2,standard_deviation=sd[j],standard_error=se[j],
            q25=q1[j],q75=q3[j],t_ci_lower=mean[j]-half[j],t_ci_upper=mean[j]+half[j],
            bootstrap_ci_lower=lo[j],bootstrap_ci_upper=hi[j],bootstrap_valid=b[j])


def main():
    meta,X=matrix()
    people=individuals(meta,X)
    years=np.array([int(r['winter_year']) for r in meta])
    tags=np.array([r['track_type'] for r in meta])
    matched=np.array([int(r['cold_surge_occurred']) for r in meta])
    timing=np.array([r['onset_group'] for r in meta])
    w=boot.weights()
    files=defaultdict(list)
    def add(name,mask,key,group='all'):
        for s in statistics(X[key][mask],years[mask],w):
            row=dict(track_type=kind,group=group,variable=key,**s)
            files[name].append(row)
            t=s['t_ci_upper']-s['t_ci_lower']
            b=s['bootstrap_ci_upper']-s['bootstrap_ci_lower']
            files['confidence_interval_comparison'].append(dict(**row,t_width=t,bootstrap_width=b,width_difference=b-t))
    for kind in ['All']+types:
        g=tags==kind if kind!='All' else np.ones(len(tags),bool)
        n=g.sum()
        for key,name in zip(keys,['temperature','anomaly','temperature_change','anomaly_change']):
            add(name+'_composite',g,key)
            y=X[key][g]
            for window,mask in windows.items():
                ext=minimum(y.mean(0),mask)
                files['composite_characteristics'].append(dict(track_type=kind,window=window,variable=key,n=n,
                    **ext,mean_individual_minimum=y[:,mask].min(1).mean(),
                    max_cooling=-ext['minimum'] if key in keys[2:] else None,
                    **{'day_'+str(i):y[:,H==24*i].mean() for i in [-2,0,1,2,3,5]}))
        for k in ['background_temperature','background_temperature_anomaly','focus_temperature_minimum',
                  'focus_temperature_anomaly_minimum','cooling_temperature','cooling_temperature_anomaly']:
            v=np.array([r[k] for r,keep in zip(people,g) if keep])
            q1,q3=np.percentile(v,[25,75])
            files['cooling_summary'].append(dict(track_type=kind,variable=k,n=n,mean=v.mean(),median=np.median(v),
                standard_deviation=v.std(ddof=1),q25=q1,q75=q3,iqr=q3-q1,minimum=v.min(),maximum=v.max()))
        for j,h in enumerate(H):
            a15=X[keys[1]][g,j].mean()
            a31=X['anomaly_31'][g,j].mean()
            base=dict(track_type=kind,relative_hour=h,relative_day=h/24,n=n)
            files['climatology_sensitivity'].append(dict(**base,mean_15=a15,mean_31=a31,difference=a31-a15))
            count=int(X['within_actual_track'][g,j].sum())
            files['tracking_availability'].append(dict(**base,n_tracked=count,percent_tracked=100*count/n,
                n_temperature_valid=np.isfinite(X[keys[0]][g,j]).sum()))
        if kind!='All':
            for match,label in [(1,'matched'),(0,'unmatched')]:
                add('cold_surge_comparison',g&(matched==match),keys[1],label)
        if kind=='Southward':
            for label in a.TIMING:
                for key in keys[1:3]:
                    add('southward_timing_comparison',g&(timing==label),key,label)
    for k in ['All']+types:
        main=[r for r in files['confidence_interval_comparison'] if r['track_type']==k
              and r['variable']=='temperature_anomaly' and r['group']=='all']
        senses=[r for r in files['climatology_sensitivity'] if r['track_type']==k]
        diff=np.array([r['difference'] for r in senses])
        files['sensitivity_summary'].append(dict(track_type=k,n=main[0]['n'],times=len(main),
            t_mean_width=np.mean([r['t_width'] for r in main]),
            bootstrap_mean_width=np.mean([r['bootstrap_width'] for r in main]),
            max_abs_width_difference=max(abs(r['width_difference']) for r in main),
            bootstrap_wider=sum(r['width_difference']>0 for r in main),
            climatology_mean_abs_difference=abs(diff).mean(),climatology_max_abs_difference=abs(diff).max(),
            **{f'{key}_{field}':v for key in ('mean_15','mean_31')
               for field,v in minimum(np.array([r[key] for r in senses]),windows['full']).items()}))
    for name,rows in files.items():
        a.save(R/('stage9_'+name+'.csv'),rows)
    print('Bootstrap valid range',min(r['bootstrap_valid'] for r in files['confidence_interval_comparison']),boot.REPS)


if __name__=='__main__':
    main()
