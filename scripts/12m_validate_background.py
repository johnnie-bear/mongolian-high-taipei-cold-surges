from importlib import import_module
import numpy as np
import pandas as pd
from scipy import stats
m=import_module('12i_background_temperature')
h=pd.read_csv(m.path,float_precision='round_trip')
y=h[m.target].to_numpy()
late=(h.period=='Late').to_numpy(int)

from pathlib import Path
from hashlib import sha256
import statsmodels.api as sm
from PIL import Image

def verify_draws(matrix):
    # Directly concatenate every sampled winter's high rows, including empty blocks.
    keys=m.metrics+m.rates
    a=np.column_stack([h[keys].to_numpy(),matrix])
    blocks={yr:np.flatnonzero(h.winter_year==yr) for yr in range(1979,2021)}
    assert len(blocks[1981])==0 and sum(map(len,blocks.values()))==115
    rng=np.random.default_rng(42)
    draws=[rng.integers(lo,hi,(10000,hi-lo)) for lo,hi in [(1979,2002),(2002,2021)]]
    assert np.any(draws[0]==1981)
    early,late_draw,without,with_onset=[],[],[],[]
    for first,second in zip(*draws):
        ix,jx=[np.concatenate([blocks[t] for t in sample]) for sample in [first,second]]
        early.append(a[ix].mean(0))
        late_draw.append(a[jx].mean(0))
        ids=np.r_[ix,jx]
        without.append(a[ids[y[ids]==0],:len(keys)].mean(0))
        with_onset.append(a[ids[y[ids]==1],:len(keys)].mean(0))
    e,l,u,v=map(np.asarray,[early,late_draw,without,with_onset])
    q={k:np.percentile(d,[2.5,97.5],axis=0).T for k,d in zip(
      ['Early','Late','Late-Early','Without','With','With-Without'],[e,l,l-e,u,v,v-u])}
    boot=m.load('bootstrap_ci')
    assert len(boot)==57 and (boot.valid==10000).all()
    for r in boot.itertuples():
        m.close([r.lower,r.upper],q[r.contrast][keys.index(r.variable)])
    tab=m.load('composite')
    for label in ['Early','Late','Late-Early']:
        cur=tab[tab.period==label] if label!='Late-Early' else m.load('composite_difference')
        m.close(cur[['lower','upper']],q[label][len(keys):])
    old=pd.read_csv(m.R/'stage12_bootstrap_ci.csv').query("track=='Southward'")
    for name,k,scale in [('D_A_anomaly','D_A_anomaly',1),('D_A_raw','D_A_raw',1),
                         ('cold_surge',m.target,100),('cooling',m.rates[0],100)]:
        for r in old[old.variable==name].itertuples():
            m.close([r.lower,r.upper],scale*q[r.contrast][keys.index(k)])
    print('570 paired bootstrap intervals verified')

def main():
    for stage in range(7,13):
        for line in (m.R/f'stage{stage}_sha256.txt').read_text().splitlines():
            digest,name=line.split(maxsplit=1)
            assert sha256(Path(name).read_bytes()).hexdigest()==digest,name
    assert h.high_id.nunique()==len(h)==115 and np.array_equal(np.bincount(y),[67,48])
    assert h.winter_year.nunique()==41 and np.array_equal(np.bincount(late),[48,67])
    assert np.array_equal(np.bincount(late,weights=y),[24,24])
    assert (h[m.metrics].notna()).all().all()
    for k in ['background','postpeak']:
        m.close(h[k+'_temperature'],h[k+'_climatology']+h[k+'_anomaly'])
    old=m.read('high_cooling_metrics').set_index('high_id').loc[h.high_id]
    assert np.array_equal(old[['D_A_raw','D_A_anomaly']],h[['D_A_raw','D_A_anomaly']])
    dec=m.load('climatology_decomposition').set_index('variable')
    for k,g in m.load('calendar_mix').groupby('variable'):
        m.close(g.between_month.sum()+g.within_month.sum(),dec.loc[k,'difference'])
    results=m.load('interdecadal_comparison').set_index('variable')
    for row in pd.read_csv(m.R/'stage12_southward_cooling_change.csv').itertuples():
        for k in ['t','df','p_raw','difference','lower','upper','hedges_g']:
            m.close(getattr(row,k),results.loc[row.variable,k])
    for name in ['interdecadal_comparison','cold_surge_background']:
        for _,g in m.load(name).groupby('family'):
            g=g.sort_values('p_raw')
            m.close(np.minimum(1,np.maximum.accumulate(g.p_raw*np.arange(len(g),0,-1))),g.p_holm)
            assert (g.bootstrap_zero==g.welch_zero).all()
    q=m.points()
    mats=[]
    for k,name in zip(['temperature','temperature_anomaly','delta_t24'],['temperature','anomaly','temperature_change']):
        mat=q.pivot(index='high_id',columns='relative_hour',values=k).loc[h.high_id,m.hours].to_numpy()
        if k=='delta_t24':
            m.close(mat[:,4:],mats[0][:,4:]-mats[0][:,:-4])
        else:
            assert mat.shape==(115,57)
        orig=pd.read_csv(m.R/f'stage9_{name}_composite.csv').query("track_type=='Southward' and group=='all'")
        m.close(mat.mean(0),orig.sort_values('relative_hour')['mean'])
        mats.append(mat)
    verify_draws(np.hstack(mats))
    for j,g in m.load('logistic_regression').groupby('model'):
        v=h.background_anomaly if j==3 else h.background_temperature
        z=sm.add_constant(v.to_numpy() if j==1 else np.c_[v,late])
        check=sm.Logit(y,z).fit(disp=False,tol=1e-12)
        np.testing.assert_allclose(check.params,g.beta,atol=1e-8)
        assert g.converged.all() and g.clusters.eq(41).all()
    figures=list(Path('figures/stage12_supplement').glob('*.png'))
    assert len(figures)==7
    for f in figures:
        with Image.open(f) as im:
            assert min(im.info['dpi'])>300
            im.verify()
        assert f.with_suffix('.pdf').read_bytes().startswith(b'%PDF')
    print('Stage 12 supplement checks passed')

if __name__=='__main__':
    main()
