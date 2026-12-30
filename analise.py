import numpy as np,json,re
from pathlib import Path
from scipy.stats import hypergeom
from itertools import combinations
html=Path('index.html').read_text()
special=json.loads(re.search(r'const editions=(.*)',html)[1])
ids=np.array([i-1 for i,d,a in special])
rows=Path('historico.csv').read_text().splitlines()[1:]
X=np.array([list(map(int,r.split(',')[2:])) for r in rows])-1
assert X.shape==(3099,6) and X.min()==0 and X.max()==59 and (np.diff(X)>0).all()
assert all(r.startswith(str(i)+',') for i,r in enumerate(rows,1))
assert all(sorted(X[i-1]+1)==a for i,d,a in special)
rng=np.random.default_rng(531)
i,j=np.array(list(combinations(range(6),2))).T
def metrics(x):
 n=len(x)
 f=np.bincount(x.ravel(),minlength=60)
 p=f[f>0]/(6*n)
 pairs=np.bincount((60*x[:,i]+x[:,j]).ravel()).max()
 mask=(1<<x.astype(np.int64)).sum(1)
 overlaps=[np.bitwise_count(mask[k:]&mask[:-k]).sum()/(n-k) for k in range(1,11)]
 drift=np.bincount(x[:n//2].ravel(),minlength=60)
 return np.array([sum((f-n/10)**2)/(n/10),-sum(p*np.log2(p)),pairs,overlaps[0],max(abs(v-.6) for v in overlaps),sum((2*drift-f)**2)])
def simulate(n):
 x=np.empty((n,6),dtype=int)
 for k in range(6):
  x[:,k]=rng.integers(60,size=n)
  while (bad:=(x[:,:k]==x[:,k,None]).any(1)).any():x[bad,k]=rng.integers(60,size=bad.sum())
 return np.sort(x,axis=1)
def compare(x):
 obs=metrics(x)
 sims=np.array([metrics(simulate(len(x))) for _ in range(19999)])
 upper=(1+(sims>=obs).sum(0))/20000
 lower=(1+(sims<=obs).sum(0))/20000
 upper[1]=lower[1]
 upper[3]=min(1,2*min(upper[3],lower[3]))
 return list(zip(obs.tolist(),upper.tolist()))
def test():
 f=np.zeros(60);last=np.zeros(60);trans=np.zeros((60,60))
 hits=[]
 for t,a in enumerate(X):
  if t>=500:
   scores=[f,t-last,trans[X[t-1]].sum(0)]
   hits.append([len(set(a)&set(np.argsort(-s,kind='stable')[:6])) for s in scores])
  if t:trans[np.ix_(X[t-1],a)]+=1
  f[a]+=1
  last[a]=t+1
 h=np.array(hits)
 out=[]
 for z in [h,h[ids-500]]:
  dist=np.ones(1)
  for _ in z:dist=np.convolve(dist,hypergeom.pmf(np.arange(7),60,6,6))
  out.append([[float(v.mean()),float(dist[v.sum():].sum()),int((v>=4).sum())] for v in z.T])
 return out
result=[compare(X),compare(X[ids]),test()]
print(result)
Path('resultados.json').write_text(json.dumps(result))
