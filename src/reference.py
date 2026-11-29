"""Offline exact reference. No network, no trust in construction provenance."""
import json, re, sys, hashlib, time
from pathlib import Path
try:
    from gmpy2 import mpz as integer
except ImportError:
    integer=int

def parameters(p,j):
    if type(p) is not int or type(j) is not int or not (5<=p<=2_000_000_000 and p%2 and j==p//3+1 and 2*j<=p<3*j):
        raise ValueError('Invalid cubic certificate parameters')
    return (integer(1)<<p)-1

def load(path):
    raw=Path(path).read_bytes()
    d=json.loads(raw)
    p,j=d['p'],d['j']
    N=parameters(p,j)
    h=d['c_hex']
    if not isinstance(h,str) or not re.fullmatch('[0-9a-fA-F]+',h) or len(h)>(p+3)//4:
        raise ValueError('Invalid hex residue')
    c=integer(h,16)
    if not 0<=c<N: raise ValueError('Noncanonical residue')
    return p,j,N,c,hashlib.sha256(raw).hexdigest()

def step(x,p,N):
    z=x*x-2
    if z<0: return z+N
    z=(z&N)+(z>>p)
    z=(z&N)+(z>>p)
    return z-N if z>=N else z

def verify(p,j,c):
    N=parameters(p,j)
    if not 0<=c<N: raise ValueError('Noncanonical residue')
    for _ in range(j-2): c=step(c,p,N)
    return c==0

def selftest():
    from math import isqrt
    for p in (5,7,9,11,13,15,17,19,23,31,127,521,2203):
        j=p//3+1; N=parameters(p,j); c=integer(4)
        for _ in range(p-j): c=step(c,p,N)
        x=c
        for _ in range(j-2): x=(x*x-2)%N
        assert verify(p,j,c)==(x==0)==(p in (5,7,13,17,19,31,127,521,2203))
        assert not verify(p,j,integer(1))
    for p in (5,7,9,11,13):
        j=p//3+1; N=parameters(p,j)
        prime=all(N%d for d in range(2,isqrt(int(N))+1))
        count=sum(verify(p,j,integer(c)) for c in range(int(N)))
        assert count==(2**(j-2) if prime else 0)
        print('Exhaustive',p,'valid residues',count)
    for p,j in ((11,2),(4,2),(17,5),(17,7)):
        try: verify(p,j,integer(0))
        except ValueError: pass
        else: raise AssertionError('Bad parameters accepted')
    print('All exact reference tests passed')

if __name__=='__main__':
    if len(sys.argv)==2 and sys.argv[1]=='--selftest': selftest()
    elif len(sys.argv)==2:
        p,j,N,c,digest=load(sys.argv[1]); print('SHA-256:',digest,flush=True)
        t=time.perf_counter(); ok=verify(p,j,c)
        print('PRIME (valid certificate)' if ok else 'INVALID CERTIFICATE (not a compositeness proof)',time.perf_counter()-t,'s')
        sys.exit(0 if ok else 1)
    else: sys.exit('Usage: python reference.py certificate.json | --selftest')
