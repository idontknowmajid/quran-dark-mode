import sys; sys.path.insert(0,sys.argv[2])
from common import *
from concurrent.futures import ProcessPoolExecutor
import io
D=sys.argv[1]; P=pages(D)
def frame(a):
    b=a<128; h,w=b.shape
    c=b[int(.15*h):int(.85*h)].mean(0); xs=np.where(c>.45)[0]
    r=b[:,int(.2*w):int(.8*w)].mean(1); ys=np.where(r>.6)[0]
    return xs[0],ys[0],xs[-1],ys[-1]
def ink(a):
    # ignore isolated specks: need several dark pixels per row/col
    b=a<128
    xs=np.where(b.sum(0)>=6)[0]; ys=np.where(b.sum(1)>=6)[0]
    return xs[0],ys[0],xs[-1],ys[-1]
def g(n):
    im=clean(D,*P[n-2],dpi=200); a=np.asarray(im); f=frame(a); k=ink(a)
    W=f[2]-f[0]
    return n,W,f[3]-f[1],(f[0]-k[0])/W,(k[2]-f[2])/W,(f[1]-k[1])/W,(k[3]-f[3])/W
if __name__=="__main__":
    with ProcessPoolExecutor(6) as e: R=np.array(list(e.map(g,range(2,849),chunksize=20)))
    for j,nm in enumerate("n W H left right top bottom".split()):
        if j: 
            v=R[:,j]; o=np.argsort(v); print(nm,np.round(np.percentile(v,[0,1,50,95,99,100]),3),"lowest",R[o[:4],0].astype(int),"highest",R[o[-6:],0].astype(int))
    for n in (2,4,398,790):
        im=clean(D,*P[n-2],dpi=300)
        for w in(1200,1440):
            s=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
            out=[]
            for lv in(4,8,16):
                q=Image.fromarray((np.round(np.asarray(s)/255*(lv-1))*(255/(lv-1))).astype("uint8")); b=io.BytesIO(); q.convert("RGB").save(b,"WEBP",lossless=True,method=4); out.append(b.tell()//1024)
            for ql in(40,60):
                b=io.BytesIO(); s.convert("RGB").save(b,"WEBP",quality=ql,method=4); out.append(b.tell()//1024)
            print(n,w,"KB lossless4/8/16, lossy40/60",out)
