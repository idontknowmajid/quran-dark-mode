import sys; sys.path.insert(0,sys.argv[2])
from common import *
from geo import frame,P,D
from concurrent.futures import ProcessPoolExecutor
from PIL import ImageDraw
import json
START=[2,3,68,106,147,177,209,246,260,288,308,328,346,355,364,372,393,408,425,435,449,462,477,487,501,511,525,537,552,562,571,577,581,595,603,611,618,628,635,647,659,668,677,686,691,697,704,710,716,721,725,729,732,736,740,745,750,757,761,766,770,773,775,777,780,783,787,790,794,797,800,803,806,808,811,813,816,819,820,822,824,825,826,828,829,830,831,832,833,835,836,837,838,838,839,839,840,840,841,842,843,843,844,844,844,845,845,846,846,846,847,847,847,848]
assert len(START)==114
S=(590,834) # normalised frame size
def norm(n):
    im=clean(D,*P[n-2],dpi=150); f=frame(np.asarray(im)); return im.crop([int(v) for v in(f[0],f[1],f[2]+1,f[3]+1)]).resize(S,Image.BILINEAR)
def rowdark(im):
    a=np.asarray(im)<150
    # the banner's ornamental strips: dark texture just inside both side borders
    return a
def g(a):
    n,T=a
    im=np.asarray(norm(n)).astype(float); h=T.shape[0]; best=[]
    t=T-T.mean(); t/=np.sqrt((t*t).sum())
    sc=np.full(S[1]-h,-1.)
    for dx in(-2,0,2):
        x0=30+dx; w=T.shape[1]
        for y in range(S[1]-h):
            c=im[y:y+h,x0:x0+w]; c=c-c.mean(); q=np.sqrt((c*c).sum()); 
            if q>0: sc[y]=max(sc[y],(c*t).sum()/q)
    r=[]
    while sc.max()>.3:
        y=int(sc.argmax()); r.append((y,round(float(sc[y]),2))); sc[max(0,y-60):y+60]=-1
    return n,sorted(r)
if __name__=="__main__":
    z=norm(790); a=np.asarray(z).astype(float)
    # locate banner on p790 by max dark-density in the left strip
    d=(a[:,30:560]<150).mean(1); k=np.convolve(d,np.ones(50)/50,"same"); y=int(k[20:-60].argmax())+20; print("banner approx y",y)
    T=a[y-25:y+25,30:560]
    with ProcessPoolExecutor(6) as e: R=dict(e.map(g,[(n,T) for n in range(2,849)],chunksize=20))
    hits=[(n,y,s) for n in R for y,s in R[n]]; json.dump(hits,open("hits.json","w"))
    print(len(hits),"scores",sorted(s for *_,s in hits)[:40])
    for thr in(.35,.4,.45,.5,.55,.6):
        got=[n for n,_,s in hits if s>=thr]; print(thr,len(got),got==START[2:])
