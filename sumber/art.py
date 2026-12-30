I='#17130f';SK='#f8c6ae';W='#fff';OR='#f2a03d';LM='#e3f24a';GR='#4fd86a';TQ='#62e0da';BL='#2f6fe4';PK='#f0588a';RD='#e5402a'
_n=[0]
def uid():
    _n[0]+=1;return f'k{_n[0]}'
def limb(d,w,f):
    return f'<path d="{d}" class="l" stroke="{I}" stroke-width="{w}"/><path d="{d}" class="l" stroke="{f}" stroke-width="{w-8}"/>'
def p(d,f='none',x=''): return f'<path d="{d}" fill="{f}" class="o" {x}/>'
def c(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" class="o" {e}/>'
def g(x,y,s,r=0,sc=1,fl=0,cl=''):
    a=f' class="{cl}"' if cl else ''
    return f'<g{a}><g transform="translate({x} {y}) rotate({r}) scale({-sc if fl else sc} {sc})">{s}</g></g>'
def hand(pose,held='',f=SK):
    pal=c(0,-22,22,f); core=f'<circle cx="0" cy="-22" r="20" fill="{f}"/><path d="M0 0V-16" class="l" stroke="{f}" stroke-width="32"/>'
    F=lambda d,w=20:limb(d,w,f)
    if pose=='open':
        return pal+F('M16-16Q32-20 42-36')+F('M14-34L27-64')+F('M5-38L10-78')+F('M-5-38L-9-78')+F('M-14-34L-27-68')+core
    if pose=='mudra':
        return pal+F('M18-28L40-58')+F('M12-34L25-76')+F('M2-36L4-84')+F('M-10-34Q-12-64-34-60')+F('M-14-14Q-46-16-38-52')+core
    if pose=='point':
        return pal+F('M18-26V-38')+F('M7-32V-46')+F('M-8-32L-9-92',22)+core+F('M-16-12Q-6-26 10-24')
    if pose=='grip':
        return pal+core+held+''.join(F(f'M-13 {y}H15',19) for y in(-4,-18,-32,-46))+F('M-18-14Q-30-34-14-50')
def shoe(f): return p('M-16-20H16L18-2Q48 0 48 20H-18Z',f)+p('M-18 11H47')
def eye(x,y,r,lid,cl):
    u=uid()
    return (f'<clipPath id="{u}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
      f'<g clip-path="url(#{u})"><circle class="pupil" cx="{x}" cy="{y+5}" r="{r*.4}" fill="{I}"/><path class="o {cl}" fill="{SK}" d="M{x-r-9} {y-3*r}H{x+r+9}V{y-r+2*r*lid}H{x-r-9}Z"/></g>'
      +c(x,y,r,'none')+p(f'M{x-r*.7} {y+r+9}q{r*.7} 9 {r*1.4} 0'))
M={'grin':p('M-50 66Q0 82 50 66Q44 112 0 112Q-44 112-50 66Z','#7c1a1a')+p('M-46 71Q0 86 46 71L42 85Q0 98-42 85Z',W),
 'o':f'<ellipse cx="0" cy="84" rx="27" ry="24" fill="{OR}" class="o"/><ellipse cx="0" cy="84" rx="11" ry="10" fill="{I}"/>',
 'lips':p('M-46 82Q-26 60 0 70Q26 60 46 82Q26 108 0 106Q-26 108-46 82Z',OR)+p('M-34 84Q0 92 34 84'),
 'tongue':p('M-44 72Q0 84 44 72')+p('M4 78V96a15 15 0 0 0 30 0V75Z',PK)}
def head(hair='#17130f',lid=.45,mouth='grin',tx=0,ty=0,hat='',ears=(1,1),lidc='',specs='',stub=1,brow=0):
    s=''
    for sx,on in((-1,ears[0]),(1,ears[1])):
        if on:s+=c(sx*102,4,27,SK)+p(f'M{sx*112}-8Q{sx*92} 0 {sx*106} 14')
    s+=p('M-88-40C-88-134 88-134 88-40C88-10 102 10 102 45C102 108 52 125 0 125C-52 125-102 108-102 45C-102 10-88-10-88-40Z',SK)
    f=eye(-34,-24,30,lid,lidc)+eye(34,-24,30,lid,lidc)+specs
    f+=limb(f'M-62 {-66-brow}Q-38 {-84}-14 {-66+brow}',21,hair)+limb(f'M14 {-66+brow}Q38 {-84} 62 {-66-brow}',21,hair)
    f+=p('M-13-4C-34 26-32 50 0 50C32 50 34 26 13-4',SK)
    f+=mouth if mouth.startswith('<') else M[mouth]
    if stub:f+=p('M-62 96l-3 8M-46 106l-2 8M62 96l3 8M46 106l2 8M-70 80l-4 7M70 80l4 7')
    return s+f'<g transform="translate({tx} {ty})">{f}</g>'+hat
curls=lambda h:''.join(c(x,y,r,h) for x,y,r in((-66,-84,25),(66,-84,25),(-36,-106,28),(36,-106,28),(0,-116,30)))+f'<path d="M-64-84L-36-104L0-114L36-104L64-84L30-86L-30-86Z" fill="{h}"/>'
beanie=lambda f,b:p('M-84-66C-84-160 84-160 84-66Z',f)+limb('M-82-66Q0-88 82-66',32,b)+p('M60-122Q100-150 112-118')+c(114,-108,13,b)
chef=p('M-62-70V-112C-112-118-100-176-56-164C-44-198 44-198 56-164C100-176 112-118 62-112V-70Q0-90-62-70Z',W)+p('M-24-108V-90M0-112V-94M24-108V-90')
cap=lambda f:p('M-84-62C-84-140 84-140 84-62Z',f)+p('M20-62Q120-84 142-52Q90-44 20-50Z',f)
phones=p('M-108-4C-120-170 120-170 108-4','none','style="stroke-width:20"')+f'<path d="M-108-4C-120-170 120-170 108-4" fill="none" stroke="{TQ}" stroke-width="12"/>'+f'<rect x="-128" y="-34" width="38" height="74" rx="18" fill="{TQ}" class="o"/><rect x="90" y="-34" width="38" height="74" rx="18" fill="{TQ}" class="o"/>'
glasses=f'<g fill="none"><circle cx="-34" cy="-24" r="35" stroke="{I}" stroke-width="17"/><circle cx="34" cy="-24" r="35" stroke="{I}" stroke-width="17"/><circle cx="-34" cy="-24" r="35" stroke="{BL}" stroke-width="9"/><circle cx="34" cy="-24" r="35" stroke="{BL}" stroke-width="9"/></g>'
def star(x,y,r,f=LM):
    import math
    q=[(x+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5)) for i in range(10)]
    return p('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in q)+'Z',f)
def bubble(x,y,w,f,r=0,n=3):
    s=p(f'M{16} 0H{w-16}Q{w} 0 {w} 16V44Q{w} 60 {w-16} 60H42L22 80L24 60H16Q0 60 0 44V16Q0 0 16 0Z',f)
    s+=p(f'M18 22H{w-18}M18 39H{w-40}') if n==0 else ''.join(star(24+i*25,31,11,OR) for i in range(n))
    return g(x,y,s,r)
pin=lambda f:p('M0 0C-34-40-38-54-38-70a38 38 0 0 1 76 0C38-54 34-40 0 0Z',f)+c(0,-70,14,W)
def svg(vb,s,cls='',lab=''):
    a=f'role="img" aria-label="{lab}"' if lab else 'aria-hidden="true"'
    return f'<svg viewBox="{vb}" class="{cls}" {a}>{s}</svg>'

def hero():
    u=uid();s=''
    phone=f'<rect x="-36" y="-128" width="72" height="118" rx="13" fill="{W}" class="o"/><rect x="-26" y="-116" width="52" height="82" rx="5" fill="{GR}" class="o"/>'+p('M-26-66L26-92M-4-116V-34')+g(2,-58,pin(RD),0,.42)
    fork=limb('M0 26V-92',14,TQ)+p('M-20-134V-108Q-20-90 0-90Q20-90 20-108V-134','none')+p('M-7-134V-104M7-134V-104')+f'<ellipse cx="0" cy="-104" rx="32" ry="24" fill="#ffd84d" class="o"/>'+p('M-26-112Q0-94 28-112M-30-98Q0-78 30-98M-12-126Q4-112 18-124')+p('M20-86Q36-66 24-44M8-80Q20-58 8-38','none')
    s+=limb('M300 392Q190 380 172 262',44,SK)+g(171,262,hand('grip',phone),-8)
    s+=limb('M460 392Q570 380 588 262',44,SK)+g(589,262,hand('grip',fork),8,1,1)
    s+=limb('M308 388Q250 386 222 364',62,LM)+limb('M452 388Q510 386 538 364',62,LM)
    body='M288 372Q380 318 472 372L494 566H266Z'
    s+=f'<clipPath id="{u}"><path d="{body}"/></clipPath><path d="{body}" fill="{LM}"/><g clip-path="url(#{u})" stroke="{BL}" stroke-width="17">'+''.join(f'<path d="M250 {y}Q380 {y+18} 510 {y}" fill="none"/>' for y in range(392,570,38))+'</g>'+p(body)
    s+=limb('M452 556Q610 566 548 604Q470 630 330 602',62,BL)+g(300,598,shoe(PK),178,1.05)
    s+=limb('M308 556Q150 566 212 604Q290 634 440 610',62,BL)+g(470,606,shoe(PK),-2,1.05,)
    s+=limb('M300 440Q190 452 128 540',44,SK)+g(128,536,hand('mudra'),-32)
    s+=limb('M460 440Q570 452 632 540',44,SK)+g(632,536,hand('mudra'),32,1,1)
    s+=limb('M304 436Q262 440 236 456',60,LM)+limb('M456 436Q498 440 524 456',60,LM)
    mo=''.join(f'<g class="m {k}">{M[v]}</g>' for k,v in(('fokus','lips'),('lapar','tongue'),('santai','grin')))
    ha=curls('#17130f')+f'<g class="m fokus">{phones}</g><g class="m lapar">{chef}</g><g class="m santai">{beanie(OR,GR)}</g>'
    s+=g(380,212,head(mouth=mo,hat=ha,lid=.42,lidc='lid'),0,1.12)
    return svg('40 -20 680 700',f'<ellipse class="shade" cx="380" cy="662" rx="190" ry="13" fill="{I}"/><g class="float">{s}</g>','hero-art','Tokoh kartun berlengan empat duduk bersila, memegang ponsel berisi peta dan garpu berisi mi')

def arm(): # menunjuk dari kanan
    return svg('0 -8 300 158',limb('M310 20Q190 10 122 66',42,SK)+g(126,62,hand('point'),-128),'poke')
def peek(): # mengintip dari kiri atas
    s=limb('M-20 150Q60 210 150 196',42,SK)+g(148,196,hand('open'),92)+g(96,70,head(hair=GR,lid=.4,mouth='grin',tx=18,ty=8,ears=(0,1)),22,.9)
    return svg('0 0 300 270',s,'peek')
def cup():
    m=p('M-34-74H34L26-14Q0-2-26-14Z',BL)+p('M-36-64Q-66-62-54-36Q-46-24-30-30')+p('M-14-88q-10-12 0-24t0-24M10-88q-10-12 0-24t0-24')
    s=limb('M330 240Q250 270 196 214',42,SK)+g(196,216,hand('grip'),-20)+g(180,176,m,0,1.05)+g(300,150,head(hair=OR,lid=.5,mouth='lips',tx=-20,ty=6,ears=(1,0),hat=curls(OR)),-14,.86)
    return svg('110 20 230 240',s,'cup')
def nerd():
    s=limb('M330 300Q200 262 130 214',42,SK)+g(132,216,hand('point'),-66)+g(238,130,head(hair='#17130f',lid=.3,mouth='grin',tx=-20,ty=6,ears=(1,0),specs=glasses),-12,.92)
    return svg('30 10 260 260',s,'nerd')
def contact():
    s=limb('M210 450Q80 410 92 236',46,SK)+g(92,240,hand('point'),4,1.1)+limb('M196 440Q120 416 101 366',64,TQ)
    s+=p('M150 420Q160 330 320 330Q480 330 490 420Z',TQ)+limb('M430 450Q560 420 560 280',46,SK)+g(560,284,hand('open'),10,1.1)+limb('M450 440Q530 416 552 366',64,TQ)
    s+=g(320,218,head(hair='#17130f',lid=.25,mouth='grin',hat=cap(GR),brow=4),-4,1.1)
    return svg('40 50 580 350',s,'wave','Tokoh kartun bertopi melambai dan menunjuk ke atas')

def scene(bg,s): return f'<rect width="480" height="340" fill="{bg}"/>'+s
def s1():# berlari menangkap ulasan dengan jaring
    net=limb('M0 40V-150',14,OR)+f'<ellipse cx="0" cy="-190" rx="52" ry="42" fill="#ffffff99" class="o"/>'+p('M-48-204Q0-184 48-204M-51-186Q0-166 51-186M-24-226Q-34-190-22-154M24-226Q34-190 22-154M0-232V-148')
    s=limb('M150 236Q120 290 58 268',34,BL)+g(58,268,shoe(PK),76,.85)+limb('M176 238Q236 262 226 304',34,BL)+g(226,302,shoe(PK),0,.85)
    s+=limb('M200 150Q130 170 96 126',34,SK)+g(98,128,hand('open'),-40,.8)
    s+=limb('M166 226Q176 180 204 160',92,TQ)
    s+=limb('M214 176Q270 210 306 178',34,SK)+g(302,182,hand('grip',net),38,.8)
    s+=g(214,94,head(hair=GR,lid=.2,mouth='grin',tx=20,ty=4,ears=(1,0),hat=beanie(GR,LM)),8,.6)
    s+=bubble(346,196,92,W,-8)+bubble(292,22,92,LM,7)+bubble(20,24,92,W,-6,0)
    return scene(OR,s+p('M20 322H460M30 210H64M20 230H50'))
def s2():# koki memotong ulasan
    knife=p('M-9-50H11V-150Q-34-136-9-50Z',W)
    s=p('M130 340V214Q240 150 350 214V340Z',W)+p('M240 200V250')+c(222,216,5,I)+c(222,238,5,I)
    s+=g(240,122,head(hair='#17130f',lid=.52,mouth='lips',hat=chef,ty=4),-3,.68)
    s+=limb('M148 232Q70 222 84 156',36,SK)+g(84,160,hand('grip',knife),16,.85)+limb('M336 236Q400 240 372 270',36,SK)
    s+=f'<rect x="-10" y="288" width="500" height="70" fill="{OR}" class="o"/>'
    s+=g(96,226,p('M14 0H70L58 30L70 60H34L18 78L20 60H14Q0 60 0 46V14Q0 0 14 0Z',LM)+star(34,30,13,OR))
    s+=g(186,226,p('M0 0H70L58 30L70 60H0L-12 30Z',PK)+p('M14 22H46M14 38H40'))+g(276,226,p('M0 0H56Q70 0 70 14V46Q70 60 56 60H0L-12 30Z',TQ)+p('M14 22H50M14 38H40'))
    s+=g(384,276,hand('open'),-64,.8)
    return scene(GR,s)
def s3():# menimbang
    s=limb('M212 250V312',34,SK)+limb('M268 250V312',34,SK)+g(212,308,shoe(BL),0,.8,1)+g(268,308,shoe(BL),0,.8)
    s+=limb('M240 190V236',104,PK)
    s+=limb('M204 178Q130 210 104 150',34,SK)+limb('M276 178Q350 214 384 182',34,SK)
    s+=g(104,154,hand('open'),-14,.8,1)+g(384,186,hand('open'),16,.8)
    s+=g(240,98,head(hair=OR,lid=.3,mouth='o',hat=curls(OR),brow=-6),4,.62)
    s+=star(100,48,34,LM)+''.join(c(x,y,15,W) for x,y in((366,106),(396,106),(426,106),(381,82),(411,82),(396,58)))
    return scene(TQ,s+p('M30 332H450M58 100l-12-8M144 100l12-8'))
def s4():# pelayan
    s=limb('M150 236Q176 270 158 312',34,I)+g(158,308,shoe(OR),0,.8)+limb('M126 232Q92 270 60 282',34,I)+g(56,284,shoe(OR),50,.8)
    s+=limb('M140 218Q144 180 168 160',92,W)+g(196,160,p('M0 0L-22-13V13ZM0 0L22-13V13Z',RD),14)
    s+=limb('M178 180Q250 220 296 184',34,SK)+limb('M118 176Q60 200 88 236',34,SK)
    s+=g(176,96,head(hair='#17130f',lid=.55,mouth='grin',tx=18,ty=2,ears=(1,0),stub=0),4,.6)
    s+=g(292,190,hand('open'),20,.8)+f'<rect x="232" y="118" width="226" height="16" rx="8" fill="{W}" class="o"/>'
    s+=f'<rect x="312" y="56" width="58" height="62" fill="{LM}" class="o"/><rect x="254" y="82" width="58" height="36" fill="{TQ}" class="o"/><rect x="370" y="92" width="58" height="26" fill="{OR}" class="o"/>'
    s+=g(341,56,pin(RD),0,.42)+g(283,82,pin(BL),0,.34)+g(399,92,pin(GR),0,.34)
    return scene('#f79bb6',s+p('M20 328H460M22 170H56M14 192H44'))
def symbols():
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(f'<symbol id="s{i}" viewBox="0 0 480 340">{f()}</symbol>' for i,f in enumerate((s1,s2,s3,s4),1))+'</svg>'
