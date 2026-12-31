"""Kucing astronot yang memegang handphone di atas kartu akun. Tiap pose adalah kelompok gambar sendiri yang ditampilkan lewat CSS."""
from camp import *
def pose(n,s): return f'<g class="k {n}">{s}</g>'
BULU=P;SARUNG=G
def lengan_atas():
    a=limb('M150 306Q64 292 42 202',52,CM)+limb('M50 232L44 212',56,SARUNG)+g(40,200,paw('open',SARUNG),-14,1.1)
    b=limb('M270 306Q356 292 378 202',52,CM)+limb('M370 232L376 212',56,SARUNG)+g(380,200,paw('open',SARUNG),14,1.1)
    return f'<g class="kibas">{a}</g><g class="kibas dua-k">{b}</g>'
def kaki(d1,d2,x1,y1,r1,x2,y2,r2):
    return limb(d1,62,CM)+g(x1,y1,shoe(SARUNG),r1,1.25)+limb(d2,62,CM)+g(x2,y2,shoe(SARUNG),r2,1.25)
def kucing():
    s=flimb('M250 420Q350 440 346 360Q342 320 372 314',30,BULU)+ransel(118,290,184,150,V)
    s+=api_dorong(146,436,10,.95)+api_dorong(276,436,-10,.95)
    s+=pose('layang',limb('M232 424Q276 506 206 560',62,CM)+limb('M238 536L226 547',66,V)+g(196,570,shoe(SARUNG),62,1.25)
        +limb('M186 424Q72 418 92 506',62,CM)+limb('M88 484L90 496',66,V)+g(94,528,shoe(SARUNG),28,1.25,1))
    s+=pose('lari-a',kaki('M196 424Q150 480 84 486','M226 424Q320 440 316 540',74,494,66,322,560,-14))
    s+=pose('lari-b',kaki('M196 424Q240 500 176 560','M226 424Q190 500 250 566',160,574,34,262,586,-4))
    s+=limb('M210 320V414',138,CM)+limb('M154 440H266',24,V)+panel(210,378,1.1,C)+limb('M150 318Q210 342 270 318',24,SARUNG)
    s+=pose('angkat',lengan_atas())
    s+=pose('tenang',g(210,152,kepala(BULU,SARUNG,lid=.34,mouth='grin',mz=CM),0,.82))
    s+=pose('kaget',g(210,146,kepala(BULU,SARUNG,lid=0,mouth='o',mz=CM,brow=-13),0,.82)
        +raw('M394 70C410 94 414 106 402 114C388 120 378 106 394 70Z',C)+raw('M22 60C38 84 42 96 30 104C16 110 6 96 22 60Z',C)
        +p('M84-2L64-24M336-2L356-24M130-30L120-54M290-30L300-54','none','style="stroke:#ffd512;stroke-width:9"'))
    return f'<svg viewBox="0 -40 420 680" class="badan" role="img" aria-label="Kucing astronot memakai helm">{s}</svg>'
def cakar():
    s=pose('pegang',limb('M134 316Q60 364 112 420',48,CM)+g(118,420,paw('grip',SARUNG),80,.98)+limb('M286 316Q360 364 308 420',48,CM)+g(302,420,paw('grip',SARUNG),-80,.98))
    return f'<svg viewBox="0 -40 420 680" class="cakar" aria-hidden="true">{s}</svg>'
def hape():
    t=lambda k,a,b:f'<g class="{k}" text-anchor="middle" font-family="Dela Gothic One,sans-serif" font-size="35" fill="#000"><text x="70" y="98">{a}</text><text x="70" y="136">{b}</text></g>'
    return ('<svg viewBox="-4 -4 148 238" aria-hidden="true">'+f'<rect width="140" height="230" rx="24" fill="{CM}" stroke="#000" stroke-width="5"/><rect x="11" y="13" width="118" height="204" rx="15" fill="{G}" stroke="#000" stroke-width="4"/>'
      +raw('M11 60L129 20V28Q129 13 114 13H26Q11 13 11 28Z','#8dffd0')+f'<rect x="50" y="21" width="40" height="9" rx="4.500" fill="#000"/>'+t('t1','klik','here')+t('t2','klik','lagi')
      +f'<circle cx="70" cy="178" r="17" fill="{V}" stroke="#000" stroke-width="4"/><circle class="denyut" cx="70" cy="178" r="17" fill="none" stroke="{V}" stroke-width="5"/></svg>')
def panggung():
    return f'''<div class="panggung" id="panggung" data-s="tutup" hidden><div class="adegan"><div class="kucing">{kucing()}</div>
<button class="hape" id="hape" type="button" aria-expanded="false" aria-controls="akun" aria-label="Klik here: tampilkan akun sosial media saya">{hape()}</button>{cakar()}</div></div>'''
