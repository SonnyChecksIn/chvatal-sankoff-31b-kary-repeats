"""Second logarithm proof by positive Taylor terms at one. No binary reduction."""
from pathlib import Path
from fractions import Fraction as F
def neglog(x):
    if not 0<x<=1:raise ValueError('domain')
    u=1-x
    s=0
    p=1
    for j in range(1,257):
        p*=u
        s+=p/j
    return s,s+p*u/(257*x)
base=Path(__file__).resolve().parent
old={3:'0.737495',4:'0.677442958670394',5:'0.639168',6:'0.610128',7:'0.581401',8:'0.557120',
     9:'0.535463472912',10:'0.513624222001',11:'0.494471743510',12:'0.477454160134'}
lines=(base/'replay.log').read_text().splitlines()[1:-1]
params=(base/'accepted.tsv').read_text().splitlines()
if len(lines)!=len(params):raise ValueError('log coverage')
for row,out in zip(params,lines):
    k,hx,hy,Z,T,U,L,*_=map(int,row.split())
    p,q=neglog(F(k*Z,100000))
    a,b=neglog(F(10000,T*U))
    x,y=neglog(F(L,10**9))
    left=2*(p-b/k)/y
    right=2*(q-a/k)/x
    idx,lower,upper,lt,d,*_=out.split()
    if int(idx)!=k or not (0<F(lower[1:-1])<=left<=right<=F(upper[:-1])<F(d)<F(old[k])):
        raise ValueError('comparison failed')
    gap=(F(old[k])-F(d))*10**15
    if gap.denominator!=1:raise ValueError('scale')
    print(k,old[k],d,'gap in 1e-15 units',gap)
