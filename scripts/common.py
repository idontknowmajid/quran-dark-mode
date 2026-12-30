import pymupdf,re
from PIL import Image
import numpy as np
def pages(D):
    r=[]
    for i in range(1,31):
        with pymupdf.open(f"{D}/{i}.pdf") as d: r+=[(i,k) for k in range(len(d))]
    return r[:847]          # the last 13 are appendix pages A-1..A-13
def clean(D,i,k,dpi=300):
    """page k of para i, without the PDF's added web-address/number text"""
    d=pymupdf.open(f"{D}/{i}.pdf"); p=d[k]; p.clean_contents() if False else None
    c=p.read_contents(); c=re.sub(rb"\bBT\b.*?\bET\b",b"",c,flags=re.S); c=re.sub(rb"/Fm\d+\s+Do",b"",c)
    x=d.get_new_xref(); d.update_object(x,"<<>>"); d.update_stream(x,c); p.set_contents(x)
    pm=p.get_pixmap(dpi=dpi,colorspace="gray")
    return Image.frombytes("L",(pm.width,pm.height),pm.samples)
