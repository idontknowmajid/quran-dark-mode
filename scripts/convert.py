import sys,os; sys.path.insert(0,sys.argv[2]); OUT=sys.argv[3]
from common import *
from geo import frame,P,D
from concurrent.futures import ProcessPoolExecutor
import json
W,H=1200,1720; BG=np.array([11,11,12.]); FG=np.array([230,225,214.])
def conv(n):
    im=clean(D,*P[n-2],dpi=300); a=np.asarray(im); x0,y0,x1,y1=[int(v) for v in frame(a)]; F=x1-x0
    b=a<128; ya,yb=y0-int(.055*F),y1+int(.06*F)
    # real margin notes: columns outside the frame with ink, ignoring specks
    col=b[max(0,ya):yb].sum(0)
    L=np.where(col[:x0-3]>=6)[0]; R=np.where(col[x1+4:]>=6)[0]
    l=(x0-L[0])/F if len(L) else 0; r=(R[-1]+4)/F if len(R) else 0
    pad=.008; tot=max(1.08,1+l+r+2*pad)
    left=(tot-1)/2; left=max(left,l+pad); left=min(left,tot-1-r-pad)
    s=W/(tot*F); ch=H/s; top=y0-.0645*F-(ch-(1.5455*F))/2 if tot>1.081 else y0-.0645*F
    # dim the ornamental border so the text is the brightest thing on the page
    g=1-a/255.; m=np.full(a.shape,1.,dtype=np.float32); t=int(.0285*F)
    m[y0-3:y1+4,x0-3:x1+4]=.5
    if n<4:   # opening pages: wide floral border and arch
        t=int(.12*F); m[y0+int(.452*F):y1-t,x0+t:x1-t]=1
    else: m[y0+t:y1-t,x0+t:x1-t]=1
    q=Image.fromarray((g*m*255).astype("uint8"))
    cx=x0-left*F
    q=q.transform((round(tot*F),round(ch)),Image.AFFINE,(1,0,round(cx),0,1,round(top)),fillcolor=0).resize((W,H),Image.LANCZOS)
    v=np.round(np.asarray(q)/255*10)/10
    rgb=(BG+(FG-BG)*v[...,None]).round().astype("uint8")
    Image.fromarray(rgb).save(f"{OUT}/{n}.webp",lossless=True,method=3)
    return n,round(float(tot),3),round(float((y0-top)*s/H),4),round(float((y1-y0)*s/H),4)
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); ns=[int(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else range(2,849)
    with ProcessPoolExecutor(6) as e: R=list(e.map(conv,ns,chunksize=4))
    json.dump(R,open(sys.argv[2]+"/../geom.json","w")); print(len(R),"scaled pages",[r[:2] for r in R if r[1]>1.081])
