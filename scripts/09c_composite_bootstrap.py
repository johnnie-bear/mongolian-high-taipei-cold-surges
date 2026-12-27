"""Shared winter draws, event-weighted means and reference t critical values."""
from functools import lru_cache
from math import lgamma,log,pi,exp
import numpy as np

SEED=42
REPS=10000


def weights():
    draws=np.random.default_rng(SEED).integers(0,42,(REPS,42))
    return np.array([np.bincount(y,minlength=42) for y in draws],dtype=float)


def interval(x,years,w):
    # Group totals and counts are sufficient to repeat every selected trajectory.
    membership=(np.arange(1979,2021)[:,None]==years).astype(float)
    valid=np.isfinite(x)
    num=w@(membership@np.where(valid,x,0.))
    den=w@(membership@valid.astype(float))
    estimates=np.divide(num,den,out=np.full_like(num,np.nan),where=den>0)
    lower,upper=np.nanpercentile(estimates,[2.5,97.5],axis=0)
    return lower,upper,(den>0).sum(0)


@lru_cache(None)
def critical(df):
    """Invert the t CDF at .975 by quadrature over [0,x] and bisection."""
    nodes,w=np.polynomial.legendre.leggauss(64)
    norm=exp(lgamma((df+1)/2)-lgamma(df/2)-log(pi*df)/2)
    lo,hi=0.,16.
    for _ in range(60):
        x=(lo+hi)/2
        t=x*(nodes+1)/2
        area=x/2*norm*np.dot(w,(1+t*t/df)**(-(df+1)/2))
        if area<.475:
            lo=x
        else:
            hi=x
    return (lo+hi)/2


if __name__=='__main__':
    assert np.all(weights().sum(1)==42)
    assert abs(critical(9)-2.262157162798205)<1e-10
    print('Winter weights and t quantile OK')
