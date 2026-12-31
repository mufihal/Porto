from cats import *
from art import shoe
from astro import *
K='#000';V='#9945ff';G='#19fb9b';C='#1fd0f5';Y='#ffd512';P='#f087ff';CM='#f3ead7';DG='#0d7a4e';TL='#14606e'
def sp(x,y,r,f=Y):  # bintang empat sudut
    return f'<path class="tw" d="M{x} {y-r}Q{x+r*.16} {y-r*.16} {x+r} {y}Q{x+r*.16} {y+r*.16} {x} {y+r}Q{x-r*.16} {y+r*.16} {x-r} {y}Q{x-r*.16} {y-r*.16} {x} {y-r}Z" fill="{f}"/>'
def pf(d,f,x=''): return f'<path d="{d}" fill="{f}" stroke="{K}" stroke-width="3.500" stroke-linejoin="round" {x}/>'
def raw(d,f,x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def tube(ds,f,hi,ink,w=64):
    s=''
    for d in ds: s+=f'<path d="{d}" class="l" stroke="{K}" stroke-width="{w+9}"/><path d="{d}" class="l" stroke="{f}" stroke-width="{w}"/>'
    for d in hi: s+=f'<path d="{d}" class="l" stroke="#fff" stroke-opacity=".62" stroke-width="10"/>'
    for d in ink: s+=f'<path d="{d}" class="l" stroke="{K}" stroke-width="4"/>'
    return s
def paper(x,y,r,d,hole,shade): return f'<g transform="translate({x} {y}) rotate({r} 60 65)">'+pf(d,CM)+raw(shade,'#a9a08f')+raw(hole,K)+'</g>'
def LT(i,x): return f'<g class="lt" style="--i:{i}"><g class="li">{x}</g></g>'
def lettering():
    s=''
    # FOLIO: huruf pipa mengilap
    s+=LT(5,tube(['M176 292C150 340 168 410 142 494','M262 262C226 222 178 236 172 306','M92 396C140 366 184 402 246 370'],V,['M183 300C186 274 200 262 214 260','M156 420C156 440 152 456 148 470','M112 380C126 374 138 376 150 378'],['M236 262C246 268 254 274 260 282','M166 440C164 460 160 474 156 486','M214 390L236 382']))
    s+=LT(6,tube(['M352 306C268 296 246 388 284 446C326 500 416 474 420 392C422 326 366 290 318 326'],C,['M270 392C270 364 282 344 300 334','M286 440L294 450'],['M404 440C396 456 382 468 366 474','M300 356C290 374 288 392 292 410']))
    s+=LT(7,tube(['M496 250C462 326 462 398 474 440C490 492 552 484 588 446'],Y,['M484 276C472 306 466 332 464 356','M500 462C512 468 526 466 538 460'],['M486 380C486 404 490 420 498 434','M562 470L582 452']))
    s+=LT(8,tube(['M634 340C626 388 642 436 632 482'],P,['M624 352C622 370 624 384 626 396'],['M646 426C648 444 646 460 644 474'])+f'<circle cx="640" cy="266" r="37" fill="{P}" stroke="{K}" stroke-width="5"/><path d="M622 260C624 250 630 246 638 244" class="l" stroke="#fff" stroke-opacity=".7" stroke-width="9"/>')
    s+=LT(9,tube(['M764 288C676 300 662 432 746 474C842 504 890 380 834 316C800 276 742 288 724 330'],G,['M694 392C692 360 704 334 722 318','M712 438L720 448','M838 352C846 370 848 388 844 402'],['M836 440C824 456 808 466 790 470','M738 350C726 372 724 396 732 420']))
    # PORTO: huruf potongan kertas
    s+=LT(0,paper(158,92,-15,'M-4 6L96-14Q142 28 96 72L58 78L66 142L4 150Z','M44 22L80 18L74 48L48 50Z','M58 78L66 142L46 145L44 80Z'))
    s+=LT(1,paper(296,58,-5,'M54-8L120 18L130 84L70 132L2 100L-6 28Z','M62 34L90 62L62 92L38 62Z','M70 132L130 84L128 66L68 114Z'))
    s+=LT(2,paper(434,46,4,'M4-4L90 0Q138 36 92 74L134 140L74 142L56 104L52 144L-6 138Z','M50 22a15 15 0 1 0 .1 0Z','M92 74L134 140L118 141L74 78Z'))
    s+=LT(3,paper(574,60,8,'M-8 10L132-8L128 44L90 48L98 142L40 146L42 54L-4 58Z','M0 0','M90 48L98 142L84 143L76 49Z'))
    s+=LT(4,paper(706,90,14,'M58-10Q134-6 132 62Q128 136 60 134Q-8 130-6 60Q-4-8 58-10Z','M42 40L86 36L84 84L44 88Z','M60 134Q128 136 132 62L118 60Q112 120 58 120Z'))
    # serpihan
    s+=raw('M452 6l22-14 16 14 20-16 10 14-30 26-16-14-14 10Z',CM)+raw('M806 34l26 12-8 16-26-12Z',P)+raw('M560 250l44-52 20 16-46 52Z',P,f'stroke="{K}" stroke-width="4"')+raw('M394 498l26-40 20 12-14 22 26 16-12 20Z',CM,f'stroke="{K}" stroke-width="4"')
    s+=sp(120,250,30)+sp(878,262,38)+raw('M330 388l14-14 14 14-14 14Z',Y)+raw('M770 384l14-14 14 14-14 14Z',CM)+raw('M80 330l12-12 12 12-12 12Z',CM)+raw('M892 420l20-18 12 14-20 18Z',C)
    return f'<svg viewBox="46 -14 900 552" class="letter" role="img" aria-label="Portofolio">{s}</svg>'
# Huruf potongan kertas untuk judul: lebar dan bentuknya. Tinggi tiap huruf kira-kira 140.
KERTAS=dict(
 G=(124,'M112 8L104 48L66 38Q46 40 44 72Q46 106 74 102L76 94L58 92L62 58L122 60L118 128Q90 150 54 144Q-4 134 0 70Q6-4 66-6Z'),
 T=(122,'M-4 8L122-6L118 36L82 40L90 142L36 146L40 44L0 48Z'),
 E=(112,'M4 0L112-6L108 32L52 36L54 54L96 50L94 84L56 88L58 108L114 102L110 142L0 146Z'),
 M=(156,'M0 140L10-2L54-6L78 52L104-8L146 0L156 142L110 144L106 72L88 112L66 112L50 70L46 146Z'),
 U=(120,'M0-2L48-6L50 84Q58 108 74 82L72-4L120 2L116 92Q104 148 58 146Q6 142 2 90Z'),
 K=(134,'M2-4L48 0L46 46L82-8L134 2L88 62L136 140L80 146L48 92L46 142L-4 138Z'),
 A=(130,'M44-6L90-2L134 142L86 146L80 118L50 118L42 144L-6 138ZM64 40L53 86L78 86Z'),
 N=(124,'M0 142L4-4L50-2L82 66L80-6L126 0L122 144L78 142L44 74L46 146Z'),
 S=(114,'M112 6L104 44L62 36Q44 38 54 50L96 64Q126 84 110 120Q90 152 40 144L2 134L10 96L54 106Q74 106 66 94L26 78Q-6 60 8 24Q28-10 72-4Z'),
 Y=(128,'M-6 0L46-6L64 44L84-6L134 2L88 82L90 144L42 146L42 84Z'),
 D=(124,'M0-4L60-2Q128 8 124 72Q118 142 54 144L-4 140ZM46 40L44 102Q76 102 78 70Q78 42 46 40Z'),
 I=(52,'M4-2L54-6L50 144L-2 140Z'))
def kertas(d):
    tebal=''.join(f'<path d="{d}" transform="translate({n} {n*.6:g})"/>' for n in(3,6,9,12))
    return f'<g fill="#a9a08f" fill-rule="evenodd">{tebal}</g><path d="{d}" fill="{CM}" fill-rule="evenodd" stroke="{K}" stroke-width="3.500" stroke-linejoin="round"/>'
def baris(teks):
    s='';i=0
    for x,y,kata in teks:
        for n,h in enumerate(kata):
            if h==' ':x+=44;continue
            w,d=KERTAS[h];r=(-7,4,-3,6,-5,3,7,-4)[(n+len(kata))%8];dy=(0,-12,6,-6,10,-8,4)[n%7]
            s+=LT(i,f'<g transform="translate({x} {y+dy}) rotate({r} {w/2:g} 70)">{kertas(d)}</g>');x+=w+15;i+=1
    return s
def judul_temukan():
    s=baris([(128,34,'TEMUKAN'),(14,226,'SAYA DI SINI')])
    s+=sp(62,92,34)+sp(1172,56,36)+raw('M1136 128l26 12-8 16-26-12Z',P)+raw('M20 176l20-18 12 14-20 18Z',C)+raw('M1196 178l12-12 12 12-12 12Z',CM)+raw('M96 20l18 6-6 16-18-6Z',G)
    return f'<svg viewBox="-10 0 1230 400" class="judul temukan" role="img" aria-label="Temukan saya di sini">{s}</svg>'
def judul_game():
    s=baris([(62,34,'GAME'),(74,222,'SAYA')])
    s+=sp(676,60,30)+sp(24,300,26)+raw('M668 214l26 10-7 17-26-10Z',G)+raw('M12 150l18-10 9 16-18 10Z',C)+raw('M676 330l13-13 13 13-13 13Z',P)
    return f'<svg viewBox="-10 0 720 400" class="judul" role="img" aria-label="Game saya">{s}</svg>'
def terapung(x,y,sc,r,f,aksen,kaki,headkw,belakang='',depan='',kr=0,lama=6,mulai=0,api=1,ekor='M30-6Q110 4 104-62Q100-96 124-104'):
    """Astronot melayang. Titik 0,0 di pinggul, r memutar seluruh badan, kr memutar kepala saja."""
    s=(api_dorong(-44,-34,10,.8)+api_dorong(44,-34,-10,.8) if api else '')+flimb(ekor,28,f)+ransel(-74,-150,148,120,aksen)
    s+=belakang+kaki+limb('M0-26V-104',108,CM)+limb('M-46-18H46',20,aksen)
    s+=panel(0,-78,.92,C if aksen!=C else P)+limb('M-52-130Q0-112 52-130',22,aksen)
    s+=f'<g transform="rotate({kr} 0 -140)">'+g(0,-252,kepala(f,aksen,**headkw),0,.74)+'</g>'+depan
    return f'<g transform="translate({x} {y})"><g class="apung" style="animation-duration:{lama}s;animation-delay:-{mulai}s"><g transform="rotate({r}) scale({sc})">{s}</g></g></g>'
def betis(d,pita,x,y,r,aksen,fl=0): return limb(d,52,CM)+limb(pita,56,aksen)+g(x,y,shoe(aksen),r,1.05,fl)
def lengan(d,aksen): return limb(d,42,CM)
def kru_kiri():
    # roket kecil terbang di kejauhan
    s=g(440,478,api_dorong(0,4,0,1.1)+roket(0,0,.62,P,V),38)
    # kucing ungu meluncur ke arah meteor sambil menunjuk
    s+=terapung(364,296,.68,56,V,Y,
        betis('M24-14Q58 50 30 118','M36 88L33 102',30,130,34,Y)+betis('M-24-14Q-50 40-34 92Q-24 124-54 142','M-34 98L-36 112',-62,146,66,Y),
        dict(lid=.12,mouth='grin',tx=14,mz=CM),kr=-34,lama=5.2,mulai=1.4,
        belakang=lengan('M46-108Q122-130 142-250',Y)+g(144,-256,paw('point',Y),6,.95),depan=lengan('M-46-108Q-112-72-116 4',Y)+g(-116,10,paw('open',Y),186,.8),ekor='M-20-6Q-96 14-100 84Q-100 116-124 126')
    # kucing kuning duduk bersila di udara sambil mencatat di tablet
    tab=f'<rect x="-66" y="-50" width="132" height="92" rx="12" fill="{V}" stroke="{K}" stroke-width="4"/><rect x="-54" y="-39" width="108" height="70" rx="6" fill="{KACA}"/>'+c(0,-4,17,ORG)+p('M-34 18q34 14 68-2','none',f'style="stroke:{G}"')
    s+=terapung(126,424,.74,-11,Y,P,
        betis('M20-8Q124-6 104 44Q84 74 10 58','M48 66L34 64',-14,56,170,P,1)+betis('M-20-8Q-124-6-104 44Q-84 82 0 72','M-46 78L-32 78',18,72,0,P),
        dict(lid=.3,mouth='smug',tx=14,mz=CM),lama=6.4,mulai=3,api=0,
        depan=g(4,-46,tab,-4,.95)+lengan('M-48-108Q-112-80-74-34',P)+g(-68,-34,paw('grip',P),60,.75)+lengan('M48-108Q112-80 80-34',P)+g(76,-32,paw('grip',P),-60,.75))
    return svg('-60 40 660 500',s,'kru kiri','Dua kucing astronot melayang, satu bersila mencatat di tablet dan satu meluncur menunjuk meteor')
def meteor():
    """Meteor kecil yang melayang. Batunya berputar pelan, kerikilnya mengitari."""
    kawah=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#c4502a" stroke="{K}" stroke-width="3.500"/><path d="M{x-a*.6:g} {y+b*.45:g}q{a*.6:g} {b*.5:g} {a*1.2:g} 0" class="l" stroke="#ffc07a" stroke-width="4"/>' for x,y,a,b in((-34,-30,25,20),(36,14,31,25),(-26,46,17,14),(28,-52,13,10),(-66,10,10,9)))
    inti=pf('M-20-98Q34-108 66-72Q104-44 96 4Q100 56 54 82Q14 108-34 92Q-88 80-94 26Q-108-24-74-62Q-54-92-20-98Z',ORG)+raw('M58-78Q104-44 96 4Q100 56 54 82Q14 108-34 92Q34 84 58 36Q80-16 58-78Z','#e0662f')+kawah
    kerikil=''.join(g(x,y,pf('M-12-6L2-13L13-3L8 11L-8 10Z',f),0,k) for x,y,k,f in((150,-14,1.1,ORG),(-138,54,.8,Y),(-70,-128,.9,P),(88,126,.7,C)))
    s=''
    s+=f'<g class="melayang"><g transform="translate(190 176)"><circle r="138" fill="{ORG}" fill-opacity=".13"/><circle r="118" fill="{Y}" fill-opacity=".16"/><g class="putar">{inti}</g><path d="M-68-42A82 82 0 0 1-28-76" class="l" stroke="#fff" stroke-opacity=".6" stroke-width="10"/><g class="orbit">{kerikil}</g></g></g>'
    s+=sp(44,70,17)+sp(340,262,14,CM)
    return svg('-10 -10 400 372',s,'meteor','Meteor kecil berwarna jingga melayang')
def kru_kanan():
    # satelit kecil di kejauhan
    s=g(96,104,limb('M-96 0H96',10,CM)+''.join(pf(f'M{x}-30h70v60h-70Z',C)+p(f'M{x+35}-30v60M{x} 0h70') for x in(-124,54))+pf('M-34-34H34V34H-34Z',CM)+c(0,0,15,V)+limb('M0-34V-56',9,CM)+c(0,-62,9,P),-24,.62)
    # kucing kecil jungkir balik sambil meneropong meteor
    s+=terapung(104,312,.58,-158,CM,C,
        betis('M22-12Q96-4 84 60Q78 84 100 108','M88 80L94 94',108,116,-30,C)+betis('M-22-12Q-70 30-40 84Q-28 108-44 126','M-36 92L-36 106',-48,134,24,C,1),
        dict(lid=.1,mouth='tongue',tx=16,mz=W),lama=5.6,mulai=2.2,api=0,
        depan=lengan('M-48-108Q-118-96-126-26',C)+g(-126,-20,paw('open',C),190,.8)+g(112,-196,lup(),24,1.2)+lengan('M48-108Q120-100 108-172',C)+g(108,-168,paw('grip',C),10,.8))
    # kucing besar merentang dan meraih meteor
    s+=terapung(456,372,.86,-16,P,G,
        betis('M24-14Q120 10 128 92','M128 66L128 80',132,106,-14,G)+betis('M-24-14Q-104 20-62 86Q-46 112-78 134','M-58 96L-58 110',-86,142,48,G),
        dict(lid=.18,mouth='grin',tx=-16,mz=CM),kr=8,lama=6.8,mulai=.6,
        belakang='<g class="hai" style="transform-origin:-46px -110px">'+lengan('M-42-108Q-142-112-182-218',G)+g(-184,-222,paw('open',G),-20,1.05)+'</g>',depan=lengan('M46-108Q126-116 158-44',G)+g(160,-38,paw('open',G),160,.95))
    return svg('-30 40 660 500',s,'kru kanan','Kucing astronot besar melayang meraih ke arah meteor, ditemani kucing kecil jungkir balik membawa kaca pembesar')
def api_dorong(x,y,r=0,s=1): return g(x,y,'<g class="dorong">'+pf('M-22 0Q-34 44 0 92Q34 44 22 0Z',P)+pf('M-11 0Q-16 26 0 54Q16 26 11 0Z',Y)+'</g>',r,s)
def fly_left():
    s=planet_(110,170,92,G,'#0fbf76',Y)
    s+=flimb('M150 420Q60 440 40 370Q34 340 10 340',30,Y)
    s+=api_dorong(128,424,24,1.05)+g(172,362,ransel(-62,-80,124,150,P),8)
    s+=limb('M190 430Q130 470 90 440',62,CM)+g(84,436,shoe(V),70,1.3)
    s+=limb('M216 440Q330 470 270 540Q240 580 200 590',66,CM)+limb('M290 510L280 524',70,V)+g(196,588,shoe(V),42,1.5)
    s+=limb('M206 316L204 410',126,CM)+limb('M150 436H256',22,V)
    s+=limb('M160 306Q104 334 62 306',48,CM)+g(56,302,paw('open',V),-78,.9)
    s+=panel(214,376,1.05,C)+limb('M152 316Q210 338 264 312',24,V)
    s+=g(214,176,kepala(Y,V,lid=.2,mouth='grin',tx=14,mz=CM),6,.8)
    s+=pf('M384 262L510 214L540 300L420 356Z',V)+pf('M356 120L492 82L516 212L384 260Z',C)+pf('M372 134L480 104L498 202L394 240Z',KACA)
    s+=raw('M392 170l14-5M414 214l16-6M456 126l10-3M470 178l8-3',CM,f'stroke="{CM}" stroke-width="5" stroke-linecap="round"')
    s+=limb('M254 316Q356 320 424 206',48,CM)+g(428,198,paw('open',V),40,1)
    s+=sp(546,70,16)+raw('M500 330l18 6-6 16-18-6Z',Y)
    return svg('-20 0 590 660',s,'fly','Kucing astronot kuning melayang dengan ransel roket')
def fly_right():
    s=planet_(520,150,64,P,'#c257d6')+raw('M540 420C580 400 590 360 580 330C610 370 590 440 530 446Z',P)
    s+=api_dorong(190,642,10,1)+api_dorong(300,626,-14,1)
    s+=pf('M130 612Q240 576 362 566Q366 604 318 626Q230 660 160 648Q130 636 130 612Z',G)+limb('M176 624L320 598',12,Y)
    s+=flimb('M330 400Q420 440 440 370Q444 340 470 336',30,CM)
    s+=g(330,356,ransel(-56,-78,112,150,C),-8)
    s+=limb('M290 420Q400 420 440 480',62,CM)+limb('M424 458L434 472',66,C)+g(462,508,shoe(C),-42,1.45)
    s+=limb('M270 430Q220 480 246 560',62,CM)+limb('M240 530L243 542',66,C)+g(246,584,shoe(C),-8,1.35,1)
    s+=limb('M292 316L280 410',126,CM)+limb('M226 432H336',22,C)
    s+=limb('M340 306Q404 344 456 300',48,CM)+g(464,292,paw('open',C),42,.95)
    s+=panel(284,376,1.05,P)+limb('M236 312Q290 336 348 316',24,C)
    s+=g(286,176,kepala(CM,C,lid=.24,mouth='grin',tx=-14,mz=W),-6,.8)
    s+=pf('M40 210L150 190L160 280L56 300Z',P)+pf('M56 300L160 280L176 312L70 334Z',V)
    s+=limb('M240 312Q160 320 92 240',48,CM)+g(84,236,paw('open',C),-60,1)
    s+=sp(20,150,14,C)+raw('M10 330l18-6 6 16-18 6Z',G)
    return svg('-10 0 620 740',s,'fly','Kucing astronot krem berdiri di papan roket')
def corner_l():
    s=batu(120,350,330,150)+limb('M210 400Q312 384 304 306',52,CM)+g(302,300,paw('open',G),12,1)
    s+=limb('M130 330V420',170,CM)+limb('M66 336Q130 362 194 336',26,G)
    s+=g(134,206,kepala(P,G,lid=.36,mouth='smug',tx=18,mz=CM),8,.82)+sp(34,60,20)
    return svg('0 0 360 330',s,'cl')
def corner_r():
    s=planet_(250,250,118,P,'#c257d6',Y)+planet_(110,110,40,C,'#1496b8')+batu(300,344,260,64)+sp(196,60,24)+raw('M40 250l26 10-8 20-26-10Z',V)+raw('M330 60l22-18 14 26-22 18Z',G)
    return svg('0 0 370 330',s,'cr')
