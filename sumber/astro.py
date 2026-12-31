"""Perlengkapan astronot: helm, baju, batu bulan, roket, planet. Dipakai camp.py, hp.py, dan feed.py."""
from cats import *
from art import shoe
K='#000';V='#9945ff';G='#19fb9b';C='#1fd0f5';Y='#ffd512';P='#f087ff';CM='#f3ead7'
KACA='#1b2a5c';BATU='#8d83b8';GELAP='#5f5688';ORG='#ff8a3d'
def pf(d,f,x=''): return f'<path d="{d}" fill="{f}" stroke="{K}" stroke-width="3.500" stroke-linejoin="round" {x}/>'
def raw(d,f,x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def kepala(f,aksen=V,antena=1,hat='',**o):
    """Kepala kucing di dalam helm. Titik 0,0 di tengah helm, jari-jari luar 176."""
    s=''
    if antena:s+=limb('M0-170V-206',13,CM)+c(0,-216,16,aksen)
    s+=''.join(f'<rect x="{x}" y="-40" width="40" height="84" rx="17" fill="{aksen}" class="o"/>' for x in(-196,156))
    s+=c(0,0,176,CM)+c(0,0,151,KACA)+f'<circle cx="0" cy="0" r="163" fill="none" stroke="#a9a08f" stroke-width="5" stroke-dasharray="150 874" transform="rotate(20)" stroke-linecap="round"/>'
    s+=g(0,16,cat(f,hat=hat,**o),0,.86)
    s+=f'<g fill="none" stroke="#fff" stroke-linecap="round"><path d="M-126-48A134 134 0 0 1-60-120" stroke-width="16" stroke-opacity=".75"/><path d="M-134-14A134 134 0 0 1-133-22" stroke-width="16" stroke-opacity=".75"/><path d="M96 94A134 134 0 0 0 128 40" stroke-width="9" stroke-opacity=".4"/></g>'
    return s
def panel(x,y,s=1,a=C):
    """Kotak tombol di dada."""
    return g(x,y,f'<rect x="-36" y="-24" width="72" height="48" rx="9" fill="{a}" class="o"/>'+c(-17,-3,8,RD)+c(5,-3,8,Y)+p('M20-10V8M-22 13H8'),0,s)
def batu(x,y,w,h,f=BATU,sh=GELAP):
    """Batu bulan. Titik x,y di tengah alas."""
    a=w/2
    return pf(f'M{x-a} {y}Q{x-a-6} {y-h*.6:g} {x-a*.62:g} {y-h*.86:g}L{x-a*.1:g} {y-h}L{x+a*.6:g} {y-h*.9:g}Q{x+a+6} {y-h*.6:g} {x+a} {y}Z',f)+raw(f'M{x+a*.3:g} {y-2}Q{x+a*.62:g} {y-h*.4:g} {x+a*.56:g} {y-h*.86:g}Q{x+a} {y-h*.6:g} {x+a-3} {y-2}Z',sh)+f'<ellipse cx="{x-a*.42:g}" cy="{y-h*.46:g}" rx="{a*.16:g}" ry="{h*.13:g}" fill="{sh}"/>'
def roket(x,y,s,a=P,b=V,r=0):
    """Titik x,y di dasar roket."""
    t=pf('M-46-60Q-104-40-98 10L-44-14ZM46-60Q104-40 98 10L44-14Z',b)+pf('M-34-12H34L44 14H-44Z',GELAP)
    t+=pf('M0-330C76-262 74-110 44-10H-44C-74-110-76-262 0-330Z',CM)+pf('M0-330C34-300 52-262 58-222H-58C-52-262-34-300 0-330Z',a)
    t+=c(0,-168,31,b)+c(0,-168,20,KACA)+p('M-9-176q4-7 12-7','none','style="stroke:#fff"')+p('M-54-84Q0-70 54-84')+pf('M-9-66H9V12H-9Z',a)
    return g(x,y,t,r,s)
def planet_(x,y,r,f,sh,ring=''):
    s=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'+f'<path d="M{x+r*.5:g} {y-r*.866:g}A{r} {r} 0 0 1 {x-r*.5:g} {y+r*.866:g}A{r*1.25:g} {r*1.25:g} 0 0 0 {x+r*.5:g} {y-r*.866:g}Z" fill="{sh}"/>'+f'<circle cx="{x-r*.35:g}" cy="{y-r*.3:g}" r="{r*.17:g}" fill="{sh}"/><circle cx="{x-r*.1:g}" cy="{y+r*.34:g}" r="{r*.11:g}" fill="{sh}"/>'
    if ring:s+=f'<path d="M{x-r*.93:g} {y-r*.36:g}C{x-r*2.1:g} {y+r*.2:g} {x-r*1.5:g} {y+r*.75:g} {x} {y+r*.42:g}C{x+r*1.5:g} {y+r*.1:g} {x+r*2.1:g} {y-r*.62:g} {x+r*.86:g} {y-r*.5:g}" fill="none" stroke="{ring}" stroke-width="{r*.17:g}" stroke-linecap="round"/>'
    return s
def bendera(x,y,s=1,f=P): return g(x,y,limb('M0 0V-170',12,CM)+pf('M4-166L92-158L78-128L92-98L4-104Z',f)+star(40,-132,17,Y),0,s)
def ransel(x,y,w,h,a=V):
    """Tangki oksigen di punggung."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#cfc6b3" class="o"/><rect x="{x+10}" y="{y+14}" width="{w-20}" height="20" rx="9" fill="{a}" class="o"/>'
def lup(): return limb('M0-8V-54',16,V)+c(0,-88,36,CM)+c(0,-88,25,'#8be7fb')+p('M-12-92q3-11 13-12','none','style="stroke:#fff"')
