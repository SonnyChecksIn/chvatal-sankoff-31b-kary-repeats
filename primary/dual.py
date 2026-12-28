"""Optional second exact pass for the four-letter witness, using grouped transitions."""
import subprocess,tempfile
from pathlib import Path
d=Path(__file__).resolve().parent
rows=[line.split() for line in (d/'accepted.tsv').read_text().splitlines()]
row=next(r for r in rows if r[0]=='4')
if list(map(int,row[:7]))!=[4,7,6,14800,113,107,244322703]:
    raise ValueError('the grouped cross-check has fixed parameters')
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'alternative'
    subprocess.run(['g++','-O3','-std=c++17',str(d/'alternate4.cpp'),'-o',str(exe)],check=True)
    observed=subprocess.check_output([str(exe),str(d/'vectors/k4.u32')],text=True)
if observed.split()!=row[7:]:raise ValueError('grouped graph mismatch')
print('Grouped four-letter check passed',observed.strip())
