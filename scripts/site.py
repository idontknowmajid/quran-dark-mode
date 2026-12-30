"""Writes the website. usage: site.py <project folder> <output folder> <public url ending in />"""
import json,sys,re,os,html
S,OUT,URL=sys.argv[1:4]; assert URL.endswith("/")
from positions import surahs,paras
AY=[7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
assert len(AY)==114 and sum(AY)==6236
slug=lambda s:re.sub(r"[^a-z]+","-",re.sub(r"\(.*?\)","",s).lower()).strip("-")
SU=[]
for i,(en,ar,p,o) in enumerate(surahs):
    en=en.replace("'","").replace("Ya-Sin","Yaseen"); SU.append(["surah-"+slug(en),en,ar,p,o])
assert len({x[0] for x in SU})==114
PA=[[f"para-{i+1}",f"Para {i+1}",a,p,0] for i,(_,a,p,_) in enumerate(paras)]
W,H=1200,1720
def spans(p,o,ep,eo):
    """pages from (p,o) up to, not including, (ep,eo)"""
    r=[]
    for n in range(p,ep+1):
        a=o if n==p else 0; b=eo if n==ep else 1
        if b>a: r.append((n,a,b))
    return r
def img(n,a,b,base,first):
    t=f'<img src="{base}pages/{n}.webp" alt="Quran page {n}" width="{W}" height="{H}" '+('fetchpriority="high"' if first else 'loading="lazy"')+' decoding="async"'
    if (a,b)==(0,1): return t+">"
    return f'<div class="cut" style="aspect-ratio:{W}/{round((b-a)*H)}">{t} style="margin-top:-{a*H/W*100:.3f}%"></div>'
def head(title,desc,path,base,kind,sl=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{URL}{path}">
{'<meta name="google-site-verification" content="FgLQYBvsjBOyVC3PfSHOjJiN6-pa6Ltoqqq4CPiRzzo" />' if kind=="home" else ""}<meta name="theme-color" content="#0b0b0c">
<meta name="color-scheme" content="dark">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230b0b0c'/%3E%3Cpath d='M21 21A9 9 0 0 1 13 8a9 9 0 1 0 8 13z' fill='%23e6e1d6'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{base}style.css">
</head>
<body data-kind="{kind}" data-base="{base}" data-slug="{sl}">
'''
def foot(base,reader=True):
    m=f'''<button id="open" aria-label="Choose a surah or para"><svg width="20" height="20" viewBox="0 0 20 20" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h14"/></svg></button>
<dialog id="menu" aria-label="Choose a surah or para"><div class="bar"><button id="ts">Surah</button><button id="tp">Para</button><a href="{base}quran/">Full Quran</a><button id="close">Close</button></div><ol id="list"></ol></dialog>
''' if reader else ""
    return m+f'<script src="{base}app.js"></script>\n</body>\n</html>\n'
def put(path,s):
    os.makedirs(f"{OUT}/{path}",exist_ok=True); open(f"{OUT}/{path}index.html","w").write(s)
def reader(items,i,kind,sp,title,desc,h1,about):
    x=items[i]; b="../"; nav=""
    if i: nav+=f'<a href="{b}{items[i-1][0]}/">Previous: {items[i-1][1]}</a>'
    if i+1<len(items): nav+=f'<a href="{b}{items[i+1][0]}/">Next: {items[i+1][1]}</a>'
    put(x[0]+"/",head(title,desc,x[0]+"/",b,kind,x[0])+'<main class="pages">\n'+"\n".join(img(*s,b,k==0) for k,s in enumerate(sp))+f'\n</main>\n<footer class="end"><nav>{nav}</nav><h1>{h1}</h1><p>{about} <a href="{b}"><u>All surahs</u></a></p></footer>\n'+foot(b))
allsp={}
for i,(sl,en,ar,p,o) in enumerate(SU):
    ep,eo=(SU[i+1][3],max(0,SU[i+1][4]-.01)) if i<113 else (848,.536)  # An-Nas: stop before the printed closing dua
    sp=allsp[i]=spans(p,o,ep,eo); a,z=sp[0][0],sp[-1][0]
    reader(SU,i,"surah",sp,f"Surah {en} in Dark Mode ({ar}) – Read Online, 13 Line",f"Read Surah {en} (سورة {ar}) online in dark mode. All {AY[i]} ayahs from the 13 line Indo-Pak Quran, soft white on black for reading at night.",
      f"Surah {en} in dark mode",f"Surah {i+1} of the Quran, {AY[i]} ayahs, page{'s' if z>a else ''} {a}{f' to {z}' if z>a else ''} of the 13 line Indo-Pak print.")
for i,(sl,en,ar,p,_) in enumerate(PA):
    e=PA[i+1][3] if i<29 else 849
    reader(PA,i,"para",spans(p,0,e,0),f"Quran {en} in Dark Mode ({ar}) – Read Online, 13 Line",f"Read Quran para {i+1} (juz {i+1}, {ar}) online in dark mode, from the 13 line Indo-Pak Quran. Soft white on black for reading at night.",
      f"Quran para {i+1} in dark mode",f"Juz {i+1}, pages {p} to {e-1} of the 13 line Indo-Pak print.")
put("quran/",head("Full Quran in Dark Mode – 13 Line Quran Online, Para 1 to 30","Read the full 13 line Indo-Pak Quran online in dark mode, para 1 to 30 on one scrolling page.","quran/","../","full")+'<main class="pages">\n'+"\n".join(img(n,0,1,"../",n==2) for n in range(2,849))+'\n</main>\n<footer class="end"><h1>Full Quran in dark mode</h1><p>13 line Indo-Pak print. <a href="../"><u>All surahs</u></a></p></footer>\n'+foot("../"))
li=lambda L:"\n".join(f'<li><a href="{x[0]}/"><span class="n">{i+1}</span><span>{x[1]}</span><span class="a" lang="ar">{x[2]}</span></a></li>' for i,x in enumerate(L))
put("",head("Quran in Dark Mode – Read Surahs Online at Night, 13 Line","Read any surah or the full Quran online in dark mode. The 13 line Indo-Pak print, soft white on black, made for reading at night.","","","home")+f'''<main class="home">
<h1>Quran in dark mode</h1>
<div class="links"><a href="quran/">Full Quran</a><a href="#paras">Paras</a></div>
<label><input id="q" type="search" placeholder="Find a surah" aria-label="Find a surah" autocomplete="off"></label>
<ol id="surahs">
{li(SU)}
</ol>
<p id="none" hidden>No surah matches that name or number.</p>
<h2 id="paras">Paras</h2>
<ol>
{li(PA)}
</ol>
</main>
'''+foot("",False))
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
open(f"{OUT}/app.js","w").write(open(f"{S}/scripts/app.js").read().replace("__S__",J(SU)).replace("__P__",J(PA)))
open(f"{OUT}/style.css","w").write(open(f"{S}/scripts/style.css").read())
urls=["","quran/"]+[x[0]+"/" for x in SU+PA]
open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(f"<url><loc>{URL}{u}</loc></url>" for u in urls)+"\n</urlset>\n")
open(f"{OUT}/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n"); open(f"{OUT}/.nojekyll","w").close()
json.dump([allsp[i] for i in range(114)],open(f"{S}/spans.json","w")); print(len(urls),"urls"); print([ (SU[i][0],allsp[i][0],allsp[i][-1]) for i in (0,8,35,66,104)])
