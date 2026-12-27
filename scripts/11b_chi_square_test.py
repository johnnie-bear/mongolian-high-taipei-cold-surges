"""Pearson independence tests, cell contributions and residuals."""
from importlib import import_module
from scipy import stats
import numpy as np
m=import_module('11_occurrence_probability')
holm=import_module('10c_hypothesis_testing').holm


def chi(o):
    assert o.shape==(4,2) and np.issubdtype(o.dtype,np.integer) and (o>=0).all()
    n=o.sum()
    e=np.outer(o.sum(1),o.sum(0))/n
    assert e.min()>0
    d=o-e
    parts=d*d/e
    X=parts.sum()
    df=3
    p=stats.chi2.sf(X,df)
    lib=stats.chi2_contingency(o,correction=False)
    np.testing.assert_allclose([X,p,df],lib[:3],rtol=1e-12,atol=0)
    np.testing.assert_allclose(e,lib.expected_freq)
    v=np.sqrt(X/n)
    assert 0<=v<=1
    info=dict(n=n,events=o[:,0].sum(),chi2=X,df=df,critical=stats.chi2.ppf(.95,df),p_raw=p,
              cramers_v=v,min_expected=e.min(),below5=(e<5).sum(),below1=(e<1).sum())
    adj=d/np.sqrt(e*np.outer(1-o.sum(1)/n,1-o.sum(0)/n))
    cells=[dict(track_type=g,status=label,observed=o[i,j],expected=e[i,j],difference=d[i,j],
                contribution=parts[i,j],percent=100*parts[i,j]/X if X else None,
                pearson=d[i,j]/np.sqrt(e[i,j]),adjusted=adj[i,j])
           for i,g in enumerate(m.types) for j,label in enumerate(['event','no_event'])]
    return info,cells


def main():
    rows=list(m.read(m.path))
    tests,details=[],[]
    for name,key in m.outcomes.items():
        info,cells=chi(m.table(rows,key))
        tests.append(dict(event=name,**info))
        details.extend(dict(event=name,**r) for r in cells)
    holm(tests)
    for r in tests:
        r['decision']='Reject H0' if r['p_holm']<.05 else 'Fail to reject H0'
    m.save(m.file('chi_square'),tests)
    m.save(m.file('cell_residuals'),details)
    m.save(m.file('expected_frequencies'),[{k:r[k] for k in ['event','track_type','status','observed','expected']} for r in details])


if __name__=='__main__':
    main()
