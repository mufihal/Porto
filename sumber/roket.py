"""Roket besar berisi desain. Pintunya elemen HTML supaya bisa dibuka, badannya gambar.
Gambar desain dibaca otomatis dari folder desain/ di sebelah index.html, urut menurut nama berkas."""
import os,html
from camp import *
WARNA=[P,G,C,Y,V]
def judul_desain():
    lebar=lambda k:sum(KERTAS[h][0]+15 for h in k)-15
    n=max(lebar('DESAIN'),lebar('SAYA'))+130;x=lambda k:(n-lebar(k))/2
    s=baris([(x('DESAIN'),34,'DESAIN'),(x('SAYA'),222,'SAYA')])
    s+=sp(n-30,70,30)+sp(x('SAYA')-60,300,26)+raw(f'M{n-120:g} 300l26 10-7 17-26-10Z',C)+raw('M20 60l18-10 9 16-18 10Z',P)
    return f'<svg viewBox="-10 0 {n+20:g} 400" class="judul" role="img" aria-label="Desain saya">{s}</svg>'
def badan():
    b='M400 10C590 100 692 250 692 450C692 640 680 800 640 930H160C120 800 108 640 108 450C108 250 210 100 400 10Z'
    s=''.join(api_dorong(x,948,0,k) for x,k in((262,.95),(400,1.15),(538,.95)))
    s+=pf('M130 640Q10 730 14 930L30 1000Q90 920 176 900ZM670 640Q790 730 786 930L770 1000Q710 920 624 900Z',V)+raw('M52 880Q74 780 124 722',"none",f'stroke="#fff" stroke-opacity=".35" stroke-width="10" stroke-linecap="round"')
    s+=pf('M210 924H590L616 966H184Z',GELAP)
    s+=f'<clipPath id="bdn"><path d="{b}"/></clipPath><g clip-path="url(#bdn)"><path d="{b}" fill="{CM}"/><path d="M560 0H700V940H590Q650 700 640 450Q632 220 520 60Z" fill="#cfc6b3"/><path d="M0 0H800V96Q400 150 0 96Z" fill="{P}" stroke="{K}" stroke-width="5"/><path d="M0 848H800V940H0Z" fill="{V}" stroke="{K}" stroke-width="5"/></g><path d="{b}" fill="none" stroke="{K}" stroke-width="6"/>'
    s+=raw('M172 330Q196 230 262 164','none','stroke="#fff" stroke-width="14" stroke-linecap="round"')
    s+=c(400,226,98,Y)+g(400,226,kepala(P,G,antena=0,lid=.2,mouth='grin',mz=CM),0,.47)
    s+=''.join(c(x,y,7,'#a9a08f') for x,y in((150,470),(148,560),(152,650),(650,470),(652,560),(648,650)))
    s+=f'<rect x="160" y="335" width="480" height="520" rx="66" fill="{GELAP}" stroke="{K}" stroke-width="6"/>'
    return f'<svg viewBox="0 0 800 1060" class="lambung" role="img" aria-label="Roket besar dengan pilot kucing astronot">{s}</svg>'
def muka_pintu():
    roda=''.join(f'<path d="M0 0L{x} {y}" class="l" stroke="{K}" stroke-width="22"/><path d="M0 0L{x} {y}" class="l" stroke="{CM}" stroke-width="13"/>' for x,y in((0,-74),(64,37),(-64,37)))
    roda+=f'<circle r="78" fill="none" stroke="{K}" stroke-width="30"/><circle r="78" fill="none" stroke="{CM}" stroke-width="21"/>'+c(0,0,24,P)
    s=f'<rect x="4" y="4" width="452" height="492" rx="58" fill="{G}" stroke="{K}" stroke-width="7"/><rect x="34" y="34" width="392" height="432" rx="40" fill="none" stroke="#0fbf76" stroke-width="9"/>'
    s+=''.join(c(x,y,8,CM) for x,y in((34,120),(34,250),(34,380),(426,120),(426,250),(426,380)))
    s+=f'<g transform="translate(230 190)"><g class="roda">{roda}</g></g><text x="230" y="372" text-anchor="middle" font-family="Dela Gothic One,sans-serif" font-size="58" fill="#000">buka</text><text x="230" y="424" text-anchor="middle" font-family="Dela Gothic One,sans-serif" font-size="34" fill="#000">pintunya</text>'
    return f'<svg viewBox="0 0 460 500" class="muka" aria-hidden="true">{s}</svg>'
def balik_pintu():
    s=f'<rect x="4" y="4" width="452" height="492" rx="58" fill="#0fbf76" stroke="{K}" stroke-width="7"/>'+''.join(f'<rect x="60" y="{y}" width="340" height="96" rx="20" fill="#0b8f58" stroke="{K}" stroke-width="5"/>' for y in(60,202,344))
    return f'<svg viewBox="0 0 460 500" class="balik" aria-hidden="true">{s}</svg>'
def daftar():
    if not os.path.isdir('desain'):return []
    return sorted((f for f in os.listdir('desain') if f.lower().endswith(('.png','.jpg','.jpeg','.webp','.svg','.gif'))),key=str.lower)
def karya():
    L=daftar();r=''
    for i,f in enumerate(L,1):
        nama=os.path.splitext(f)[0].lstrip('0123456789-_ ').replace('-',' ').replace('_',' ').strip().capitalize() or f'Desain {i}'
        r+=f'\n<!-- desain {i} --><li><button type="button" class="karya"><img src="desain/{html.escape(f)}" alt="{html.escape(nama)}" loading="lazy"></button></li>'
    for i in range(len(L)+1,5 if not L else 0):
        w=WARNA[(i-1)%5]
        gb=f'<svg viewBox="0 0 200 200" aria-hidden="true">'+pf('M34 38H166V162H34Z',CM)+pf('M48 52H152V130H48Z',w)+pf('M48 130L82 92L106 116L126 98L152 130Z',KACA)+c(128,74,11,W)+g(150,142,pf('M-9-70H9V6L0 26L-9 6Z',Y)+pf('M-9-70H9V-54H-9Z',P)+raw('M-4 14L0 26L4 14Z',K),36,.9)+'</svg>'
        r+=f'\n<!-- desain {i} --><li><div class="karya kosong">{gb}<b>Desain {i}</b><span>Segera hadir</span></div></li>'
    return r+'\n'
def bagian(bits,sudut=""):
    pn=lambda d:f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    return f'''<section class="desain" id="desain">{bits}
<div class="mid"><h2>{judul_desain()}</h2><p>Buka pintu roketnya untuk melihat isinya.</p></div>
<div class="rkt" id="rkt" data-buka="ya">{badan()}
<div class="kabin" id="kabin"><ul class="rak" tabindex="0" aria-label="Kumpulan desain">{karya()}</ul></div>
<button class="pintu" id="pintu" type="button" aria-expanded="true" aria-controls="kabin" aria-label="Tutup pintu roket">{muka_pintu()}{balik_pintu()}</button>
<div class="kendali"><button type="button" id="mundur" aria-label="Desain sebelumnya">{pn('M15 5L8 12L15 19')}</button><button type="button" id="tutup">Tutup pintu</button><button type="button" id="maju" aria-label="Desain berikutnya">{pn('M9 5L16 12L9 19')}</button></div></div>
<dialog class="besar-desain" id="layar" aria-label="Desain ukuran penuh"><img alt=""><button type="button">Tutup</button></dialog>{sudut}</section>'''
