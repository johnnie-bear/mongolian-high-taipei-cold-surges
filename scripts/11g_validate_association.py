"""Independent reconstruction of estimates, winter draws, multiplicity and integrity checks."""
from collections import Counter
from hashlib import sha256
from importlib import import_module
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy import stats

m=import_module('11_occurrence_probability')
check_holm=import_module('10f_validate_cooling').closed_bonferroni
close=np.testing.assert_allclose


def resample(rows):
    winters=np.array([int(r['winter_year']) for r in rows])
    blocks={y:np.where(winters==y)[0] for y in range(1979,2021)}
    assert all(len(block) for block in blocks.values())
    groups=np.array([m.types.index(r['track_type']) for r in rows])
    events=np.array([[int(r[key]) for r in rows] for key in m.outcomes.values()])
    def evaluate(ids):
        ans=[]
        for event in events:
            t=np.bincount(2*groups[ids]+event[ids],minlength=8).reshape(4,2)
            p=t[:,1]/t.sum(1)
            expected=np.outer(t.sum(1),t.sum(0))/len(ids)
            v=np.sqrt(np.sum((t-expected)**2/expected)/len(ids))
            ans.extend([event[ids].mean(),*p,*[100*(x-y) for x,y in combinations(p,2)],v])
        return ans+[ans[11]-ans[23]]
    draws=np.random.default_rng(42).choice(list(blocks),size=(10000,42))
    sample=np.array([evaluate(np.concatenate([blocks[y] for y in ys])) for ys in draws])
    boot=m.load('bootstrap_ci')
    assert len(boot)==25 and all(int(r['valid'])==10000 for r in boot)
    close([float(r['estimate']) for r in boot],evaluate(np.arange(len(rows))),atol=1e-10,rtol=0)
    close(np.percentile(sample,[2.5,97.5],axis=0),
          [[float(r['boot_'+k]) for r in boot] for k in ['lower','upper']],atol=1e-10,rtol=0)
    print('Winter sizes',min(map(len,blocks.values())),max(map(len,blocks.values())),
          'winters per type',[len(set(winters[groups==i])) for i in range(4)])


def main():
    for stage in [8,9,10]:
        lines=(m.R/f'stage{stage}_sha256.txt').read_text().splitlines()
        for line in lines:
            digest,name=line.split(maxsplit=1)
            assert sha256(Path(name).read_bytes()).hexdigest()==digest,name
        print('Stage',stage,'verified',len(lines))
    rows=list(m.read(m.path))
    assert len(rows)==len({r['high_id'] for r in rows})==269
    overlaps=[(a['high_id'],b['high_id']) for a,b in combinations(rows,2)
              if max(a['window_start'],b['window_start'])<=min(a['window_end'],b['window_end'])]
    ids=Counter(i for r in rows for i in r['matched_event_ids'].split('|') if i)
    for r in rows:
        assert (r['shared_cold_surge_flag']=='True')==any(ids[i]>1 for i in r['matched_event_ids'].split('|'))
        assert (r['multiple_cold_surges_flag']=='True')==('|' in r['matched_event_ids'])
    print('A pairs, highs',len(overlaps),len(set().union(*overlaps)),'unique, shared',len(ids),sum(x>1 for x in ids.values()),
          'shared, multiple highs',*[sum(r[k]=='True' for r in rows) for k in ['shared_cold_surge_flag','multiple_cold_surges_flag']])
    tests=m.load('chi_square')
    models=m.load('cluster_adjusted_tests')
    pairs=m.load('pairwise_proportions')
    for family in [tests,models]:
        check_holm(family,'p_holm')
    for t,x in zip(tests,[[101,15,47,37],[48,10,36,17]]):
        event=t['event']
        obs=np.column_stack([x,np.array([115,27,83,44])-x])
        assert np.array_equal(obs,m.table(rows,m.outcomes[event]))
        entries=m.load('contingency_'+event)
        assert np.array_equal([[int(r[k]) for k in ('event','no_event','total')] for r in entries],
                              np.c_[np.vstack([obs,obs.sum(0)]),[115,27,83,44,269]])
        chi,p,df,e=stats.chi2_contingency(obs,correction=False)
        assert df==int(t['df'])==3 and 0<=float(t['cramers_v'])<=1
        close([chi,p,np.sqrt(chi/269)],[float(t[k]) for k in ('chi2','p_raw','cramers_v')])
        for axis in (0,1):
            close(e.sum(axis),obs.sum(axis))
        cells=[r for r in m.load('cell_residuals') if r['event']==event]
        close([float(r['expected']) for r in cells],e.ravel())
        close([float(r['contribution']) for r in cells],((obs-e)**2/e).ravel())
        close([sum(float(r[k]) for r in cells) for k in ('contribution','percent')],[chi,100])
        subset=[r for r in pairs if r['event']==event]
        check_holm(subset,'p_holm_six')
        for f in ['primary','exploratory']:
            check_holm([r for r in subset if r['family']==f],'p_holm')
    for r in m.load('probability_summary'):
        w=stats.binomtest(int(r['events']),int(r['n'])).proportion_ci(method='wilson')
        close(w,[float(r['wilson_lower']),float(r['wilson_upper'])])
    windows=m.load('window_tests')
    assert [(int(r['n']),int(r['events'])) for r in windows]==[(269,111),(265,81),(269,74),(265,110),(265,81),(265,74)]
    for items,prefix in [(windows,'cluster_'),(models,'')]:
        for r in items:
            assert r[prefix+'converged']=='True' and int(r[prefix+'rank'])==4
            assert float(r[prefix+'min_eigenvalue'])>0 and int(r[prefix+'clusters'])==42
    resample(rows)
    summary=[]
    def add(row,event,method,stat,df,effect):
        summary.append(dict(variable=event,method=method,statistic=row[stat],df=df,
                            p_raw=row['p_raw'],p_holm=row['p_holm'],effect=effect,decision=row['decision']))
    for r in m.read(m.R/'stage10_welch_ttest.csv'):
        if r['family']=='primary':
            add(r,'D_A_anomaly S - '+r['group2'],'Welch t','t',r['df'],'g='+r['hedges_g'])
    for r in tests:
        add(r,r['event'],'Pearson chi-square','chi2',3,'V='+r['cramers_v'])
    for r,t in zip(models,tests):
        add(r,r['event'],'Winter Wald F','F','(3,41)','Marginal V='+t['cramers_v'])
    for r in pairs:
        if r['family']=='primary':
            add(r,r['event']+' S - '+r['group2'],'Pooled z','z','NA','RD pp='+r['rd_pp'])
    m.save(m.file('research_summary'),summary)
    print('Stage 11 checks passed')


if __name__=='__main__':
    main()
