"""Verify the complete integer certificate for each selected alphabet."""
import sys,subprocess,runpy,tempfile,os
from pathlib import Path
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
fns=runpy.run_path(str(root.parent/'logs.py'))
need,upper,log,fmt=[fns[k] for k in ('need','upper','log','fmt')]
prior={4:F('0.6774429586703933'),3:F('0.7374942650'),5:F('0.639167276173'),6:F('0.610127381510'),7:F('0.581400049293'),8:F('0.557119055223')}
for k,r in enumerate([2993523618,2886242220,2785626526,2691208268],9):
    prior[k]=F(k+8,8*k)+F(r,10**10)
def endpoint(row):
    k,hx,hy,Z,T,U,L=row[:7]
    z=F(Z,10**5)
    a=F(T,100)
    b=F(U,100)
    need(a>=1 and b>=1 and z*(k-1+a*b)<=1,'suffix bound')
    lo,hi=upper(k,z,F(L,10**9),tuple(2*x/k for x in log(a*b)))
    bound=F(fmt(hi,12,True))
    need(lo<=hi<bound<prior[k],'log comparison')
    return f'{k:2}   [{fmt(lo,17)}, {fmt(hi,17,True)}]   < {fmt(bound,12)}'
def job(row):
    k=row[0]
    path=root/'vectors'/f'k{k}.u32'
    arg=[str(exe),*map(str,row[:7])]
    obs=subprocess.check_output(arg+[str(path)],text=True)
    need(list(map(int,obs.split()))==row and row[-1]>0,'exact result mismatch')
    return f'{endpoint(row)}   states {row[7]}   transitions {sum(row[8:10])}'
if __name__=='__main__':
    rows=[list(map(int,line.split())) for line in (root/'accepted.tsv').read_text().splitlines()]
    need([r[0] for r in rows]==sorted(prior),'coverage')
    if len(sys.argv)>1:
        subset=set(map(int,sys.argv[1:]))
        need(subset<=set(prior),'unknown alphabet')
        rows=[r for r in rows if r[0] in subset]
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'check'
        subprocess.run(['g++','-O3','-std=c++17',str(root/'check.cpp'),'-o',str(exe)],check=True)
        row=min(rows,key=lambda r:r[7])
        args=[str(exe),*map(str,row[:7])]
        orig=(root/'vectors'/f'k{row[0]}.u32').read_bytes()
        p=Path(d)/'bad.u32'
        for b in (orig[:-4],orig+bytes([1,0,0,0]),bytes(4)+orig[4:],bytes([1,0,0,0])+orig[4:]):
            p.write_bytes(b)
            ret=subprocess.run(args+[str(p)],capture_output=True)
            need(ret.returncode==1,'fault escaped or checker crashed')
        print('Four corruptions rejected',flush=True)
        del orig,b
        with ThreadPoolExecutor(max_workers=int(os.environ.get('JOBS','2'))) as pool:
            for msg in pool.map(job,rows):print(msg,flush=True)
        print('Total',sum(r[7] for r in rows),'states and',sum(sum(r[8:10]) for r in rows),'transitions')
