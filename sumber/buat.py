"""Pembuat index.html. Jalankan dari folder PORTO: python sumber/buat.py
Awas: perintah ini menimpa index.html, termasuk perubahan yang ditulis langsung di sana."""
import os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import camp as a,feed,hp
X='target="_blank" rel="noopener"'
u_asep='https://ascep.muhammadfikryhaykhal.workers.dev/';u_taro='https://taro-cat-rose.vercel.app/';u_kael='https://github.com/mufihal/Kael-The-Gladiator';u_debug='https://debugcase.muhammadfikryhaykhal.workers.dev/';u_bone='https://github.com/mufihal/B-One';u_kelapa='https://kelapa-simulator.muhammadfikryhaykhal.workers.dev/'
def logo(n,alt,fb):
    for e in('png','jpg','svg','webp'):
        if os.path.exists(f'logo/{n}.{e}'):return f'<img src="logo/{n}.{e}" alt="{alt}">'
    return fb
F=dict(asep=a.ava('asep',a.C,lid=.58),taro=a.ava('taro',a.V,lid=.36,mouth='tongue'))
def card(c,u,n,t,s): return f'<a class="card" {X} href="{u}"><span class="pic {c}">{logo(n,"Logo "+t,F.get(n,""))}</span><h3>{t}</h3><p>{s}</p></a>'
PROF=[feed.prof('fikry','https://www.instagram.com/muhammadfikryhaykhal','@muhammadfikryhaykhal','Instagram','',a.ava('taro',a.V,lid=.36,mouth='grin'),a.G,'ig',X,lagi=f'<a class="kunjung dua" {X} href="https://www.tiktok.com/@fkryhaykhal">TikTok @fkryhaykhal</a>'),
 feed.prof('konsultasi','https://www.instagram.com/kd.consultant.academic','@kd.consultant.academic','Instagram','Tempat konsultasi',a.ava('putih',a.V,lid=.3,tabby=0,specs=a.glasses,mz='#fff3df'),a.P,'ig',X),
 feed.prof('tiktok','https://www.tiktok.com/@p.rdxxxxx','@p.rdxxxxx','TikTok','Video di TikTok',a.ava('hitam',a.C,lid=.3,mouth='grin'),a.C,'tt',X),
 feed.prof('store','https://www.instagram.com/hmtistore22','@hmtistore22','Instagram','Sosial media yang saya garap',a.ava('krem',a.G,lid=.4,mouth='tongue'),a.Y,'ig',X),
 feed.prof('github','https://github.com/mufihal','mufihal','GitHub','Kode dan game saya',a.ava('asep',a.P,lid=.3,mouth='smug'),'#b98aff','gh',X)]
kartu_akun=''.join(f'\n\n<!-- ===== KARTU AKUN {i}: {n} ===== -->\n{x}' for i,(n,x) in enumerate(zip(['Instagram Fikry','Instagram konsultasi','TikTok p.rdxxxxx','Instagram hmtistore22','GitHub'],PROF),1))+'\n\n'
css='''
*{box-sizing:border-box;min-width:0}
main{overflow-x:clip}html{scroll-behavior:smooth;background:#000;-webkit-text-size-adjust:100%}
body{margin:0;color-scheme:dark;color:#f3ead7;font:400 17px/1.55 "Schibsted Grotesk","Helvetica Neue",Arial,sans-serif;overflow-x:clip}
h1,h2,h3,p{margin:0}a{color:inherit;text-decoration:none}svg,img{display:block}
.o{stroke:#000;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.l{fill:none;stroke-linecap:round;stroke-linejoin:round}
.pupil{transition:transform .12s ease-out}
:focus-visible{outline:3px solid #1fd0f5;outline-offset:4px;border-radius:12px}
header{position:relative;z-index:3;max-width:1240px;margin:auto;padding:18px 24px;display:flex;align-items:center;gap:6px}
.me{font:400 17px "Dela Gothic One",sans-serif;margin-right:auto;min-height:44px;display:flex;align-items:center}
header a:not(.blob){padding:0 12px;min-height:44px;display:flex;align-items:center;font-weight:500}.me.me{padding-left:0}
header a:not(.blob):hover{color:#19fb9b}
.blob{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 28px;color:#000;font-weight:700;border-radius:24px 20px 26px 19px/22px 26px 20px 25px;background:linear-gradient(68deg,#f087ff 17%,#19fb9b 17.500% 40%,#1fd0f5 40.500% 66%,#ffd512 66.500%);transition:transform .15s}
.blob:hover{transform:rotate(-2deg) scale(1.04)}

.hero{position:relative;text-align:center;margin-top:-82px;padding-top:88px}
.sky{position:absolute;inset:0;width:100%;height:100%}
.letter{position:relative;z-index:1;width:min(860px,90vw,74vh);min-width:min(400px,90vw);margin:auto}
h1{pointer-events:none}
.scene{position:relative;display:flex;align-items:flex-end;justify-content:space-between;max-width:min(1900px,max(165vh,760px));margin:clamp(-60px,-4vh,-14px) auto 0;padding:0 12px}
.kru{width:40%;overflow:visible}.meteor{width:21%;margin-bottom:9%}
.melayang{animation:melayang 4.2s ease-in-out infinite alternate}@keyframes melayang{from{transform:translateY(-13px)}to{transform:translateY(15px)}}
.putar{animation:putar 34s linear infinite}.orbit{animation:putar 15s linear infinite reverse}@keyframes putar{to{transform:rotate(360deg)}}
.apung{transform-box:fill-box;transform-origin:center;animation:apungkru 6s ease-in-out infinite}@keyframes apungkru{0%,100%{transform:translate(0,10px) rotate(-3deg)}30%{transform:translate(7px,-12px) rotate(2deg)}65%{transform:translate(-7px,-4px) rotate(4deg)}}
.dorong{transform-origin:0 0;animation:dorong .18s ease-in-out infinite alternate}@keyframes dorong{to{transform:scale(.9,1.16)}}
.hai{animation:hai 1.1s ease-in-out infinite alternate}@keyframes hai{from{transform:rotate(-5deg)}to{transform:rotate(7deg)}}

.meet{position:relative;max-width:1400px;margin:clamp(90px,11vw,170px) auto 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) minmax(0,1fr);align-items:center}
.wl,.wr{position:relative}.fly{width:112%;overflow:visible}.wr .fly{margin-left:-12%}
.mid{text-align:center;position:relative;z-index:2;padding-top:clamp(235px,21.5vw,310px)}
h2{font-weight:500;font-size:clamp(32px,3.6vw,50px);line-height:1.1;letter-spacing:-.02em;text-wrap:balance}
.meet .mid{padding-top:clamp(90px,9vw,130px)}.judul{width:min(100%,460px);margin:auto;overflow:visible;pointer-events:none}.temukan{width:min(100%,660px)}.temukan :is(.lt,.tw){animation:none}.tunggu .lt{animation-play-state:paused}
.mid p{margin:16px auto 26px;max-width:34ch;color:#c9c1b2}
.pills{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.pills a{display:flex;align-items:center;gap:11px;min-height:50px;padding:0 20px;border-radius:25px;background:#1d2022;font-weight:600;white-space:nowrap;transition:background .15s,color .15s}
.pills a::before{content:"";width:11px;height:11px;border-radius:50%;background:var(--c)}
.pills a:hover{background:var(--c);color:#000}.pills a:hover::before{background:#000}

.game{position:relative;overflow:hidden;padding:clamp(28px,3.5vw,52px) 24px 170px;text-align:center}
.sapa{position:relative;padding:clamp(70px,8vw,120px) 24px 0}.sapa .mid{padding-top:0}.sapa .mid p{margin-bottom:0}
.cards{--n:3;--j:24px;position:relative;z-index:1;display:flex;flex-wrap:wrap;justify-content:center;gap:var(--j);max-width:1000px;margin:44px auto 0}
.card{flex:0 0 calc((100% - var(--j)*(var(--n) - 1))/var(--n));background:#1d2022;border-radius:22px;padding:18px 18px 24px;text-align:left;transition:transform .2s}
.card:hover{transform:translateY(-6px) rotate(-1deg)}
.pic{display:grid;place-items:center;aspect-ratio:1;border-radius:14px;overflow:hidden;margin-bottom:18px}
.pic .ava{width:78%}.pic img{width:100%;height:100%;object-fit:contain}.pic img.full{object-fit:cover}
.v{background:#9945ff}.pic.g{background:#14f195}.p{background:#f087ff}.y{background:#ffd512}
h3{font-weight:700;font-size:21px;line-height:1.25}.card p{color:#c9c1b2;margin-top:4px}
.cl,.cr{position:absolute;bottom:0;width:clamp(150px,24vw,340px)}.cl{left:0}.cr{right:0}
/* Kartu profil */
.akun{position:relative;padding:clamp(28px,3.5vw,52px) 24px 0;max-width:1180px;margin:auto}
.profs{display:grid;gap:24px}
.prof{display:grid;grid-template-columns:260px minmax(0,1fr);background:#1d2022;border-radius:28px;overflow:hidden;transition:box-shadow .3s}
.prof:hover{box-shadow:0 18px 70px -22px var(--g)}
.who{padding:26px 24px;display:flex;flex-direction:column;align-items:flex-start;gap:16px;justify-content:center;overflow-wrap:anywhere}
.who p{color:#c9c1b2;margin-top:4px}
.cincin{padding:5px;border-radius:50%;background:conic-gradient(#f087ff,#ffd512,#19fb9b,#1fd0f5,#9945ff,#f087ff)}
.cincin .ava{width:92px;border-radius:50%;background:#1d2022}
.kunjung{display:inline-flex;align-items:center;min-height:46px;padding:0 22px;border-radius:23px;background:var(--g);color:#000;font-weight:700;transition:transform .15s}.kunjung:hover{transform:rotate(-2deg) scale(1.04)}
.rel{display:flex;gap:14px;overflow-x:auto;padding:18px;scrollbar-width:none;-webkit-overflow-scrolling:touch}.rel::-webkit-scrollbar{display:none}
.rel:focus-visible{outline-offset:-5px;border-radius:24px}
.post{flex:none;width:216px;aspect-ratio:4/5;border-radius:18px;overflow:hidden;transition:transform .25s}.tt .post{width:178px;aspect-ratio:9/14}
.dua{background:none;color:inherit;box-shadow:inset 0 0 0 2px var(--g);padding:0 18px;margin-top:-6px;font-size:15px}
.post svg,.post img{width:100%;height:100%;object-fit:cover}
@media(hover:hover){.post:hover{transform:translateY(-6px) rotate(-1.500deg)}}
@media(max-width:760px){.akun{padding-inline:16px}.prof{grid-template-columns:minmax(0,1fr);border-radius:24px}
 .who{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;padding:18px 18px 0;gap:14px}.cincin .ava{width:62px}.kunjung{grid-column:1/-1;justify-content:center}
 .rel{padding:16px 18px 18px;gap:12px}.post{width:min(170px,46vw)}.tt .post{width:min(150px,40vw)}.dua{margin-top:-4px}}
footer{text-align:center;padding:22px;font-size:15px;color:#c9c1b2;border-top:1px solid #2a2d30}

/* Gerak dan cahaya */
@keyframes naik{from{transform:translateY(26px);opacity:0}}
.lt{transform-box:fill-box;transform-origin:50% 100%;animation:jatuh .75s calc(var(--i)*70ms) cubic-bezier(.3,1.5,.5,1) backwards}
@keyframes jatuh{from{transform:translateY(-190px) rotate(-24deg) scale(.5);opacity:0}}
.li{transform-box:fill-box;transform-origin:50% 90%}
@keyframes goyang{25%{transform:rotate(-8deg) scale(1.05,.95)}60%{transform:rotate(6deg) scale(.97,1.05)}}
.tw{transform-box:fill-box;transform-origin:center;animation:kelip 3.2s ease-in-out infinite alternate}.tw:nth-of-type(2n){animation-duration:2.1s;animation-delay:-1s}.tw:nth-of-type(3n){animation-duration:4.3s}
@keyframes kelip{from{transform:scale(.72) rotate(-8deg)}to{transform:scale(1.12) rotate(6deg)}}
.eye{transform-box:fill-box;transform-origin:center;animation:kedip 5.2s var(--d,0s) infinite}
@keyframes kedip{0%,95%,100%{transform:none}97.500%{transform:scaleY(.06)}}
#langit{position:fixed;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
#debu{position:absolute;left:50%;bottom:0;width:min(560px,96%);height:130%;transform:translateX(-50%);pointer-events:none;z-index:2}
.glow{position:absolute;left:50%;bottom:0;width:92%;aspect-ratio:1.7;transform:translateX(-50%);background:radial-gradient(closest-side,rgb(255 138 61/.3),rgb(153 69 255/.2) 48%,#0000);animation:nyala 1.9s ease-in-out infinite alternate;pointer-events:none}
@keyframes nyala{0%{opacity:.7}35%{opacity:.95}55%{opacity:.78}100%{opacity:1}}
.kru,.meteor{position:relative}.meteor{cursor:pointer;transition:scale .25s cubic-bezier(.3,1.8,.5,1);transform-origin:50% 100%}.meteor.besar{scale:1.13}
h1.px{position:relative;z-index:1}
.px{translate:calc(var(--mx,0)*var(--k)*1px) calc(var(--my,0)*var(--k)*.5px);transition:translate .35s ease-out}
.fly{animation:layang 4.2s ease-in-out infinite alternate}.wr .fly{animation-duration:3.5s;animation-direction:alternate-reverse}
@keyframes layang{from{transform:translateY(-12px) rotate(-1.200deg)}to{transform:translateY(12px) rotate(1.200deg)}}
.bit{position:absolute;width:var(--s);height:calc(var(--s)*.62);background:var(--c);left:var(--x);top:var(--y);animation:putar var(--t) linear infinite;pointer-events:none}
@keyframes putar{0%{transform:translateY(0) rotate(0) scaleX(1)}25%{transform:translateY(-16px) rotate(80deg) scaleX(.4)}50%{transform:translateY(-4px) rotate(180deg) scaleX(1)}75%{transform:translateY(14px) rotate(265deg) scaleX(.5)}100%{transform:translateY(0) rotate(360deg) scaleX(1)}}
.pills a{transition:background .15s,color .15s,transform .2s,box-shadow .2s}.pills a:hover{transform:translateY(-3px);box-shadow:0 8px 30px -8px var(--c)}
.pills a::before{animation:denyut 2.4s ease-in-out infinite alternate}@keyframes denyut{from{box-shadow:0 0 0 0 var(--c)}to{box-shadow:0 0 12px 1px var(--c)}}
.cards{perspective:1100px}
.card{position:relative;transform:rotateX(calc(var(--ry,0)*-9deg)) rotateY(calc(var(--rx,0)*11deg));box-shadow:0 0 0 0 var(--g);transition:transform .25s ease-out,box-shadow .3s}
.card:hover,.card:focus-visible{transform:translateY(-8px) rotateX(calc(var(--ry,0)*-9deg)) rotateY(calc(var(--rx,0)*11deg));box-shadow:0 18px 60px -16px var(--g)}
.card:nth-child(1){--g:#9945ff}.card:nth-child(2){--g:#f087ff}.card:nth-child(3){--g:#ffd512}.card:nth-child(4){--g:#14f195}.card:nth-child(5){--g:#1fd0f5}.card:nth-child(6){--g:#ff8a3d}
.pic{position:relative}.pic::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at calc(50% + var(--rx,0)*50%) calc(50% + var(--ry,0)*50%),#fff5,#fff0 55%);opacity:0;transition:opacity .25s}.card:hover .pic::after{opacity:1}
.card:active{scale:.97}.pills a:active,.blob:active{scale:.95}
.cl svg,.cr svg{width:100%}
@supports(animation-timeline:view()){
 .meet>.wl{animation:dariKiri linear both;animation-timeline:view();animation-range:entry 0% cover 48%}
 .meet>.wr{animation:dariKanan linear both;animation-timeline:view();animation-range:entry 0% cover 48%}
 .card{animation:tumbuh linear backwards;animation-timeline:view();animation-range:entry 0% entry 85%}
}
@keyframes dariKiri{from{translate:-34% 40px;rotate:-9deg}}@keyframes dariKanan{from{translate:34% 40px;rotate:9deg}}
@keyframes tumbuh{from{translate:0 90px;scale:.86}}

/* Kucing dan handphone */
.prof[hidden],.panggung[hidden]{display:none}
.profs{position:relative;z-index:1}
.panggung{--w:min(400px,82vw,58vh);position:relative;z-index:2;height:calc(var(--w)*1.63);pointer-events:none}
.panggung.rendah{height:calc(var(--w)*.56)}
.adegan{position:absolute;left:50%;bottom:0;width:var(--w);aspect-ratio:420/680;margin-left:calc(var(--w)/-2)}
.kucing,.badan,.cakar{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.hape{position:absolute;left:33%;top:41.500%;width:34%;padding:0;border:0;background:none;color:#000;cursor:pointer;pointer-events:auto;touch-action:manipulation;filter:drop-shadow(0 0 26px rgb(25 251 155/.38))}
.hape svg{width:100%;transition:transform .18s}.hape:hover svg{transform:scale(1.05)}
.rendah .hape,[data-s=panik] .hape,[data-s=lari] .hape{transform:translateY(83%) rotate(-12deg) scale(.86)}
.hape[aria-expanded=false] .t2,.hape[aria-expanded=true] .t1{display:none}
.denyut{transform-box:fill-box;transform-origin:center;animation:denyut 1.5s ease-out infinite}@keyframes denyut{to{transform:scale(2.100);opacity:0}}
.k{display:none}
[data-s=tutup] :is(.layang,.tenang,.pegang),[data-s=ambil] :is(.layang,.tenang,.angkat),[data-s=panik] :is(.layang,.kaget,.angkat),[data-s=lari] :is(.lari-a,.lari-b,.kaget,.angkat),[data-s=datang] :is(.lari-a,.lari-b,.tenang,.angkat){display:inline}
[data-s=tutup] .adegan{rotate:5deg;animation:apung 7s ease-in-out infinite}@keyframes apung{0%,100%{translate:0 0;rotate:0deg}28%{translate:2.500% -3.500%;rotate:6deg}68%{translate:-2.500% 2%;rotate:-6deg}}
[data-s=buka] .kucing{display:none}[data-s=datang] .badan{scale:-1 1}
.lari-a,.lari-b{animation:langkah .26s steps(1) infinite}.lari-b{animation-delay:-.13s}@keyframes langkah{50%{visibility:hidden}}
:is([data-s=lari],[data-s=datang]) .badan{animation:lompat .26s ease-in-out infinite}@keyframes lompat{50%{translate:0 -3%}}
[data-s=panik] .badan{animation:gemetar .12s linear infinite}@keyframes gemetar{25%{translate:-1.500% 0}75%{translate:1.500% 0}}
.kibas{transform-box:view-box;transform-origin:150px 292px}.dua-k{transform-origin:270px 292px}
:is([data-s=panik],[data-s=lari]) .kibas{animation:kibas .16s ease-in-out infinite alternate}@keyframes kibas{from{transform:rotate(-9deg)}to{transform:rotate(13deg)}}

/* Layar menengah */
@media(max-width:1080px){
 .meet{grid-template-columns:repeat(2,minmax(0,1fr));max-width:820px;margin-top:clamp(70px,11vw,120px)}
 .mid,.meet .mid{grid-column:1/-1;order:3;padding:34px 20px 0}.judul:not(.temukan){width:min(74vw,400px)}.fly{width:106%}.wr .fly{margin-left:-6%}
 .pills{max-width:560px;margin:auto}
 .game{padding-bottom:clamp(170px,25vw,250px)}
}
@media(min-width:761px) and (max-width:1000px) and (min-height:600px){.scene{margin-top:10px}.kru{width:41%}}
@media(max-height:520px) and (min-width:761px){.hero{padding-top:70px}.letter{min-width:300px}.meteor{width:18%}}
@media(max-width:760px){
 header{padding:12px 16px;gap:2px}header a:not(.blob):not(.me){padding:0 10px;font-size:15px}.blob{padding:0 18px}
 .hero{margin-top:-70px;padding-top:88px}
 .scene{flex-wrap:wrap;margin-top:18px;padding:0 4px}
 .meteor{order:-1;width:44%;margin:0 28% -34px;z-index:1}.kru{width:50%}
 .glow{width:130%;bottom:12%}
}
@media(max-width:640px){
 .cards{--n:1;--j:18px;max-width:360px}
 .game{padding-inline:20px;padding-bottom:190px}
}
@media(min-width:641px) and (max-width:1080px){.cards{--n:2;--j:18px;max-width:600px}.card{padding:12px 12px 18px;border-radius:18px}h3{font-size:18px}.card p{font-size:15px}}
@media(max-width:350px){.me{font-size:15px}header a:not(.blob):not(.me){padding:0 6px;font-size:14px}.blob{padding:0 13px;font-size:15px}.pills a{padding:0 16px;font-size:15px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
'''
sky='<svg class="sky" viewBox="0 0 1440 800" preserveAspectRatio="xMidYMin slice" aria-hidden="true">'+a.planet_(190,322,70,'#4a2f86','#35206a','#7d5bd0')+a.planet_(1300,300,44,'#1c5f7a','#14475c')+''+a.sp(170,190,34)+a.sp(1250,170,30)+a.sp(330,330,14)+'<path d="M340 210L450 100" stroke="#f3ead7" stroke-width="3" stroke-dasharray="7 7"/><circle cx="340" cy="210" r="6" fill="#ffd512"/><circle cx="450" cy="100" r="6" fill="#ffd512"/><circle cx="1130" cy="260" r="4" fill="#ffd512"/><circle cx="1360" cy="230" r="5" fill="#ffd512"/><circle cx="90" cy="300" r="4" fill="#ffd512"/></svg>'
px=lambda s,k:s.replace('class="kru','style="--k:%d" class="px kru'%k,1)
def bits(n):
    B={1:[(7,8,22,a.V,9),(47,12,16,a.G,7),(52,30,13,a.P,8),(93,4,18,a.Y,11),(4,88,15,a.C,8),(96,90,20,a.V,10)],2:[(9,22,20,a.P,9),(90,16,24,a.C,11),(5,46,14,a.Y,7),(95,42,15,a.G,8),(30,8,12,a.V,8),(70,6,13,a.Y,9),(36,93,18,a.V,10),(52,90,14,a.C,7),(64,95,18,a.G,9)]}[n]
    return ''.join(f'<i class="bit" style="--x:{x}%;--y:{y}%;--s:{s}px;--c:{c};--t:{t}s"></i>' for x,y,s,c,t in B)
html=f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portofolio Muh. Fikry Haykhal</title>
<meta name="claude:search" content="Landing page portofolio pembuat game bergaya luar angkasa: latar hitam, warna neon, tulisan Portofolio berbentuk potongan kertas dan pipa mengilap, serta kucing astronot yang melayang mengamati meteor kecil. Pengunjung bisa mengklik handphone milik kucing untuk mengeluarkan akun sosial media dan enam game. Nama lain: personal website, game portfolio.">
<meta name="description" content="Portofolio Muh. Fikry Haykhal: enam game dan semua sosial media.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<canvas id="langit" aria-hidden="true"></canvas>
<header><a class="me" href="#atas">Fikry</a><a href="#sosial">Sosial media</a><a class="blob" href="#game">Lihat game</a></header>
<main>
<!-- ===== BAGIAN PEMBUKA ===== -->
<div class="hero" id="atas">{sky}<h1>{a.lettering()}</h1>
 <div class="scene"><div class="glow"></div>{px(a.kru_kiri(),7)}{a.meteor()}{px(a.kru_kanan(),12)}<canvas id="debu" aria-hidden="true"></canvas></div></div>
<!-- ===== SOSIAL MEDIA ===== -->
<section class="sapa" id="sosial">{bits(1)}
<div class="mid"><h2>{a.judul_temukan()}</h2><p>Mau konsultasi, lihat video, atau intip kodenya? Pilih saja.</p></div></section>
<section class="akun" id="akun" aria-label="Akun saya"><div class="profs">{kartu_akun}</div>

<!-- ===== KUCING DAN HANDPHONE ===== -->
{hp.panggung()}</section>
<section class="meet" id="game"><div class="wl">{a.fly_left()}</div>
<!-- JUDUL GAME -->
<div class="mid"><h2>{a.judul_game()}</h2></div><div class="wr">{a.fly_right()}</div></section>
<section class="game" aria-label="Kartu game">{bits(2)}<div class="cards">
<!-- ===== KARTU GAME: Asep ===== -->
{card('v',u_asep,'asep','Asep: Hari yang Sama','Main di browser')}
<!-- ===== KARTU GAME: TaroCat ===== -->
{card('p',u_taro,'taro','TaroCat','Main di browser')}
<!-- ===== KARTU GAME: Kael ===== -->
{card('y',u_kael,'kael','Kael the Gladiator','Lihat di GitHub')}
<!-- ===== KARTU GAME: DebugCase ===== -->
{card('g',u_debug,'debugcase','DebugCase','Main di browser')}
<!-- ===== KARTU GAME: Kelapa Simulator ===== -->
{card('p',u_kelapa,'kelapa','Kelapa Simulator','Main di browser')}
<!-- ===== KARTU GAME: B'One ===== -->
{card('v',u_bone,'b-one',"B'One",'Lihat di GitHub')}</div>{a.corner_l()}{a.corner_r()}</section>
</main>
<!-- ===== KAKI HALAMAN ===== -->
<footer>Muh. Fikry Haykhal, 2026</footer>
<script>
{{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
const rnd=(a,b)=>a+Math.random()*(b-a);

// Mata kucing mengikuti kursor atau sentuhan. Tanpa keduanya, mereka melirik sendiri.
const pupils=$$('.pupil');let queued=false,last=0,mx=0,my=0;
const look=(x,y)=>{{const at=pupils.map(p=>{{const b=p.ownerSVGElement.getBoundingClientRect();return b.bottom<0||b.top>innerHeight?null:[p.parentNode.getBoundingClientRect(),p.parentNode.getScreenCTM()]}});
 pupils.forEach((p,i)=>{{const r=at[i];if(!r)return;const[o,m]=r,dx=x-o.left-o.width/2,dy=y-o.top-o.height/2,s=Math.sign(m.a*m.d-m.b*m.c),a=Math.atan2(s*(m.a*dy-m.b*dx),s*(m.d*dx-m.c*dy)); // mengikuti kemiringan kepala
  p.style.transform=`translate(${{Math.cos(a)*13}}px,${{Math.sin(a)*8}}px)`}})}};
const hero=$('.hero');
addEventListener('pointermove',e=>{{mx=e.clientX;my=e.clientY;last=performance.now();if(queued)return;queued=true;requestAnimationFrame(()=>{{queued=false;look(mx,my);
 if(fine&&!calm&&scrollY<hero.offsetHeight){{hero.style.setProperty('--mx',(mx/innerWidth*2-1).toFixed(3));hero.style.setProperty('--my',(my/innerHeight*2-1).toFixed(3))}}}})}},{{passive:true}});
// Saat tidak ada kursor, para astronot mengamati meteor
const lirik=()=>{{const m=$('.meteor').getBoundingClientRect();m.bottom>0?look(m.left+m.width/2+rnd(-40,40),m.top+m.height*.45+rnd(-30,30)):look(rnd(0,innerWidth),rnd(0,innerHeight))}};lirik();
if(!calm)setInterval(()=>{{if(!document.hidden&&performance.now()-last>3000)lirik()}},2400);
$$('.eye').forEach((e,i)=>e.style.setProperty('--d',-((i>>1)*1.37%5.2)+'s')); // dua mata satu kucing berkedip bersamaan

// Kartu miring mengikuti kursor
if(fine&&!calm)$$('.card').forEach(c=>{{c.addEventListener('pointermove',e=>{{const r=c.getBoundingClientRect();c.style.setProperty('--rx',((e.clientX-r.left)/r.width*2-1).toFixed(2));c.style.setProperty('--ry',((e.clientY-r.top)/r.height*2-1).toFixed(2))}});
 c.addEventListener('pointerleave',()=>{{c.style.removeProperty('--rx');c.style.removeProperty('--ry')}})}});

// Postingan bergeser pelan ke kiri lalu ke kanan. Berhenti saat disentuh atau disorot.
$$('.rel').forEach((r,i)=>{{let arah=i%2?-1:1,pos=0,tahan=0,atas=false,tampak=false,lalu=0;const max=()=>r.scrollWidth-r.clientWidth;
 if(i%2)r.scrollLeft=pos=max();
 const sentuh=()=>{{tahan=performance.now()+2500}};
 ['pointerdown','touchmove','wheel','keydown'].forEach(e=>r.addEventListener(e,sentuh,{{passive:true}}));
 r.addEventListener('pointerenter',e=>{{if(e.pointerType==='mouse')atas=true}});r.addEventListener('pointerleave',()=>atas=false);
 new IntersectionObserver(([e])=>tampak=e.isIntersecting).observe(r);
 const jalan=t=>{{requestAnimationFrame(jalan);const dt=Math.min(t-lalu,50);lalu=t;if(calm||atas||!tampak||t<tahan){{pos=r.scrollLeft;return}}
  const m=max();if(m<2)return;if(Math.abs(r.scrollLeft-pos)>3)pos=r.scrollLeft;pos+=arah*dt*.028;if(pos>=m){{pos=m;arah=-1}}else if(pos<=0){{pos=0;arah=1}}r.scrollLeft=pos}};
 requestAnimationFrame(jalan)}});

// Huruf judul jatuh satu per satu saat pertama kali terlihat
$$('.judul:not(.temukan)').forEach(j=>{{j.classList.add('tunggu');new IntersectionObserver(([e],o)=>{{if(e.isIntersecting){{j.classList.remove('tunggu');o.disconnect()}}}},{{threshold:.35}}).observe(j)}});

// Kucing memegang handphone. Klik: handphone jatuh, kartu akun keluar satu per satu, kucing lari. Klik lagi: semuanya berbalik.
const pg=$('#panggung'),hape=$('#hape'),kuc=$('.kucing'),kartu=$$('.profs .prof'),sapa=$('.sapa');let sibuk=false,koreksi=0,disentuh=false;
const JATUH='translateY(83%) rotate(-12deg) scale(.86)',PEGAS='cubic-bezier(.3,1.4,.5,1)',jeda=ms=>new Promise(r=>setTimeout(r,ms)),dasar=()=>pg.getBoundingClientRect().bottom;
const main=(e,k,o)=>e.animate(k,o).finished.catch(()=>{{}}),gulirke=y=>scrollBy({{top:y,behavior:'instant'}});
const gulir=(jarak,ms)=>new Promise(ok=>{{let t0,lalu=0;const f=t=>{{t0??=t;const q=Math.min(1,(t-t0)/ms),y=Math.round(jarak*(q<.5?2*q*q:1-(2-2*q)**2/2));if(disentuh)return ok();gulirke(y-lalu);lalu=y;q<1?requestAnimationFrame(f):ok()}};requestAnimationFrame(f)}});
// Tinggi halaman berubah, tetapi handphone tetap di tempatnya di layar. Yang ada di atasnya bergeser halus.
const jangkar=ubah=>{{const el=[hero,sapa,...kartu.filter(k=>!k.hidden)],a=el.map(e=>e.getBoundingClientRect().top),y=dasar(),y0=scrollY;
 el.forEach(e=>e.getAnimations().forEach(n=>n.id==='geser'&&n.cancel()));ubah();gulirke(dasar()-y);koreksi+=scrollY-y0;
 el.forEach((e,i)=>{{const b=e.getBoundingClientRect(),d=a[i]-b.top;if(!e.hidden&&Math.abs(d)>1&&b.bottom>-900)e.animate([{{transform:`translateY(${{d}}px)`}},{{transform:'none'}}],{{duration:380,easing:'cubic-bezier(.3,.8,.4,1)',id:'geser'}})}})}};
const mulut=k=>{{const h=hape.getBoundingClientRect(),b=k.getBoundingClientRect();return`translate(${{h.left+h.width/2-b.left-b.width/2}}px,${{h.top+h.height/2-b.top-b.height/2}}px) scale(.05) rotate(-25deg)`}};
const denyutHape=()=>hape.animate([{{transform:JATUH}},{{transform:JATUH+' scale(1.14)'}},{{transform:JATUH}}],260);
const tampil=(k,i)=>{{k.hidden=false;const r=k.querySelector('.rel');if(i%2)r.scrollLeft=r.scrollWidth}};
const label=b=>{{hape.setAttribute('aria-expanded',b);hape.setAttribute('aria-label',b?'Klik lagi: masukkan akun ke handphone':'Klik here: tampilkan akun sosial media saya')}};
const luar=()=>innerWidth/2+pg.firstElementChild.offsetWidth*.8;
const keluar=async()=>{{const ad=pg.firstElementChild,{{translate,rotate}}=getComputedStyle(ad);pg.dataset.s='panik';ad.animate([{{translate,rotate}},{{translate:'0 0',rotate:'0deg'}}],{{duration:320,easing:'ease-out'}});const b=dasar()-innerHeight+14;if(b>0)gulir(b,500);
 await main(hape,[{{transform:'none',easing:'cubic-bezier(.5,0,.9,.6)'}},{{transform:'translateY(86%) rotate(-34deg) scale(.86)',offset:.5,easing:'ease-out'}},{{transform:'translateY(56%) rotate(6deg) scale(.86)',offset:.72,easing:'ease-in'}},{{transform:JATUH}}],820);label(true);
 const kabur=(async()=>{{await jeda(650);pg.dataset.s='lari';await main(kuc,[{{transform:'none'}},{{transform:'translateX(-7%)',offset:.18}},{{transform:`translateX(${{luar()}}px)`}}],{{duration:1150,easing:'ease-in'}});pg.dataset.s='buka'}})();
 for(const[i,k]of kartu.entries()){{jangkar(()=>{{pg.classList.add('rendah');tampil(k,i)}});denyutHape();await main(k,[{{transform:mulut(k),opacity:.3}},{{transform:'none',opacity:1}}],{{duration:520,easing:PEGAS}})}}
 await kabur;await jeda(250);if(!disentuh)await gulir(sapa.getBoundingClientRect().top,1000)}};
const masuk=async()=>{{for(let i=kartu.length-1;i>=0;i--){{const k=kartu[i];denyutHape();await main(k,[{{transform:'none',opacity:1}},{{transform:mulut(k),opacity:.3}}],{{duration:330,easing:'cubic-bezier(.6,0,.9,.5)'}});
  jangkar(()=>{{k.hidden=true;if(!i){{pg.dataset.s='datang';pg.classList.remove('rendah');hape.style.transform=JATUH}}}})}}
 if(pg.firstElementChild.getBoundingClientRect().top<20)gulir(Math.min(0,dasar()-innerHeight+14),600);
 await main(kuc,[{{transform:`translateX(${{luar()}}px)`}},{{transform:'none'}}],{{duration:1100,easing:'ease-out'}});pg.dataset.s='ambil';label(false);
 await main(hape,[{{transform:JATUH}},{{transform:'translateY(-14%) rotate(8deg)',offset:.7}},{{transform:'none'}}],{{duration:480,easing:'ease-out'}});hape.style.transform='';pg.dataset.s='tutup'}};
kartu.forEach(k=>k.hidden=true);pg.hidden=false;
['wheel','touchmove','keydown'].forEach(e=>addEventListener(e,()=>disentuh=true,{{passive:true}}));
hape.addEventListener('click',async()=>{{if(sibuk)return;sibuk=true;disentuh=false;const buka=pg.dataset.s==='tutup';document.documentElement.style.overflowAnchor='none';
 if(calm){{kartu.forEach((k,i)=>buka?tampil(k,i):k.hidden=true);pg.classList.toggle('rendah',buka);pg.dataset.s=buka?'buka':'tutup';label(buka);(buka?sapa:pg).scrollIntoView({{behavior:'instant',block:buka?'start':'center'}})}}
 else await(buka?keluar():masuk());
 document.documentElement.style.overflowAnchor='';sibuk=false}});

// Langit berbintang di seluruh halaman, dan debu dari meteor
const sky=$('#langit'),em=$('#debu'),S=sky.getContext('2d'),E=em.getContext('2d'),warna=['#ffd512','#f3ead7','#f3ead7','#1fd0f5','#f087ff'];
let ox=0,oy=0,ow=0,W,H,ew,eh,stars=[],sparks=[],jatuh=null,next=4000,seen=true;
const fit=(cv,g)=>{{const d=Math.min(devicePixelRatio||1,2),w=cv.clientWidth,h=cv.clientHeight;cv.width=w*d;cv.height=h*d;g.setTransform(d,0,0,d,0,0);return[w,h]}};
const size=()=>{{const w0=W;[W,H]=fit(sky,S);[ew,eh]=fit(em,E);{{const a=em.getBoundingClientRect(),f=$('.meteor').getBoundingClientRect();ox=f.left-a.left+f.width*.5;oy=f.top-a.top+f.height*.5;ow=f.width}}if(W!==w0)stars=Array.from({{length:Math.min(150,Math.round(W*H/9000))}},()=>({{x:Math.random(),y:Math.random(),r:rnd(.6,1.9),c:warna[Math.floor(rnd(0,5))],f:rnd(0,6),v:rnd(.05,.2)}}));if(calm)draw(0)}};
const spark=(n,p=1)=>{{for(let i=0;i<n;i++){{const a=rnd(0,6.283),v=rnd(.25,1)*p;sparks.push({{x:ox+Math.cos(a)*ow*.26,y:oy+Math.sin(a)*ow*.26,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,d:rnd(.005,.012),r:rnd(1.5,4.2),c:Math.random()<.6?'#ffd512':'#ff8a3d',f:rnd(0,6)}})}}}};
const draw=t=>{{S.clearRect(0,0,W,H);
 for(const s of stars){{const y=((s.y*H-(scrollY-koreksi)*s.v)%H+H)%H;S.globalAlpha=.35+.45*Math.abs(Math.sin(t/1500+s.f));S.fillStyle=s.c;S.beginPath();S.arc(s.x*W,y,s.r,0,7);S.fill()}}
 if(jatuh){{const j=jatuh;j.p+=.02;const x=j.x+j.p*W*.3,y=j.y+j.p*H*.26,g=S.createLinearGradient(x-90,y-60,x,y);g.addColorStop(0,'#f3ead700');g.addColorStop(1,'#f3ead7');S.globalAlpha=Math.sin(Math.min(j.p,1)*Math.PI);S.strokeStyle=g;S.lineWidth=2.5;S.lineCap='round';S.beginPath();S.moveTo(x-90,y-60);S.lineTo(x,y);S.stroke();if(j.p>=1)jatuh=null}}
 S.globalAlpha=1}};
const embers=()=>{{E.clearRect(0,0,ew,eh);sparks=sparks.filter(s=>s.l>0);for(const s of sparks){{s.l-=s.d;s.f+=.07;s.x+=s.vx+Math.sin(s.f)*.5;s.y+=s.vy;E.globalAlpha=Math.max(0,s.l);E.fillStyle=s.c;E.beginPath();E.arc(s.x,s.y,s.r*Math.max(0,s.l),0,7);E.fill()}}E.globalAlpha=1}};
size();addEventListener('resize',size);addEventListener('load',size);
if(!calm){{
 new IntersectionObserver(([e])=>seen=e.isIntersecting).observe(em);
 let prev=0;const loop=t=>{{requestAnimationFrame(loop);if(t-prev<15)return;prev=t;if(t>next){{jatuh={{x:rnd(0,W*.7),y:rnd(0,H*.35),p:0}};next=t+rnd(5000,10000)}}draw(t);if(seen){{if(Math.random()<.22)spark(1);embers()}}}};
 requestAnimationFrame(loop);
 const mt=$('.meteor');mt.addEventListener('click',()=>{{spark(45,2.6);mt.classList.add('besar');setTimeout(()=>mt.classList.remove('besar'),260)}});
}}
}}
</script></body></html>'''
open('index.html','w',encoding='utf-8',newline='\n').write(html);print('index.html selesai dibuat')
