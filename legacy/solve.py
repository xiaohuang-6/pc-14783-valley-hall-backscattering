import numpy as np
import scipy.linalg as la
import scipy.special as sp
import scipy.sparse as sparse
import scipy.sparse.linalg as sla
import os,json,sys,time,multiprocessing as mp
pc=14783
id=int(sys.argv[1]);sm=len(sys.argv)>3
def sample(j):
 rng=np.random.default_rng([pc,id,j])
 return j,work(j,rng)
def finish(n):
 fn=sys.argv[2]
 def dump():
  with open(fn+'.part','w') as f:json.dump(dict(pc=pc,task=id,target=n,samples=rows),f,allow_nan=False,default=lambda x:x.tolist())
  os.replace(fn+'.part',fn)
 rows={};last=time.time()
 if sm:
  j,y=sample(0); rows[j]=y
 else:
  with mp.get_context('fork').Pool(min(n,{4355:8,5460:32,4490:48,1965:16,2612:16}.get(pc,128))) as pool:
   for j,y in pool.imap_unordered(sample,range(n),chunksize=1):
    rows[j]=y
    if len(rows)==1 or time.time()-last>600:dump();last=time.time()
 dump()
def work(j,rng):
 N=1024 if sm else 16384
 ell=.05*300**((j%64)/63)
 u=rng.normal(size=N);q=2*np.pi*np.fft.fftfreq(N)
 if id==0:v=u
 elif id==1:v=u-np.roll(u,1)
 elif id==2:v=np.fft.ifft(np.fft.fft(u)*np.exp(-.25*(ell*q)**2)).real
 elif id==3:v=np.fft.ifft(np.fft.fft(u)/np.sqrt(1+(ell*q)**2)).real
 else:v=u*(rng.random(N)<.002)
 v/=max(1.e-15,np.sqrt(np.mean(v**2)))
 def power(k):
  p=abs(np.fft.rfft(v))**2/N;k0=int(k*N/(2*np.pi))
  return np.mean(p[k0-8:k0+9])
 return dict(ell=ell,intervalley=power(2*np.pi/3),reference=power(.5))
finish(8192)
