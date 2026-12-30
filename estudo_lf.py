import numpy as np,json,re
from pathlib import Path
from scipy.stats import hypergeom
from itertools import combinations
ids=np.array([800,952,1102,1255,1408,1557,1708,1861,2030,2320,2610,2900,3190,3480,3780])-1
rows=Path('lotofacil.csv').read_text().splitlines()[1:]
X=np.array([list(map(int,r.split(',')[2:])) for r in rows])-1
assert X.shape==(3866,15) and X.min()==0 and X.max()==24 and (np.diff(X)>0).all()
assert all(r.startswith(str(i)+',') for i,r in enumerate(rows,1))

rng=np.random.default_rng(531)
def metrics(mask):
 n=len(mask)
 bits=((mask[:,None]>>np.arange(25,dtype=np.uint32))&1).astype(np.float32)
 f=bits.sum(0).astype(float)
 p=f[f>0]/(15*n)
 pairs=(bits.T@bits)[np.triu_indices(25,1)].max()
 overlaps=[np.bitwise_count(mask[k:]&mask[:-k]).sum()/(n-k) for k in range(1,11)]
 drift=bits[:n//2].sum(0)
 return np.array([sum((f-n*0.6)**2)/(n*0.6),-sum(p*np.log2(p)),pairs,overlaps[0],max(abs(v-9) for v in overlaps),sum((2*drift-f)**2)])
all_masks=np.arange(1<<25,dtype=np.uint32)
all_masks=all_masks[np.bitwise_count(all_masks)==15]
def simulate(n):
 return rng.choice(all_masks,n)
def compare(x):
 obs=metrics((1<<x).sum(1).astype(np.uint32))
 sims=np.array([metrics(simulate(len(x))) for _ in range(19999)])
 upper=(1+(sims>=obs).sum(0))/20000
 lower=(1+(sims<=obs).sum(0))/20000
 upper[1]=lower[1]
 upper[3]=min(1,2*min(upper[3],lower[3]))
 return list(zip(obs.tolist(),upper.tolist()))
def test():
 f=np.zeros(25);last=np.zeros(25);trans=np.zeros((25,25))
 hits=[]
 for t,a in enumerate(X):
  if t>=500:
   scores=[f,t-last,trans[X[t-1]].sum(0)]
   hits.append([len(set(a)&set(np.argsort(-s,kind='stable')[:15])) for s in scores])
  if t:trans[np.ix_(X[t-1],a)]+=1
  f[a]+=1
  last[a]=t+1
 h=np.array(hits)
 out=[]
 for z in [h,h[ids-500]]:
  dist=np.ones(1)
  for _ in z:dist=np.convolve(dist,hypergeom.pmf(np.arange(16),25,15,15))
  out.append([[float(v.mean()),float(dist[v.sum():].sum()),int((v>=11).sum())] for v in z.T])
 return out
result=[compare(X),compare(X[ids]),test()]
print(result)
Path('lf.json').write_text(json.dumps(result))
