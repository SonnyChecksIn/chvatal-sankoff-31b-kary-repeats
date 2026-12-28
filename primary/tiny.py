"""Small graph audit with exhaustive group action, rational weights and fresh vectors."""
from fractions import Fraction as F
from itertools import permutations
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,struct

def audit(k,h,exe):
    letters=range(k)
    group=list(permutations(letters))
    def block(x,d):return {c for c,a in zip(x,d) if a==0}
    def scan(x,d,c):
        out=[d[0]]
        for i,t in enumerate(x):
            out.append(max(d[i+1],out[i],d[i]+(c==t)))
        return tuple(out)
    def hide(x,d):
        if d[1]>d[0]:return (-1,)+x[1:]
        return x
    def norm(x,y,d,e,V,U):
        if k==4 and d[2]>d[1]:d=(d[1]-1,)+d[1:]
        col=block(x,d)
        V=V|block(y,e)
        if U:U=U|V|col
        if len(U|V|col)==k:return None
        return orbit(hide(x,d),hide(y,e),d,e,frozenset(V),frozenset(U))
    @lru_cache(None)
    def orbit(x,y,d,e,V,U):
        def rename(p):
            def word(w):return tuple(-1 if c<0 else p[c] for c in w)
            return word(x),word(y),d,e,sum(1<<p[c] for c in V),sum(1<<p[c] for c in U)
        return min(map(rename,group))
    z,lam,a,b=F(1,40),F(1,5),F(117,100),F(111,100)
    def wt(x,c):return z*(a if x[-1]==c else 1)*(b if x[-2]==c else 1)
    def edges(s):
        x,y,d,e,v,u=s
        V,U=[{c for c in letters if m>>c&1} for m in (v,u)]
        col=block(x,d)
        for c in letters:
            f,g=scan(x,d,c),scan(y,e,c)
            if c not in V and not g[-1]:
                yield 0,wt(x,c),norm(x[1:]+(c,),y,d[1:]+(0,),g,V,U|col|{c})
            if not U and not f[-1] and f[-2]<0:
                yield 0,wt(y,c),norm(x,y[1:]+(c,),f,e[1:]+(0,),V|{c},U)
        for c in letters:
            if c in U|V|col:continue
            def shift(w,t):return tuple(v-1 for v in scan(w,t,c)[1:])+(0,)
            yield 1,wt(x,c)*wt(y,c)/lam,norm(x[1:]+(c,),y[1:]+(c,),shift(x,d),shift(y,e),set(),set())
    pad=(0,)*h
    d=tuple(range(-h,1))
    src=norm(pad,pad,d,d,set(),set())
    keys=[src]
    ids={src:0}
    count=[0,0]
    def val(i):return 10007+(i*7121)%7919
    least=10**10
    for i,s in enumerate(keys):
        slack=F(val(i))
        for match,w,t in edges(s):
            if t is None:continue
            if t not in ids:
                ids[t]=len(keys)
                keys.append(t)
            count[match]+=1
            slack-=w*val(ids[t])
        least=min(least,slack)
    path=exe.parent/'test.u32'
    path.write_bytes(b''.join(struct.pack('<I',val(i)) for i in range(len(keys))))
    result=subprocess.check_output([str(exe),str(k),str(h),str(h),'2500','117','111','200000000',str(path)],text=True)
    observed=list(map(int,result.split()))[7:]
    if observed!=[len(keys),*count,least*10**10*200000000*10**8]:raise ValueError('tiny graph')
    print(k,'letters',len(keys),'states',sum(count),'edges, exact minimum',least)
with TemporaryDirectory() as tmp:
    exe=Path(tmp)/'check'
    subprocess.run(['g++','-std=c++17','-O3',str(Path(__file__).with_name('check.cpp')),'-o',str(exe)],check=True)
    for k in (3,4):audit(k,3,exe)
