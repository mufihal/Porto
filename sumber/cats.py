from art import limb,p,c,g,star,bubble,svg,uid,I,W,OR,LM,GR,TQ,BL,PK,RD
PINK='#f79bb6';CR='#fff3df'
FUR=dict(taro='#f49a3a',asep='#b7b4c6',kael='#b9764f',putih='#fff',hitam='#5b5470',krem='#f6cf9a')
VF='var(--fur)'
def flimb(d,w,f):
    return f'<path d="{d}" class="l" stroke="{I}" stroke-width="{w}"/><path d="{d}" class="l" style="stroke:{f}" stroke-width="{w-8}"/>'
def fp(d,f,x=''): return f'<path d="{d}" style="fill:{f}" class="o" {x}/>'
def fc(x,y,r,f): return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{f}" class="o"/>'
def paw(pose,f,held='',w=42):
    """Kaki depan kucing. Pergelangan di 0,0 dan mengarah ke atas."""
    core=f'<path d="M0 0V-20" class="l" style="stroke:{f}" stroke-width="{w-8}"/>'
    if pose=='open':
        toes=''.join(fc(x,y,13,f) for x,y in((-25,-44),(-9,-57),(9,-57),(25,-44)))
        return toes+f'<ellipse cx="0" cy="-26" rx="31" ry="29" style="fill:{f}" class="o"/>'+core+''.join(f'<ellipse cx="{x}" cy="{y}" rx="5.5" ry="7" fill="{PK}"/>' for x,y in((-24,-46),(-9,-59),(9,-59),(24,-46)))+f'<path d="M0-40C14-40 20-24 14-16Q0-10-14-16C-20-24-14-40 0-40Z" fill="{PK}"/>'
    if pose=='grip':
        return held+f'<ellipse cx="0" cy="-22" rx="31" ry="27" style="fill:{f}" class="o"/>'+core+p('M-10-47V-32M10-47V-32')
    if pose=='point':
        return f'<ellipse cx="0" cy="-22" rx="30" ry="27" style="fill:{f}" class="o"/>'+p('M-10-84L-8-100L2-86Z',W)+flimb('M-7-40V-76',28,f)+core+f'<circle cx="-7" cy="-38" r="9" style="fill:{f}"/>'+p('M12-46Q18-38 14-30M24-38Q28-30 23-24')
def foot(f):return f'<ellipse cx="14" cy="0" rx="38" ry="24" style="fill:{f}" class="o"/>'+p('M34-12V2M20-15V-1')
def ears(f):
    e=fp('M-100-20L-104-122Q-102-138-88-130L-18-84Z',f)+p('M-88-58L-90-108L-48-82Z',PINK)
    return e+f'<g transform="scale(-1 1)">{e}</g>'
def eye(x,y,r,lid,f,cl=''):
    u=uid()
    return ('<g class="eye">'+f'<clipPath id="{u}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><g clip-path="url(#{u})">'
     f'<ellipse class="pupil" cx="{x}" cy="{y+4}" rx="{r*.36}" ry="{r*.52}" fill="{I}"/>'+fp(f'M{x-r-9} {y-3*r}H{x+r+9}V{y-r+2*r*lid}H{x-r-9}Z',f,f'data-c="{cl}"').replace('class="o" data-c=""','class="o"').replace(f'class="o" data-c="{cl}"',f'class="o {cl}"')+'</g>'+c(x,y,r,'none')+'</g>')
MOUTH={'smug':'',
 'grin':p('M-34 62Q0 74 34 62Q32 104 0 104Q-32 104-34 62Z','#7c1a1a')+p('M-18 92Q0 78 18 92Q10 103 0 103Q-10 103-18 92Z',PK),
 'tongue':p('M-11 66V88a11 11 0 0 0 22 0V66Z',PK),
 'o':f'<ellipse cx="0" cy="82" rx="15" ry="17" fill="#7c1a1a" class="o"/>'}
def cat(f,lid=.42,mouth='smug',tx=0,ty=0,hat='',under='',specs='',tabby=1,lidc='',mz=W,brow=0):
    s=ears(f)+fp('M-66-80Q0-100 66-80C112-56 126 18 106 58C86 102 42 114 0 114C-42 114-86 102-106 58C-126 18-112-56-66-80Z',f)
    if tabby:s+=p('M0-90V-62M-24-87L-20-64M24-87L20-64M-112 14L-92 18M-110 36L-92 36M112 14L92 18M110 36L92 36')
    s+=under
    q=eye(-38,-16,31,lid,f,lidc)+eye(38,-16,31,lid,f,lidc)+specs
    if brow:q+=p(f'M-66 {-58-brow}Q-40 {-66}-16 {-56+brow}M66 {-58-brow}Q40 {-66} 16 {-56+brow}','none','style="stroke-width:9"')
    q+=(mouth if mouth.startswith('<') else MOUTH[mouth])
    q+=p('M0 38C-10 22-46 24-46 50C-46 74-14 80 0 62C14 80 46 74 46 50C46 24 10 22 0 38Z',mz)
    q+=p('M-13 26Q0 20 13 26Q12 38 0 43Q-12 38-13 26Z',PK)+p('M0 43V60')
    q+=f'<path d="M-28 48h.1M-34 58h.1M28 48h.1M34 58h.1" class="o"/>'+p('M-62 44L-128 32M-62 56L-128 60M62 44L128 32M62 56L128 60')
    return s+f'<g transform="translate({tx} {ty})">{q}</g>'+hat
def stripes(ds,f='none'): return p(ds,f)
# Kostum
band=limb('M-106-52Q0-86 106-52',34,W)+f'<path id="B" d="M-60-56Q0-70 60-56" fill="none"/>'
def headband():
    u=uid();return p('M96-60L142-86L136-58L150-40L98-46Z',W)+limb('M-104-54Q0-90 104-54',36,W)+f'<path id="{u}" d="M-72-57Q0-79 72-57" fill="none"/><text font-family="Gabarito,sans-serif" font-weight="700" font-size="23" fill="{RD}" text-anchor="middle" letter-spacing="2"><textPath href="#{u}" startOffset="50%">SKRIPSI</textPath></text>'
PU='#7a4fd0'
witch=p('M-62-84C-40-130-36-176 14-206Q44-214 58-186Q30-184 34-160Q44-120 62-84Z',PU)+p('M-59-94Q0-114 60-94L64-76Q0-92-66-76Z',LM)+f'<ellipse cx="0" cy="-76" rx="124" ry="19" fill="{PU}" class="o"/>'+p('M-46-98Q0-112 46-98L52-80Q0-90-52-80Z',LM)+star(6,-140,14,'#ffd84d')
GO='#ffc93c'
helm=p('M-30-112C-70-190 60-226 128-120C96-140 70-132 40-108Z',RD)+p('M10-122L4-172M34-120L46-172M56-118L84-158')+p('M-88-58C-92-138 92-138 88-58Q0-90-88-58Z',GO)+limb('M-92-56Q0-90 92-56',24,GO)+p('M-9-72L0-34L9-72Z',GO)+c(0,-104,9,RD)
glasses=f'<g fill="none">'+''.join(f'<circle cx="{x}" cy="-16" r="36" stroke="{I}" stroke-width="17"/>' for x in(-38,38))+''.join(f'<circle cx="{x}" cy="-16" r="36" stroke="{RD}" stroke-width="9"/>' for x in(-38,38))+'</g>'
# Benda
mug=lambda f:p('M26-66Q56-66 50-42Q44-28 24-34')+p('M-30-78H30L24-14H-24Z',f)+p('M-10-90q-9-10 0-20t0-20M12-90q-9-10 0-20t0-20')
papers=''.join(f'<g transform="translate(0 -70) rotate({r})"><rect x="-36" y="-46" width="72" height="92" rx="6" fill="{f}" class="o"/></g>' for r,f in((16,TQ),(4,W)))+g(0,-70,p('M-22-26H22M-22-10H22M-22 6H8'),4)
def card(f='#7a4fd0',sym='star'):
    return f'<rect x="-34" y="-48" width="68" height="98" rx="10" fill="{f}" class="o"/><rect x="-24" y="-38" width="48" height="78" rx="5" fill="none" stroke="#fff" stroke-width="3"/>'+(star(0,2,19,'#ffd84d') if sym=='star' else p('M8-18a20 20 0 1 0 8 34a18 18 0 1 1-8-34Z','#ffd84d') if sym=='moon' else c(0,1,14,'#ffd84d')+p('M0-24V-20M0 22V26M-24 1H-20M20 1H24'))
ball=lambda:c(0,-74,42,'#d9c6ff')+p('M-20-88Q-14-102 0-104')+star(8,-68,13,W)+p('M-32-26H32L38-10H-38Z',GO)
sword=p('M-10-60V-172L0-194L10-172V-60Z',W)+p('M0-70V-165')+limb('M-30-58H30',20,GO)+limb('M0-50V-8',18,RD)
shield=c(0,-30,60,RD)+c(0,-30,44,GO)+c(0,-30,27,RD)+f'<text x="0" y="-18" text-anchor="middle" font-family="Gabarito,sans-serif" font-weight="700" font-size="36" fill="#fff">K</text>'
def m3(a,t,k):return f'<g class="m asep">{a}</g><g class="m taro">{t}</g><g class="m kael">{k}</g>'

def hero():
    u=uid();F=VF;s=''
    # ekor
    s+=flimb('M470 560Q640 610 668 470Q678 410 640 392',44,F)+p('M650 540L626 520M672 492L646 486M676 440L650 446')
    s+=flimb('M300 392Q190 380 172 262',46,F)+g(171,262,paw('grip',F,m3(g(0,-16,mug(RD)),g(0,-80,card(),0,1.15),sword)),-10)
    s+=flimb('M460 392Q570 380 588 262',46,F)+g(589,262,paw('grip',F,m3(papers,g(0,-6,ball()),g(0,-46,shield))),8)
    s+=limb('M308 388Q250 386 222 364',62,LM)+limb('M452 388Q510 386 538 364',62,LM)
    body='M288 372Q380 318 472 372L494 566H266Z'
    s+=f'<clipPath id="{u}"><path d="{body}"/></clipPath><path d="{body}" fill="{LM}"/><g clip-path="url(#{u})" stroke="{BL}" stroke-width="17">'+''.join(f'<path d="M250 {y}Q380 {y+18} 510 {y}" fill="none"/>' for y in range(392,570,38))+'</g>'+p(body)
    s+=limb('M452 556Q610 566 548 604Q470 630 330 602',62,BL)+g(300,604,foot(F),0,1,1)
    s+=limb('M308 556Q150 566 212 604Q290 634 440 610',62,BL)+g(462,612,foot(F),-4)
    s+=flimb('M300 440Q190 452 128 540',46,F)+g(128,540,paw('open',F),-32)
    s+=flimb('M460 440Q570 452 632 540',46,F)+g(632,540,paw('open',F),32)
    s+=limb('M304 436Q262 440 236 456',60,LM)+limb('M456 436Q498 440 524 456',60,LM)
    mo=m3(MOUTH['smug'],MOUTH['tongue'],MOUTH['grin'])
    s+=g(380,222,cat(F,mouth='<g>'+mo+'</g>',hat=m3(headband(),witch,helm),lid=.4,lidc='lid'),0,1.12)
    return svg('40 -40 680 720',f'<ellipse class="shade" cx="380" cy="664" rx="200" ry="12" fill="{I}"/><g class="float">{s}</g>','hero-art','Kucing kartun berlengan empat duduk bersila dan memakai kostum dari game yang dipilih')
def poke():
    f=FUR['hitam'];return svg('0 -8 300 158',flimb('M310 20Q190 10 122 66',46,f)+g(126,62,paw('point',f),-128),'poke')
def peek():
    f=FUR['krem'];s=flimb('M-20 170Q60 232 150 206',46,f)+g(146,208,paw('open',f),88)+g(92,84,cat(f,lid=.36,mouth='grin',tx=14,ty=6),24,.86)
    return svg('0 0 300 290',s,'peek')
def scene(bg,s,cl,lab): return svg('0 0 480 340',f'<rect width="480" height="340" fill="{bg}"/>'+s,cl,lab)
def s_asep():
    f=FUR['asep']
    s=f'<rect x="-10" y="-10" width="150" height="120" fill="#23305e" class="o"/>'+p('M66-10V110M-10 50H140')+p('M108 18a16 16 0 1 0 6 24a13 13 0 1 1-6-24Z','#ffd84d')
    s+=flimb('M330 250Q440 250 424 170Q418 140 440 128',34,f)
    s+=limb('M240 214V330',170,LM)+g(240,140,cat(f,lid=.58,mouth='smug',ty=4,hat=headband()),-3,.86)
    s+=f'<rect x="-10" y="272" width="500" height="80" fill="{OR}" class="o"/>'
    s+=p('M168 276L156 206Q156 196 166 196H314Q324 196 324 206L312 276Z',W)+c(240,238,11,RD)+f'<rect x="146" y="272" width="188" height="13" rx="6" fill="{W}" class="o"/>'
    s+=g(92,284,mug(RD),0,.95)
    s+=''.join(f'<rect x="{x}" y="{y}" width="106" height="15" rx="3" fill="{c_}" class="o"/>' for x,y,c_ in((352,268,W),(358,253,TQ),(350,238,W),(356,223,PINK),(352,208,W)))
    return scene(GR,s,'art','Kucing Asep mengantuk di depan laptop dengan ikat kepala bertuliskan skripsi')
def s_taro():
    f=FUR['taro'];s=''.join(star(x,y,r,'#ffd84d') for x,y,r in((52,60,17),(420,50,20),(88,150,10),(400,150,11)))
    s+=p('M118 340Q110 210 240 210Q370 210 362 340Z',PU)
    s+=flimb('M150 260Q90 260 84 216',36,f)+g(84,220,paw('open',f),-14,.8)+flimb('M330 260Q390 260 396 216',36,f)+g(396,220,paw('open',f),14,.8)
    s+=g(240,158,cat(f,lid=.36,mouth='tongue',hat=witch),4,.74)
    s+=f'<ellipse cx="240" cy="356" rx="290" ry="84" fill="{RD}" class="o"/>'
    s+=g(150,298,card(PU,'moon'),-12,.92)+g(240,288,card(PU,'star'),0,.92)+g(330,298,card(PU,'sun'),12,.92)
    return scene('#c9b3fb',s,'art','Kucing Taro bertopi penyihir membentangkan tiga kartu tarot')
def s_kael():
    f=FUR['kael'];s=p('M-10 250V60Q240-20 490 60V250Z','#ffe9a8')
    for x in(30,130,230,330,430): s+=p(f'M{x-32} 250V150a32 32 0 0 1 64 0V250Z',OR)
    s+=f'<rect x="-10" y="238" width="500" height="120" fill="#f6cf6a" class="o"/>'
    s+=flimb('M170 246Q90 250 92 180Q92 150 70 146',30,f)
    s+=limb('M202 246Q170 286 130 300',40,I)+g(122,304,foot(f),10,.72)+limb('M262 246Q316 262 312 302',40,I)+g(312,308,foot(f),0,.72)
    s+=flimb('M280 204Q340 214 366 178',36,f)+g(366,182,paw('grip',f,sword),24,.86)
    s+=limb('M232 196V240',112,CR)+f'<text x="236" y="250" text-anchor="middle" font-family="Gabarito,sans-serif" font-weight="700" font-size="44" fill="{RD}">K</text>'
    s+=g(154,232,shield,-8,.86)
    s+=g(236,130,cat(f,lid=.24,mouth='grin',tx=12,ty=2,hat=helm,brow=6),5,.7)
    return scene('#8fd8ff',s,'art','Kucing Kael berhelm gladiator mengangkat pedang dan perisai di arena')
def s_konsul():
    f=FUR['putih'];s=flimb('M420 380Q540 360 520 250Q514 210 546 200',40,f)
    s+=limb('M300 300V420',220,BL)+p('M262 236L300 300L338 236Z',W)
    s+=g(300,160,cat(f,lid=.3,mouth='smug',specs=glasses,tabby=0,mz='#fff3df'),-3,1.12)
    s+=flimb('M200 340Q120 330 122 270',46,f)+g(122,274,paw('open',f),-8)
    s+=g(404,278,f'<rect x="-46" y="-62" width="92" height="116" rx="10" fill="{OR}" class="o"/>'+p('M-26-34H26M-26-14H26M-26 6H4'),-6)
    s+=flimb('M392 376Q442 366 416 312',46,f)+g(416,314,paw('grip',f),-10)
    s+=g(20,40,p('M18 0H112Q130 0 130 18V62Q130 80 112 80H104L118 106L78 80H18Q0 80 0 62V18Q0 0 18 0Z',W)+''.join(c(x,40,7,I) for x in(38,65,92)),-6)
    return svg('10 -8 560 408',s,'konsul','Kucing putih berkacamata memegang buku catatan dan siap mendengarkan')
def wave():
    f=FUR['taro'];g2=FUR['hitam']
    s=g(120,330,cat(g2,lid=.3,mouth='smug',tx=14,mz=W),-8,.8)+g(530,336,cat(FUR['krem'],lid=.5,mouth='tongue',tx=-14),8,.76)
    s+=flimb('M400 450Q520 400 500 236',50,f)+g(500,240,paw('open',f),8,1.15)+p('M546 160l16-10M556 186l20-2')
    s+=limb('M330 390V470',230,TQ)+g(330,250,cat(f,lid=.24,mouth='grin'),-4,1.14)
    return svg('10 76 640 334',s,'wave','Tiga kucing kartun, yang di tengah melambaikan tangan')

def bust(k,hat,mouth,left,right,shirt,lid,lab,brow=0,letter=''):
    f=FUR[k];s=flimb('M110 300Q50 270 58 190',42,f)+g(58,194,paw('grip',f,left),-8)+flimb('M270 300Q330 270 322 190',42,f)+g(322,194,paw('grip',f,right),8)
    s+=limb('M190 270V400',170,shirt)+letter+g(190,170,cat(f,lid=lid,mouth=mouth,hat=hat,brow=brow),-3,.98)
    return svg('-8 -60 406 370',s,'bust',lab)
def b_taro(): return bust('taro',witch,'tongue',g(0,-80,card(),0,1.1),g(0,-6,ball()),PU,.36,'Kucing Taro memegang kartu dan bola kristal')
def b_kael(): return bust('kael',helm,'grin',sword,g(0,-46,shield),CR,.24,'Kucing Kael memegang pedang dan perisai',6)
def b_asep(): return bust('asep',headband(),'smug',g(0,-16,mug(RD)),papers,LM,.56,'Kucing Asep memegang kopi dan tumpukan skripsi')
def ava(k,bg,**o):
    from astro import kepala,CM
    o.pop('hat','');u=uid();return f'<svg viewBox="-150 -160 300 300" class="ava" aria-hidden="true"><clipPath id="{u}"><circle cx="0" cy="-10" r="138"/></clipPath><g clip-path="url(#{u})"><circle cx="0" cy="-10" r="138" fill="{bg}"/>{g(0,-10,kepala(FUR[k],antena=0,aksen='#ffd512',**o),0,.76)}</g><circle cx="0" cy="-10" r="138" fill="none" class="o" style="stroke-width:7"/></svg>'
def planet():
    f=FUR['putih'];s=p('M-10 420Q60 250 330 236Q600 250 690 420Z','#d9d2ee')+p('M70 330q22-16 44-4M470 300q30-10 52 8M210 380q30-14 60 0M560 372q20-8 36 4')
    s+=flimb('M420 250Q520 262 520 190Q516 160 540 150',34,f)
    s+=limb('M330 200V250',150,BL)+p('M302 142L330 186L358 142Z',W)
    s+=flimb('M262 190Q196 190 196 130',38,f)+g(196,134,paw('open',f),-8,.85)
    s+=g(330,80,cat(f,lid=.3,mouth='smug',specs=glasses,tabby=0,mz='#fff3df'),-3,.92)
    s+=g(404,186,f'<rect x="-40" y="-54" width="80" height="100" rx="9" fill="{OR}" class="o"/>'+p('M-22-30H22M-22-12H22M-22 6H4'),-6)+flimb('M392 250Q430 246 414 206',36,f)+g(414,208,paw('grip',f),-10,.85)
    s+=g(290,258,foot(f),180,.8)+g(372,258,foot(f),0,.8)
    s+=c(70,60,24,'#ffd75e')+star(150,20,13,'#ffd75e')+star(30,150,11,'#ffd75e')+star(590,40,14,'#ffd75e')+c(610,130,11,'#ffd75e')
    for x,y in((112,276),(560,280)): s+=p(f'M{x} {y}V{y-38}')+''.join(c(x+a,y+b,8,PINK) for a,b in((-9,-42),(9,-42),(0,-54)))
    s+=g(60,-20,p('M18 0H100Q118 0 118 18V52Q118 70 100 70H96L110 92L74 70H18Q0 70 0 52V18Q0 0 18 0Z',W)+''.join(c(x,35,5,I) for x in(36,59,82)),-6) if 0 else ''
    return svg('0 -50 660 400',s,'planet','Kucing berkacamata duduk di atas planet sambil memegang buku catatan')
