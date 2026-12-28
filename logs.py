"""Rational log intervals by binary reduction and exact atanh series."""
from fractions import Fraction as F
def need(b,msg):
    if not b: raise ValueError(msg)
def small(x):
    need(1<=x<=2,'reduced argument')
    u=(x-1)/(x+1)
    l=sum(2*u**(2*j+1)/(2*j+1) for j in range(32))
    h=l+2*u**65/(65*(1-u*u))
    return l,h
def log(x):
    x=F(x)
    need(x>0,'log domain')
    a=0
    while x<1:
        x*=2
        a-=1
    while x>=2:
        x/=2
        a+=1
    l,h=small(x)
    L,H=small(F(2))
    return l+min(a*L,a*H),h+max(a*L,a*H)
def upper(k,z,lam,extra=(F(0),F(0))):
    a,b=log(k*z)
    c,d=log(lam)
    need(2*b+extra[1]<0 and d<0,'negative logs')
    return (2*b+extra[1])/c,(2*a+extra[0])/d
def fmt(x,n,up=False):
    k=-((-x*10**n)//1) if up else (x*10**n)//1
    t=str(abs(k)).zfill(n+1)
    return ('-' if k<0 else '')+t[:-n]+'.'+t[-n:]
