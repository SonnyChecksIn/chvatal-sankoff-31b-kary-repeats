"""Diagnostic only. Full LCS traceback vs a truncated, unquotiented path machine."""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
def require(x):
    if not x:raise ValueError('short word discrepancy')
def table(x,y):
    d=[[0]*(len(y)+1) for _ in range(len(x)+1)]
    for i,c in enumerate(x,1):
        for j,t in enumerate(y,1):
            d[i][j]=max(d[i-1][j],d[i][j-1],d[i-1][j-1]+(t==c))
    return d
def trace(x,y,h):
    x,y=(0,)*h+x,(0,)*h+y
    d=table(x,y)
    steps=[]
    i,j=len(x),len(y)
    while (i,j)!=(h,h):
        if d[i][j]==d[i-1][j]:i-=1;step=('D',x[i])
        elif d[i][j]==d[i][j-1]:j-=1;step=('R',y[j])
        else:i-=1;j-=1;step=('M',x[i]);require(x[i]==y[j])
        require(i>=h and j>=h)
        if steps or step[0]=='M':steps.append(step)
    require(sum(op=='M' for op,_ in steps)==d[-1][-1]-h)
    return tuple(reversed(steps))
def scan(x,d,c):
    b=[d[0]]
    for i,t in enumerate(x):b.append(max(d[i+1],b[-1],d[i]+(c==t)))
    return b
def block(x,d):
    return {c for c,v in zip(x,d) if v==d[-1]}
def audit(k,n,h,a,b,z):
    words=list(product(range(k),repeat=n))
    def gain(x):
        g=1
        y=(0,0)+x
        for i,c in enumerate(y[2:],2):
            g*=(a if c==y[i-1] else 1)*(b if c==y[i-2] else 1)
        return g
    gains={w:gain(w) for w in words}
    buckets={}
    for x,y in product(words,repeat=2):
        p=trace(x,y,h)
        buckets[p]=buckets.get(p,0)+gains[x]*gains[y]
    reduced=0
    for p,total in buckets.items():
        x=y=(0,)*h
        u=v=list(range(h+1))
        V=set()
        U=set()
        for op,c in p:
            col=block(x,u)
            V|=block(y,v)
            if U:U|=V|col
            require(len(V|U|col)<k and u[-1]==v[-1])
            level=u[-1]
            if op=='D':
                v=scan(y,v,c)
                require(c not in V and v[-1]==level)
                U|=col|{c}
                u=u[1:]+[level]
            elif op=='R':
                u=scan(x,u,c)
                require(not U and u[-2]<level==u[-1])
                V.add(c)
                v=v[1:]+[level]
            else:
                u,v=scan(x,u,c),scan(y,v,c)
                require(c not in U|V|col and u[-1]==level==v[-1])
                u,v=u[1:]+[level+1],v[1:]+[level+1]
                V.clear()
                U.clear()
            if op!='R':x=x[1:]+(c,)
            if op!='D':y=y[1:]+(c,)
            if k==4 and u[0]==u[1]<u[2]:
                u[0]-=1
                reduced+=1
        X=tuple(c for op,c in p if op!='R')
        Y=tuple(c for op,c in p if op!='D')
        require(z**(2*n-len(X)-len(Y))*total<=gain(X)*gain(Y))
    if k==4:require(reduced>0)
    print(k,n,h,len(words)**2,len(buckets),'pairs and distinct retained paths PASS, lowerings',reduced)
rows=Path(__file__).with_name('accepted.tsv').read_text().splitlines()
for k,n,h in [(3,5,3),(5,3,3)]:
    r=next(line for line in rows if int(line.split()[0])==k)
    Z,T,U=map(int,r.split()[3:6])
    audit(k,n,h,F(T,100),F(U,100),F(Z,100000))

audit(4,4,3,F(113,100),F(107,100),F(14800,100000))
