"""Run after unpacking the supplementary dataset. Requires Python 3, NumPy and SciPy."""
import csv
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.stats import binomtest
def read(filename):
    with (Path(__file__).resolve().parent/filename).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))
data=read('missions_2640.csv')
assert len(data)==2640
assert len({r['seed'] for r in data})==220
cells=Counter((r['cohort'],r['batch'],r['arm']) for r in data)
assert len(cells)==132 and set(cells.values())=={20}
assert len({(r['cohort'],r['batch'],r['arm'],r['seed']) for r in data})==2640
def batch(c,b):
    return [r for r in data if r['cohort']==c and r['batch']==b]
def compare(label,rows,a,b):
    left,right=({int(r['seed']):r for r in rows if r['arm']==m} for m in [a,b])
    assert left.keys()==right.keys() and left
    assert 2*len(left)==sum(r['arm'] in [a,b] for r in rows)
    x,y=({i for i,r in g.items() if int(r['success'])} for g in [left,right])
    p=binomtest(len(x-y),len(x^y),.5).pvalue if x^y else 1.
    print(label,'attempts',len(left),'passes',len(x),len(y),'common',len(x&y),'exact P',p)
    rng=np.random.default_rng(415926)
    for k,scale in [('path',1),('tv',1),('bank',1000),('gap',1000),('pair',1),('time',1)]:
        ids=sorted(left if k in ('bank','gap') else x&y)
        d=np.array([float(left[i][k])-float(right[i][k]) for i in ids])
        interval=np.percentile(rng.choice(d,(10000,len(ids))).mean(axis=1),[2.5,97.5])
        print(' ',k,*(round(scale*v,4) for v in [d.mean(),*interval]))
hist=[r for r in data if r['arm'] in ('Local','MPPIlocal') and
      (r['cohort']=='local_feedback' or (r['cohort']=='early_feedback' and r['batch']=='holdout'))]
val=[dict(r,arm={'Guard':'Local','MPPI':'MPPIlocal'}[r['arm']]) for r in batch('integrated','validation') if r['arm'] in ('Guard','MPPI')]
assert len(hist)==160 and len(val)==40
compare('Historical',hist,'Local','MPPIlocal')
compare('Later subset',[r for r in hist+val if int(r['seed'])>=1200],'Local','MPPIlocal')
compare('All five',hist+val,'Local','MPPIlocal')
for b in ['nominal','posts','validation','budget','w4','w300']:
    for m in ['MPPI','SMPPI']+(['Off131'] if b=='budget' else []):
        compare('Integrated '+b+' vs '+m,batch('integrated',b),'Guard',m)
for c in ['integrated','joint_delay']:
    compare(c+' release',batch(c,'release'),'Standby','Solo')
for c,g,arms in [('margin',['recheck','fresh'],['Guard','Probe']),('local_feedback',['legacy','repeat','holdout'],['Local','Guard'])]:
    for b in g:compare(c+' '+b,batch(c,b),*arms)

