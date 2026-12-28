"""Optional solver. A generated vector has no authority until checked by check.cpp."""
from pathlib import Path
from array import array
import tempfile,subprocess,os,sys,runpy
base=Path(__file__).resolve().parent
runs={4:('.677',77),3:('.736',95),5:('.636',76),6:('.6',70),7:('.57',68),8:('.548',66),
      9:('.527',64),10:('.508',64),11:('.492',64),12:('.477',74)}
def build(row,exe,folder):
    k,hx,hy,z,t,u,L=row[:7]
    target,it=runs[k]
    subprocess.run([str(exe),str(k),str(hy),target,str(it),str(z*10),str(t/100),str(u/100)],
                   cwd=folder,check=True,env={**os.environ,'SAVE':'1','OMP_NUM_THREADS':os.environ.get('OMP_NUM_THREADS','4')})
    src=folder/f'{k}_{hy}_{10*z}.bin'
    dst=folder/f'k{k}.u32'
    with src.open('rb') as f,dst.open('wb') as g:
        while block:=f.read(8*524288):
            data=array('Q')
            data.frombytes(block)
            xs=array('I',((v+50000)//100000 for v in data))
            if xs.itemsize!=4:raise ValueError('uint32 required')
            if sys.byteorder!='little':xs.byteswap()
            xs.tofile(g)
    src.unlink()
    return dst
if __name__=='__main__':
    if len(sys.argv)<2:raise SystemExit('usage: python3 generate.py K [K ...]')
    endpoint=runpy.run_path(str(base/'verify.py'))['endpoint']
    rows={int(l.split()[0]):list(map(int,l.split())) for l in (base/'accepted.tsv').read_text().splitlines()}
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        exe=tmp/'solve'
        check=tmp/'check'
        subprocess.run(['g++','-O3','-std=c++17','-march=native','-fopenmp',str(base/'generate.cpp'),'-o',str(exe)],check=True)
        if '4' in sys.argv[1:]:
            subprocess.run(['g++','-O3','-std=c++17','-march=native','-fopenmp',str(base/'generate4.cpp'),'-o',str(tmp/'solve4')],check=True)
        subprocess.run(['g++','-O3','-std=c++17',str(base/'check.cpp'),'-o',str(check)],check=True)
        for k in map(int,sys.argv[1:]):
            row=rows[k]
            f=build(row,tmp/'solve4' if k==4 else exe,tmp)
            line=subprocess.check_output([str(check),*map(str,row[:7]),str(f)],text=True)
            if list(map(int,line.split()))[:10]!=row[:10] or int(line.split()[-1])<0:
                raise ValueError('unexpected graph totals')
            print('Fresh vector verified',line,endpoint(row),flush=True)
