"""Pembuat index.html. Jalankan dari folder PORTO: python sumber/buat.py
Awas: perintah ini menimpa index.html, termasuk perubahan yang ditulis langsung di sana."""
import os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import camp as a,feed
X='target="_blank" rel="noopener"'
u_asep='https://ascep.muhammadfikryhaykhal.workers.dev/';u_taro='https://taro-cat-rose.vercel.app/';u_kael='https://github.com/mufihal/Kael-The-Gladiator';u_debug='https://debugcase.muhammadfikryhaykhal.workers.dev/'
def logo(n,alt,fb):
    for e in('png','jpg','svg','webp'):
        if os.path.exists(f'logo/{n}.{e}'):return f'<img src="logo/{n}.{e}" alt="{alt}">'
    return fb
F=dict(asep=a.ava('asep',a.C,lid=.58,hat=a.headband()),taro=a.ava('taro',a.V,lid=.36,mouth='tongue',hat=a.witch))
def card(c,u,n,t,s): return f'<a class="card" {X} href="{u}"><span class="pic {c}">{logo(n,"Logo "+t,F.get(n,""))}</span><h3>{t}</h3><p>{s}</p></a>'
PROF=[feed.prof('fikry','https://www.instagram.com/muhammadfikryhaykhal','Fikry Haykhal','Instagram','@muhammadfikryhaykhal',a.ava('taro',a.V,lid=.36,mouth='grin'),a.G,'ig',X,lagi=f'<a class="kunjung dua" {X} href="https://www.tiktok.com/@fkryhaykhal">TikTok @fkryhaykhal</a>'),
 feed.prof('konsultasi','https://www.instagram.com/share/GukG0xA0p','Instagram konsultasi','Instagram','Tempat konsultasi',a.ava('putih',a.V,lid=.3,tabby=0,specs=a.glasses,mz='#fff3df'),a.P,'ig',X),
 feed.prof('tiktok','https://www.tiktok.com/@p.rdxxxxx','@p.rdxxxxx','TikTok','Video di TikTok',a.ava('hitam',a.C,lid=.3,mouth='grin',hat=a.cap_()),a.C,'tt',X),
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
.name{position:relative;z-index:1;font:400 clamp(23px,min(3vw,5vh),56px)/1.15 "Dela Gothic One",sans-serif;letter-spacing:.01em;margin-top:14px}
.scene{position:relative;display:flex;align-items:flex-end;justify-content:space-between;max-width:min(1900px,max(165vh,760px));margin:clamp(-120px,-10vh,-50px) auto 0;padding:0 12px}
.camp{width:40%}.fire{width:21%;margin-bottom:6px}
.api{transform-origin:155px 320px;animation:api 2.6s ease-in-out infinite alternate}.api.b{animation-duration:1.7s;animation-direction:alternate-reverse}
@keyframes api{to{transform:scale(1.03,1.06) skewX(2deg)}}
.hai{animation:hai 1.1s ease-in-out infinite alternate}@keyframes hai{from{transform:rotate(-5deg)}to{transform:rotate(7deg)}}

.meet{position:relative;max-width:1400px;margin:clamp(90px,11vw,170px) auto 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) minmax(0,1fr);align-items:center}
.wl,.wr{position:relative}.fly{width:112%}.wr .fly{margin-left:-12%}
.mid{text-align:center;position:relative;z-index:2;padding-top:clamp(235px,21.5vw,310px)}
h2{font-weight:500;font-size:clamp(32px,3.6vw,50px);line-height:1.1;letter-spacing:-.02em;text-wrap:balance}
.mid p{margin:16px auto 26px;max-width:34ch;color:#c9c1b2}
.pills{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.pills a{display:flex;align-items:center;gap:11px;min-height:50px;padding:0 20px;border-radius:25px;background:#1d2022;font-weight:600;white-space:nowrap;transition:background .15s,color .15s}
.pills a::before{content:"";width:11px;height:11px;border-radius:50%;background:var(--c)}
.pills a:hover{background:var(--c);color:#000}.pills a:hover::before{background:#000}

.game{position:relative;overflow:hidden;padding:clamp(28px,3.5vw,52px) 24px 170px;text-align:center}
.sapa{position:relative;padding:clamp(70px,8vw,120px) 24px 0}.sapa .mid{padding-top:0}.sapa .mid p{margin-bottom:0}
.cards{position:relative;z-index:1;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;max-width:1180px;margin:44px auto 0}
.card{background:#1d2022;border-radius:22px;padding:18px 18px 24px;text-align:left;transition:transform .2s}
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
.name,.lead0{animation:naik .7s .9s cubic-bezier(.2,1.3,.4,1) backwards}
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
#bara{position:absolute;left:50%;bottom:0;width:min(560px,96%);height:130%;transform:translateX(-50%);pointer-events:none;z-index:2}
.glow{position:absolute;left:50%;bottom:-16%;width:92%;aspect-ratio:1.7;transform:translateX(-50%);background:radial-gradient(closest-side,rgb(255 178 60/.34),rgb(240 135 255/.17) 48%,#0000);animation:nyala 1.9s ease-in-out infinite alternate;pointer-events:none}
@keyframes nyala{0%{opacity:.7}35%{opacity:.95}55%{opacity:.78}100%{opacity:1}}
.camp,.fire{position:relative}.fire{cursor:pointer;transition:scale .25s cubic-bezier(.3,1.8,.5,1);transform-origin:50% 100%}.fire.besar{scale:1.13}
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
.card:nth-child(1){--g:#9945ff}.card:nth-child(2){--g:#f087ff}.card:nth-child(3){--g:#ffd512}.card:nth-child(4){--g:#14f195}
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

/* Layar menengah */
@media(max-width:1080px){
 .meet{grid-template-columns:repeat(2,minmax(0,1fr));max-width:820px;margin-top:clamp(70px,11vw,120px)}
 .mid{grid-column:1/-1;order:3;padding:34px 20px 0}.fly{width:106%}.wr .fly{margin-left:-6%}
 .pills{max-width:560px;margin:auto}
 .game{padding-bottom:clamp(170px,25vw,250px)}
}
@media(min-width:761px) and (max-width:1000px) and (min-height:600px){.scene{margin-top:10px}.camp{width:41%}}
@media(max-height:520px) and (min-width:761px){.hero{padding-top:70px}.letter{min-width:300px}.fire{width:18%}}
@media(max-width:760px){
 header{padding:12px 16px;gap:2px}header a:not(.blob):not(.me){padding:0 10px;font-size:15px}.blob{padding:0 18px}
 .hero{margin-top:-70px;padding-top:88px}
 .scene{flex-wrap:wrap;margin-top:18px;padding:0 4px}
 .fire{order:-1;width:44%;margin:0 28% -34px;z-index:1}.camp{width:50%}
 .glow{width:130%;bottom:12%}
}
@media(max-width:640px){
 .cards{grid-template-columns:minmax(0,1fr);max-width:360px;gap:18px}
 .game{padding-inline:20px;padding-bottom:190px}
}
@media(min-width:641px) and (max-width:1080px){.cards{grid-template-columns:repeat(2,minmax(0,1fr));max-width:600px;gap:18px}.card{padding:12px 12px 18px;border-radius:18px}h3{font-size:18px}.card p{font-size:15px}}
@media(max-width:350px){.me{font-size:15px}header a:not(.blob):not(.me){padding:0 6px;font-size:14px}.blob{padding:0 13px;font-size:15px}.pills a{padding:0 16px;font-size:15px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
'''
sky='<svg class="sky" viewBox="0 0 1440 800" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><path d="M-40 400C60 320 120 360 200 300C280 230 420 270 440 330C440 380 330 370 240 400C140 430 40 390-40 420Z" fill="#2b281f"/><path d="M1500 330C1400 330 1370 270 1270 280C1170 290 1120 350 1060 370C1140 400 1200 430 1290 430C1380 430 1440 400 1500 410Z" fill="#2b281f"/>'+a.sp(170,190,34)+a.sp(1250,170,30)+a.sp(330,330,14)+'<path d="M340 210L450 100" stroke="#f3ead7" stroke-width="3" stroke-dasharray="7 7"/><circle cx="340" cy="210" r="6" fill="#ffd512"/><circle cx="450" cy="100" r="6" fill="#ffd512"/><circle cx="1130" cy="260" r="4" fill="#ffd512"/><circle cx="1360" cy="230" r="5" fill="#ffd512"/><circle cx="90" cy="300" r="4" fill="#ffd512"/></svg>'
px=lambda s,k:s.replace('class="camp','style="--k:%d" class="px camp'%k,1)
def bits(n):
    B={1:[(7,8,22,a.V,9),(47,12,16,a.G,7),(52,30,13,a.P,8),(93,4,18,a.Y,11),(4,88,15,a.C,8),(96,90,20,a.V,10)],2:[(9,22,20,a.P,9),(90,16,24,a.C,11),(5,46,14,a.Y,7),(95,42,15,a.G,8),(30,8,12,a.V,8),(70,6,13,a.Y,9),(36,93,18,a.V,10),(52,90,14,a.C,7),(64,95,18,a.G,9)]}[n]
    return ''.join(f'<i class="bit" style="--x:{x}%;--y:{y}%;--s:{s}px;--c:{c};--t:{t}s"></i>' for x,y,s,c,t in B)
html=f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portofolio Muh. Fikry Haykhal</title>
<meta name="claude:search" content="Landing page portofolio pembuat game bergaya kemah malam: latar hitam, warna neon, tulisan Portofolio berbentuk potongan kertas dan pipa mengilap, serta kucing di sekitar api unggun. Pengunjung bisa membuka akun sosial media dan empat game. Nama lain: personal website, game portfolio.">
<meta name="description" content="Portofolio Muh. Fikry Haykhal: empat game dan semua sosial media.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<canvas id="langit" aria-hidden="true"></canvas>
<header><a class="me" href="#atas">Fikry</a><a href="#sosial">Sosial media</a><a class="blob" href="#game">Lihat game</a></header>
<main>
<!-- ===== BAGIAN PEMBUKA ===== -->
<div class="hero" id="atas">{sky}<h1>{a.lettering()}</h1>
<!-- NAMA -->
<p class="name">Muh. Fikry Haykhal</p>
 <div class="scene"><div class="glow"></div>{px(a.camp_left(),7)}{a.fire()}{px(a.camp_right(),12)}<canvas id="bara" aria-hidden="true"></canvas></div></div>
<!-- ===== SOSIAL MEDIA ===== -->
<section class="sapa" id="sosial">{bits(1)}
<div class="mid"><h2>Temukan saya di sini</h2><p>Mau konsultasi, lihat video, atau intip kodenya? Pilih saja.</p></div></section>
<section class="akun" id="akun" aria-label="Akun saya"><div class="profs">{kartu_akun}</div></section>
<section class="meet" id="game"><div class="wl">{a.fly_left()}</div>
<!-- JUDUL GAME -->
<div class="mid"><h2>Game saya</h2></div><div class="wr">{a.fly_right()}</div></section>
<section class="game" aria-label="Kartu game">{bits(2)}<div class="cards">
<!-- ===== KARTU GAME: Asep ===== -->
{card('v',u_asep,'asep','Asep: Hari yang Sama','Main di browser')}
<!-- ===== KARTU GAME: TaroCat ===== -->
{card('p',u_taro,'taro','TaroCat','Main di browser')}
<!-- ===== KARTU GAME: Kael ===== -->
{card('y',u_kael,'kael','Kael the Gladiator','Lihat di GitHub')}
<!-- ===== KARTU GAME: DebugCase ===== -->
{card('g',u_debug,'debugcase','DebugCase','Main di browser')}</div>{a.corner_l()}{a.corner_r()}</section>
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
const look=(x,y)=>{{const at=pupils.map(p=>{{const b=p.ownerSVGElement.getBoundingClientRect();return b.bottom<0||b.top>innerHeight?null:p.parentNode.getBoundingClientRect()}});
 pupils.forEach((p,i)=>{{const r=at[i];if(!r)return;const a=Math.atan2(y-r.top-r.height/2,x-r.left-r.width/2);p.style.transform=`translate(${{Math.cos(a)*13}}px,${{Math.sin(a)*8}}px)`}})}};
const hero=$('.hero');
addEventListener('pointermove',e=>{{mx=e.clientX;my=e.clientY;last=performance.now();if(queued)return;queued=true;requestAnimationFrame(()=>{{queued=false;look(mx,my);
 if(fine&&!calm&&scrollY<hero.offsetHeight){{hero.style.setProperty('--mx',(mx/innerWidth*2-1).toFixed(3));hero.style.setProperty('--my',(my/innerHeight*2-1).toFixed(3))}}}})}},{{passive:true}});
if(!calm)setInterval(()=>{{if(!document.hidden&&performance.now()-last>3000)look(rnd(0,innerWidth),rnd(0,innerHeight))}},2400);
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

// Langit berbintang di seluruh halaman, dan bara dari api unggun
const sky=$('#langit'),em=$('#bara'),S=sky.getContext('2d'),E=em.getContext('2d'),warna=['#ffd512','#f3ead7','#f3ead7','#1fd0f5','#f087ff'];
let ox=0,oy=0,ow=0,W,H,ew,eh,stars=[],sparks=[],jatuh=null,next=4000,seen=true;
const fit=(cv,g)=>{{const d=Math.min(devicePixelRatio||1,2),w=cv.clientWidth,h=cv.clientHeight;cv.width=w*d;cv.height=h*d;g.setTransform(d,0,0,d,0,0);return[w,h]}};
const size=()=>{{const w0=W;[W,H]=fit(sky,S);[ew,eh]=fit(em,E);{{const a=em.getBoundingClientRect(),f=$('.fire').getBoundingClientRect();ox=f.left-a.left+f.width*.42;oy=f.top-a.top+f.height*.72;ow=f.width}}if(W!==w0)stars=Array.from({{length:Math.min(150,Math.round(W*H/9000))}},()=>({{x:Math.random(),y:Math.random(),r:rnd(.6,1.9),c:warna[Math.floor(rnd(0,5))],f:rnd(0,6),v:rnd(.05,.2)}}));if(calm)draw(0)}};
const spark=(n,p=1)=>{{for(let i=0;i<n;i++)sparks.push({{x:ox+rnd(-.28,.28)*ow,y:oy,vx:rnd(-.35,.35)*p,vy:-rnd(.7,1.9)*p,l:1,d:rnd(.004,.011),r:rnd(1.5,4.2),c:Math.random()<.6?'#ffd512':'#f087ff',f:rnd(0,6)}})}};
const draw=t=>{{S.clearRect(0,0,W,H);
 for(const s of stars){{const y=((s.y*H-scrollY*s.v)%H+H)%H;S.globalAlpha=.35+.45*Math.abs(Math.sin(t/1500+s.f));S.fillStyle=s.c;S.beginPath();S.arc(s.x*W,y,s.r,0,7);S.fill()}}
 if(jatuh){{const j=jatuh;j.p+=.02;const x=j.x+j.p*W*.3,y=j.y+j.p*H*.26,g=S.createLinearGradient(x-90,y-60,x,y);g.addColorStop(0,'#f3ead700');g.addColorStop(1,'#f3ead7');S.globalAlpha=Math.sin(Math.min(j.p,1)*Math.PI);S.strokeStyle=g;S.lineWidth=2.5;S.lineCap='round';S.beginPath();S.moveTo(x-90,y-60);S.lineTo(x,y);S.stroke();if(j.p>=1)jatuh=null}}
 S.globalAlpha=1}};
const embers=()=>{{E.clearRect(0,0,ew,eh);sparks=sparks.filter(s=>s.l>0);for(const s of sparks){{s.l-=s.d;s.f+=.07;s.x+=s.vx+Math.sin(s.f)*.5;s.y+=s.vy;E.globalAlpha=Math.max(0,s.l);E.fillStyle=s.c;E.beginPath();E.arc(s.x,s.y,s.r*Math.max(0,s.l),0,7);E.fill()}}E.globalAlpha=1}};
size();addEventListener('resize',size);addEventListener('load',size);
if(!calm){{
 new IntersectionObserver(([e])=>seen=e.isIntersecting).observe(em);
 let prev=0;const loop=t=>{{requestAnimationFrame(loop);if(t-prev<15)return;prev=t;if(t>next){{jatuh={{x:rnd(0,W*.7),y:rnd(0,H*.35),p:0}};next=t+rnd(5000,10000)}}draw(t);if(seen){{if(Math.random()<.22)spark(1);embers()}}}};
 requestAnimationFrame(loop);
 const api=$('.fire');api.addEventListener('click',()=>{{spark(45,1.9);api.classList.add('besar');setTimeout(()=>api.classList.remove('besar'),260)}});
}}
}}
</script></body></html>'''
open('index.html','w',encoding='utf-8',newline='\n').write(html);print('index.html selesai dibuat')
