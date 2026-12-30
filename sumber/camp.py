from cats import *
from art import shoe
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
def tree(x,y,s,f,sh): return f'<g transform="translate({x} {y}) scale({s})">'+raw('M0-300C50-230 84-160 92-110L66-116C96-50 112 10 112 70L-112 70C-112 10-96-50-66-116L-92-110C-84-160-50-230 0-300Z',f)+raw('M0-300C50-230 84-160 92-110L66-116C96-50 112 10 112 70L40 70C60-60 40-200 0-300Z',sh)+f'<rect x="-13" y="70" width="26" height="40" fill="{V}"/></g>'
def bush(x,y,s,f,sh,dot): return f'<g transform="translate({x} {y}) scale({s})">'+raw('M0 0C-90-10-120-90-80-130C-120-180-80-250-30-240C-30-320 70-320 70-240C130-230 130-150 100-120C140-70 90 0 0 0Z',f)+raw('M70-240C130-230 130-150 100-120C140-70 90 0 0 0C80-40 60-90 50-120C80-160 70-210 70-240Z',sh)+''.join(f'<circle cx="{a}" cy="{b}" r="9" fill="{dot}"/>' for a,b in((-60,-170),(-20,-210),(-50,-80),(20,-260)))+'</g>'
def grass(x,y,f=G,s=1): return f'<g transform="translate({x} {y}) scale({s})">'+raw('M-44 0C-40-14-34-20-30-22C-26-14-22-10-20-8C-16-30-8-46 0-54C6-40 8-24 8-12C14-26 24-36 34-40C32-24 34-10 40 0Z',f)+'</g>'
def mush(x,y,s,f,d,st): return f'<g transform="translate({x} {y}) scale({s})">'+pf('M-13 0Q-6-30-11-58H11Q6-30 13 0Z',st)+pf('M-52-50Q-46-108 0-110Q46-108 52-50Q0-34-52-50Z',f)+f'<ellipse cx="-20" cy="-76" rx="10" ry="8" fill="{d}"/><ellipse cx="14" cy="-88" rx="11" ry="8" fill="{d}"/><ellipse cx="28" cy="-62" rx="8" ry="6" fill="{d}"/></g>'
def tent(x,y,s,a,b,o): return f'<g transform="translate({x} {y}) scale({s})">'+raw('M-150 0L-70-210H60L150 0Z',a)+raw('M60-210L-20 0H150Z',b)+raw('M60-190L34 0H92Z',o)+'</g>'
def neon(f,**o): return cat(f,**o)
def seated(x,y,sc,f,shirt,pant,sh1,sh2,headkw,arms_back='',arms_front='',fl=0):
    """Kucing duduk menghadap depan. Titik 0,0 di pinggul."""
    s=flimb('M30-6Q110 4 104-62Q100-96 124-104',30,f)
    s+=arms_back
    s+=limb('M0-26V-104',104,shirt)
    s+=limb('M20-14Q92-26 86 34V96',50,pant)+g(84,106,shoe(sh2),0,1.05)
    s+=limb('M-20-14Q-86-22-78 40V100',50,pant)+g(-78,110,shoe(sh1),0,1.05,1)
    s+=g(0,-212,neon(f,**headkw),0,.82)+arms_front
    return f'<g transform="translate({x} {y}) scale({-sc if fl else sc} {sc})">{s}</g>'
def camp_left():
    s=bush(80,470,1.25,G,'#3a9fb0',P)+tree(210,360,1.02,G,'#12c47e')+tree(400,380,.72,DG,'#0a5f3d')
    s+=tent(400,488,1.25,V,P,Y)
    s+=f'<rect x="60" y="446" width="400" height="64" rx="26" fill="{V}"/>'+p('M96 470h70M190 488h90M330 468h60M400 490h36')
    lap=g(0,0,f'<rect x="-62" y="-52" width="124" height="82" rx="9" fill="{V}" stroke="{K}" stroke-width="4"/>'+pf('M-74 30H74L64 44H-64Z',P)+raw('M0-28l6 11 12 2-9 9 2 12-11-6-11 6 2-12-9-9 12-2Z',G))
    s+=seated(330,440,.96,V,Y,C,Y,Y,dict(lid=.2,mouth='grin',tx=-8,mz=CM),
        arms_back=f'<g class="hai" style="transform-origin:44px -110px">'+flimb('M40-104Q110-120 112-190',36,V)+g(112,-186,paw('open',V),10,.85)+'</g>',arms_front=flimb('M-44-104Q-96-60-60-30',36,V)+g(-62,-34,paw('grip',V),140,.7))
    s+=seated(152,444,1.02,Y,C,G,P,P,dict(lid=.36,mouth='smug',tx=10,mz=CM,specs='',hat=beanie_(P,V)),arms_front=g(8,-30,lap,-3,.92)+flimb('M-46-104Q-104-70-70-22',36,C)+g(-66,-20,paw('grip',Y),60,.7)+flimb('M46-104Q104-70 78-22',36,C)+g(74,-18,paw('grip',Y),-60,.7))
    s+=grass(40,566)+grass(470,556,G,1.1)+mush(28,566,.8,P,V,Y)
    return svg('-60 -4 660 580',s,'camp left','Dua kucing berwarna neon duduk di depan tenda, satu memegang laptop dan satu melambai')
def beanie_(f,b): return p('M-84-62C-84-150 84-150 84-62Z',f)+limb('M-84-62Q0-88 84-62',30,b)+c(0,-134,16,b)
def fire():
    s=f'<g class="api">'+pf('M60 300C10 250 40 200 70 190C40 130 90 100 110 120C110 60 150 50 150 10C150-30 214-20 206 40C200 80 250 90 244 150C290 140 310 190 284 220C330 260 310 300 270 320H90Z',P)+'</g>'
    s+=f'<g class="api b">'+pf('M110 316C70 280 110 236 150 240C170 200 150 160 176 132C206 160 196 210 214 236C260 226 276 280 240 316Z',Y)+'</g>'
    s+=c(104,214,17,Y)+c(262,196,10,Y)+f'<circle class="api" cx="252" cy="26" r="19" fill="{P}"/>'
    s+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="25" fill="{V}" stroke="{K}" stroke-width="4"/>' for x,y in((36,322),(92,336),(154,342),(218,340),(278,334),(328,320)))+p('M20 314q8-8 20-7M76 328q8-8 20-7M264 326q8-8 20-7')
    return svg('-10 -30 380 402',s,'fire')
def camp_right():
    s=mush(70,430,1.5,TL,V,Y)+tree(490,390,1.1,'#17c983','#2a8f9c')+bush(210,470,.95,DG,'#0a5f3d',G)+tent(300,488,1.15,TL,'#0f4753',Y)
    s+=f'<rect x="6" y="452" width="220" height="50" rx="20" fill="{V}"/>'
    gt=g(6,-46,pf('M-50 20C-84 6-78-40-42-36C-26-34-22-28-10-32C10-36 22-10 6 8C-6 22-24 32-50 20Z',P)+limb('M0-16L92-52',14,Y)+c(-32,-8,10,K))
    s+=seated(116,452,.68,CM,V,Y,C,C,dict(lid=.45,mouth='tongue',mz=W,hat=curl()),arms_front=gt+flimb('M46-104Q110-90 84-76',34,V)+g(80,-74,paw('grip',CM),-70,.7)+flimb('M-46-104Q-100-60-44-48',34,V)+g(-48,-48,paw('grip',CM),80,.7))
    # kucing besar berjaket
    s+=f'<rect x="318" y="470" width="150" height="86" rx="10" fill="{V}"/>'
    s+=f'<rect x="412" y="262" width="92" height="150" rx="34" fill="{V}" stroke="{K}" stroke-width="4"/><rect x="418" y="268" width="80" height="52" rx="26" fill="{P}"/><circle cx="470" cy="330" r="12" fill="{C}"/>'
    s+=f'<g class="hai" style="transform-origin:330px 300px">'+limb('M340 300Q250 280 214 170',50,Y)+g(212,168,paw('open',P),-16,1.05)+'</g>'
    s+=f'<g fill="none" stroke="{CM}" stroke-width="5" stroke-linecap="round"><path d="M150 96q-14 22-6 48M130 84q-22 34-8 74"/></g>'
    s+=limb('M388 300V430',134,Y)
    hood=''
    s+=limb('M380 450Q290 440 288 500V530',62,G)+g(284,542,shoe(C),0,1.25,1)+limb('M410 456Q340 452 346 512V536',62,G)+g(342,548,shoe(P),0,1.25,1)
    s+=f'<ellipse cx="384" cy="196" rx="122" ry="118" fill="{Y}" stroke="{K}" stroke-width="4"/>'+raw('M296 122L300 62Q302 52 312 60L352 92ZM472 122L468 62Q466 52 456 60L416 92Z',Y,f'stroke="{K}" stroke-width="4" stroke-linejoin="round"')
    s+=g(378,206,neon(P,lid=.22,mouth='grin',tx=-12,mz=CM,tabby=0).replace(ears(P),''),0,.86)
    s+=limb('M432 330Q470 400 400 420',50,Y)+g(404,420,paw('grip',P),-100,.8)
    s+=mush(250,572,.7,G,V,Y)+mush(490,572,1,P,V,Y)+grass(540,566)+grass(20,560,G,.9)
    return svg('-30 -4 660 580',s,'camp right','Kucing berjaket kuning dengan ransel melambaikan tangan, ditemani kucing kecil bermain gitar')
def curl(): return ''.join(c(x,y,r,I) for x,y,r in((-30,-90,22),(0,-98,24),(30,-90,22)))
def fly_left():
    s=raw('M60 130C40 40 150 10 170 90C250 90 250 190 190 220C300 250 290 400 200 390C120 400 130 300 120 280C10 300-20 170 60 130Z',G)
    s+=flimb('M150 420Q60 440 40 370Q34 340 10 340',32,Y)
    s+=limb('M190 430Q130 470 90 440',62,C)+g(84,436,shoe(G),70,1.3)
    s+=limb('M216 440Q330 470 270 540Q240 580 200 590',66,C)+g(196,588,shoe(G),42,1.5)
    s+=limb('M206 300L204 410',122,V)
    s+=flimb('M160 290Q90 320 50 300',38,Y)+limb('M164 288Q130 306 108 306',50,V)+g(52,300,paw('open',Y),-78,.9)
    s+=g(212,186,neon(Y,lid=.24,mouth='grin',tx=14,mz=CM,hat=cap_()),6,.92)
    s+=pf('M384 262L510 214L540 300L420 356Z',V)+pf('M356 120L492 82L516 212L384 260Z',C)+pf('M372 134L480 104L498 202L394 240Z',G)
    s+=flimb('M250 296Q350 300 424 200',40,Y)+limb('M250 296Q284 300 306 290',52,V)+g(426,198,paw('open',Y),40,1)
    s+=sp(546,70,16)+raw('M500 330l18 6-6 16-18-6Z',Y)
    return svg('-20 0 590 660',s,'fly','Kucing kuning melompat dan mengulurkan tangan dari laptop')
def cap_(): return p('M-84-60C-84-142 84-142 84-60Z',V)+p('M-20-62Q-120-84-142-50Q-90-42-20-48Z',P)
def fly_right():
    s=raw('M300 200C420 100 520 150 560 90C560 160 540 190 500 200C540 200 550 210 560 216C530 260 480 250 450 260C480 270 490 280 500 296C420 330 330 330 290 290Z',P)
    s+=raw('M540 420C580 400 590 360 580 330C610 370 590 440 530 446Z',P)
    s+=raw('M150 610C190 570 300 600 340 560C360 580 340 610 310 626C260 650 180 640 150 610Z',G)+c(200,650,13,CM)+c(300,634,13,CM)+raw('M210 680C250 660 320 690 350 670C340 700 240 710 210 680Z',V)
    s+=flimb('M330 400Q420 440 440 370Q444 340 470 336',32,CM)
    s+=limb('M290 420Q400 420 440 480',62,Y)+flimb('M430 464L452 498',50,C)+g(462,508,shoe(P),-42,1.45)
    s+=limb('M270 430Q220 480 246 560',62,Y)+flimb('M238 520L246 566',50,C)+g(246,584,shoe(P),-8,1.35,1)
    s+=limb('M292 300L280 410',120,G)
    s+=limb('M340 290Q400 330 440 300',50,G)+flimb('M430 306Q450 296 462 280',38,CM)+g(462,284,paw('open',CM),42,.95)
    s+=g(286,186,neon(CM,lid=.3,mouth='grin',tx=-14,mz=W,hat=curl()+limb('M-86-62Q0-92 86-62',22,P)),-6,.92)
    s+=pf('M40 210L150 190L160 280L56 300Z',P)+pf('M56 300L160 280L176 312L70 334Z',V)
    s+=limb('M240 296Q190 306 150 262',50,G)+flimb('M160 272Q120 240 78 236',38,CM)+g(82,236,paw('open',CM),-84,1)
    s+=sp(20,150,14,C)+raw('M10 330l18-6 6 16-18 6Z',G)
    return svg('-10 40 620 660',s,'fly','Kucing krem di atas skateboard mengulurkan tangan dari kotak')
def corner_l():
    s=raw('M-20 330C0 150 60 60 130 20C160 60 160 160 150 330Z',G)+c(96,130,15,P)+g(130,250,neon(P,lid=.36,mouth='smug',tx=18,mz=CM,tabby=1),10,.9)+flimb('M210 400Q300 380 300 300',38,P)+g(300,304,paw('open',P),14,.95)+sp(40,60,22)
    return svg('0 0 360 330',s,'cl')
def corner_r():
    s=raw('M20 340C-20 260 60 230 90 240C70 160 130 150 150 170C150 100 200 100 210 40C260 60 240 130 280 150C340 130 370 180 370 340Z',P)+raw('M130 340C120 280 180 270 210 290C230 240 290 250 370 260V340Z',Y)+c(110,280,16,Y)+c(230,190,18,Y)+raw('M280 20l40-12 10 24-40 14Z',V)+raw('M330 60l22-18 14 26-22 18Z',G)+sp(180,40,24)
    return svg('0 0 370 330',s,'cr')
