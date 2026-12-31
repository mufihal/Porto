import glob,os
from camp import *
def T(bg,bg2,s): return f'<svg viewBox="0 0 240 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="240" height="300" fill="{bg}"/>{s}</svg>'.replace('class="pupil"','class="pp"')
blob=lambda f:raw('M20 300C-10 220 30 150 90 150C120 90 220 110 225 190C260 230 240 280 230 300Z',f)
sun=lambda f:f'<circle cx="120" cy="190" r="104" fill="{f}"/>'
rays=lambda f:''.join(f'<path d="M120 190L{120+320*__import__("math").cos(i*.785)} {190+320*__import__("math").sin(i*.785)}L{120+320*__import__("math").cos(i*.785+.36)} {190+320*__import__("math").sin(i*.785+.36)}Z" fill="{f}"/>' for i in range(8))
AKSEN={CM:C,V:Y,P:G,Y:V}
def K_(f,y=214,sc=.78,r=0,**o): return limb('M120 290V320',150,CM)+g(120,y-2,kepala(f,AKSEN.get(f,P),antena=0,**o),r,sc*.8)
heart=lambda f:pf('M0 26C-40 0-34-34-14-34C-4-34 0-26 0-20C0-26 4-34 14-34C34-34 40 0 0 26Z',f)
note=limb('M-14 24V-30L26-40V14',13,CM)+c(-20,26,12,CM)+c(20,16,12,CM)
play=c(0,0,34,CM)+pf('M-10-17L20 0L-10 17Z',K)
bag=pf('M-34-20H34L40 40H-40Z',P)+p('M-16-8V-26a16 16 0 0 1 32 0V-8')
shirt=pf('M-22-34L-52-16L-40 8L-28 2V40H28V2L40 8L52-16L22-34Q0-18-22-34Z',CM)+raw('M0-6l5 10 11 2-8 8 2 11-10-5-10 5 2-11-8-8 11-2Z',V)
tag=pf('M-38 0L-8-26H38V26H-8Z',Y)+c(-10,0,6,K)+p('M8-8H26M8 8H26')
box=pf('M-38-14L0-30L38-14V26L0 42L-38 26Z',Y)+p('M-38-14L0 2L38-14M0 2V42')
bulb=pf('M-12 22C-12 6-28 2-28-16a28 28 0 0 1 56 0C28 2 12 6 12 22Z',Y)+limb('M-9 30H9',15,CM)
book=pf('M0-20C-14-30-32-30-44-26V24C-32 20-14 20 0 30C14 20 32 20 44 24V-26C32-30 14-30 0-20Z',CM)+p('M0-20V30M-32-10H-14M-32 4H-14M14-10H32M14 4H32')
bub=lambda f:g(0,-10,p('M-34-26H34Q46-26 46-14V14Q46 26 34 26H4L-14 44L-12 26H-34Q-46 26-46 14V-14Q-46-26-34-26Z',f)+c(-20,0,5,K)+c(0,0,5,K)+c(20,0,5,K))
A=lambda x,y,s,r=0,k=1:g(x,y,s,r,k)
kode=p('M-20-24L-46 0L-20 24M20-24L46 0L20 24M9-34L-9 34')
layar=lambda f:pf('M-62-42Q-62-50-54-50H54Q62-50 62-42V42Q62 50 54 50H-54Q-62 50-62 42Z',f)+raw('M-60-26H60V-42Q60-48 54-48H-54Q-60-48-60-42Z',CM)+c(-46,-37,4,RD)+c(-32,-37,4,Y)+c(-18,-37,4,G)+p('M-62-26H62')+g(0,12,kode,0,.68)
stik=pf('M-36-26H36C64-26 70 34 50 36C36 38 30 14 18 14H-18C-30 14-36 38-50 36C-70 34-64-26-36-26Z',V)+p('M-32-14V6M-42-4H-22')+c(26,-12,6,Y)+c(38,0,6,G)
cabang=p('M-24-30V30M-24 14C-24-6 24 6 24-20')+c(-24,-34,12,G)+c(-24,34,12,Y)+c(24,-26,12,P)
map_=pf('M-48-30H-12L-2-18H48V34H-48Z',Y)+pf('M-48-8H48V34H-48Z',CM)
FEED=dict(
 github=[T(V,0,sun(C)+K_(FUR['asep'],lid=.42,mz=W,mouth='grin')+A(62,58,g(0,-10,pf('M-34-26H34Q46-26 46-14V14Q46 26 34 26H4L-14 44L-12 26H-34Q-46 26-46 14V-14Q-46-26-34-26Z',Y)+g(0,0,kode,0,.55)),-6)+sp(204,58,16)),
  T(G,0,rays('#5cfcbb')+A(120,150,layar(V),-4,1.5)+sp(42,56,16,W)+sp(204,244,16,V)),
  T(Y,0,blob(C)+K_(P,226,.74,lid=.3,mouth='tongue',mz=CM)+A(120,64,stik,-6,1.15)),
  T(P,0,rays('#f5a6ff')+A(120,150,stik.replace(V,C),6,1.75)+sp(44,60,16,W)+sp(200,240,16,V)),
  T(C,0,sun(P)+K_(Y,lid=.5,mz=CM)+A(192,66,cabang,8,.95)),
  T(V,0,blob(G)+K_(CM,232,.7,lid=.24,mz=W,mouth='grin')+A(120,66,map_,-4,1.15)+sp(206,96,14))],
 fikry=[T(C,0,sun(Y)+K_(FUR['taro'],lid=.36,mouth='tongue',mz=CM)),
  T(P,0,rays('#f5a6ff')+A(120,150,heart(RD),-6,2.6)+sp(44,60,16,W)+sp(200,240,16,V)),
  T(G,0,blob(V)+K_(FUR['asep'],lid=.58,mz=W,hat=headband())+A(120,60,book,-5,.9)),
  T(Y,0,rays('#ffe564')+A(120,150,play,0,2)+sp(42,50,14,V)+sp(204,246,16,V)),
  T(V,0,sun(P)+K_(FUR['kael'],lid=.24,mouth='grin',mz=CM,brow=6)),
  T(C,0,blob(G)+K_(Y,lid=.42,mouth='grin',mz=CM)+A(180,64,heart(P),12,.9))],
 konsultasi=[T(V,0,blob(P)+K_(CM,lid=.3,specs=glasses,mz=W,tabby=0)+A(66,62,bub(Y),-6)+sp(200,60,16)),
  T(Y,0,rays('#ffe564')+A(120,150,bulb,0,2.6)+sp(40,60,14,V)+sp(206,250,16,V)),
  T(P,0,sun(C)+K_(V,lid=.42,mz=CM,mouth='tongue')+A(172,66,bub(W),6)),
  T(G,0,blob(Y)+K_(CM,226,.74,lid=.55,specs=glasses,mz=W,tabby=0)+A(120,66,book,-5,1.25)),
  T(C,0,rays('#5bdef8')+A(92,112,bub(P),-6,1.6)+A(156,212,bub(CM),6,1.5)),
  T(V,0,sun(P)+K_(Y,lid=.24,mouth='grin',mz=CM)+A(120,62,heart(RD),0,1.2)+sp(44,80,14)+sp(200,100,12,C))],
 tiktok=[T(G,0,sun(C)+K_(P,lid=.3,mouth='grin',mz=CM)+A(78,60,note.replace(CM,V),-8,.8)),
  T(V,0,rays('#a964ff')+A(120,150,play,0,2)+sp(44,50,16)+sp(200,246,14,G)),
  T(Y,0,blob(P)+K_(CM,lid=.5,mz=W)+A(166,60,note.replace(CM,V),8,.8)),
  T(C,0,sun(Y)+K_(V,lid=.24,mouth='grin',mz=CM,r=-10)+A(76,60,heart(P),-12)+A(174,74,heart(RD),14,.7)),
  T(P,0,blob(G)+K_(Y,lid=.42,mouth='tongue',mz=CM)+sp(48,52,14,W)+sp(194,60,16,W)),
  T(G,0,rays('#5cfcbb')+A(120,150,note.replace(CM,V),0,2.2)+sp(46,230,16,W))],
 store=[T(P,0,blob(Y)+K_(V,226,.74,lid=.3,mouth='grin',mz=CM)+A(120,64,bag.replace(P,G),4,1.15)),
  T(C,0,rays('#5bdef8')+A(120,150,shirt,-4,1.9)+sp(40,56,14)+sp(204,240,16)),
  T(P,0,sun(G)+K_(CM,lid=.42,mz=W)+A(188,70,tag,-14,1.05)),
  T(Y,0,blob(C)+K_(P,232,.7,lid=.3,mz=CM,mouth='smug')+A(120,70,box.replace(Y,CM),0,1.25)),
  T(V,0,rays('#a964ff')+A(120,146,bag,-5,2.1)+sp(206,60,16)),
  T(G,0,sun(P)+K_(Y,lid=.24,mouth='tongue',mz=CM)+A(56,66,shirt,-10,.8)+A(188,66,tag.replace(Y,CM),10,.8))])
def photos(k): return sorted(f.replace(os.sep,'/') for f in glob.glob(f'posts/{k}/*') if f.rsplit('.',1)[-1].lower() in('jpg','jpeg','png','webp'))
def tiles(k): 
    ph=photos(k);return [f'<img src="{f}" alt="" loading="lazy">' for f in ph] or FEED[k]
def prof(k,url,name,plat,desc,av,c1,shape,X,lagi='',isi=''):
    t=tiles(k);lis=''.join(f'\n<!-- gambar {i} --><a class="post" {X} href="{isi or url}" tabindex="-1" aria-hidden="true">{x}</a>' for i,x in enumerate(t,1))+'\n'
    return f'<article class="prof {shape}" style="--g:{c1}"><div class="who"><span class="cincin">{av}</span>\n<div><h3>{name.replace('.','.<wbr>').replace('muhammadfikry','muhammad<wbr>fikry') if len(name)>18 else name}</h3>{f'<p>{desc}</p>' if desc else ''}</div>\n<a class="kunjung" {X} href="{url}">Buka {plat}</a>{lagi}</div><div class="rel" tabindex="0" role="region" aria-label="Postingan {name}">{lis}</div></article>'
