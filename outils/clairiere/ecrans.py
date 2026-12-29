# écrans et partie du style « Clairière » (2e envoi d'Astra) : remplace le bloc « Clairière : écrans » de jeu.html. Relançable.
import re
import os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(H,'..','..','jeu.html')
D={'cup':"M6 3h12v5a6 6 0 0 1-12 0zM6 5H2q0 6 5 6m11-6h4q0 6-5 6M12 14v6m-5 1h10",'bomb':"M10.4 21a7.5 7.5 0 1 1 .1 0M13 6l1.6-2.2 3.6 2.5L17 9M17 5q2-4 5-2M6 13q0-2 2-3",'fire':"M12 22c-5 0-8-3-8-8 0-3 2-6 4-8 0 4 1 5 2 5 3-3 3-7 2-9 5 3 8 7 8 12s-3 8-8 8ZM10 21q-2-3 2-7 4 4 2 7",
'boot':"M5 3h8v9l6 2q3 1 3 4v2H5v-9m-3-4h5m-6 4h5M5 17h16",'kick':"M3 4h7l2 8 7-2 2 5-14 5zM15 3l2 3m4-3-1 3",'hand':"M6 12V6a2 2 0 0 1 4 0v5-7a2 2 0 0 1 4 0v7-5a2 2 0 0 1 4 0v6-3a2 2 0 0 1 4 0v5q0 8-8 8h-2q-5 0-7-5l-3-5a2 2 0 0 1 3-2z",
'pad':"M10 3q2-1 4 0l3 1.5q3 0 4 4.5l1.5 8q-.4 5-4.5 2l-3-3H9l-3 3q-4.4 3-4.5-2L3 9q1-4.5 4-4.5zM5.5 10h5m-2.5-2.5v5M15.6 11h.1M18 8h.1",'target':"M12 22a10 10 0 1 1 .01 0M12 17a5 5 0 1 1 .01 0M12 12l8-8M17 7V3l4-2v3h2l-2 3Z",'flag':"M4 22V3q4-2 8 0t8 0v10q-4 2-8 0t-8 0",
'star':"M12 2l3.1 6.3 7 1-5.1 5 1.2 7L12 18l-6.2 3.3 1.2-7-5.1-5 7-1z",'chart':"M3 11h6v10H3zM9 5h6v16H9zM15 14h6v7h-6z",'lock':"M5 10h14v11H5zM8 10V7a4 4 0 0 1 8 0v3M12 15v2",'ok':"M4 12l5 5L20 6",'who':"M4 21v-2a5 5 0 0 1 5-5h6a5 5 0 0 1 5 5v2M12 10A4 4 0 1 1 12.01 10",
'spark':"M10 3C9 10 8 11 2 12c6 1 7 2 8 9 1-7 2-8 8-9-6-1-7-2-8-9ZM19 2v5m-2.5-2.5h5M19 17v4m-2-2h4",'back':"M21 12H3l8-8M3 12l8 8",'timer':"M9 2h6M12 2v3M5 7 3 5m16 2 2-2M12 22A8.5 8.5 0 1 1 12.01 22M12 9v5l3 2",'tower':"M7 21v-7l-3-3V4h4v3h2V4h4v3h2V4h4v7l-3 3v7M10 21v-3q2-3 4 0v3M4 21h16M7 13h10",
'wave':"M2 18q4-1 6-6T15 5q5 0 7 6-7-4-7 2 0 3 5 3M2 21h20",'gem':"M2 9l5-6h10l5 6-10 12zM2 9h20M9 4 7 9l5 12 5-12-2-5",'clock':"M12 22a10 10 0 1 1 .01 0M12 6v6l4 2",'card':"M2 5h20v14H2zM9 11a2 2 0 1 1 .1 0M6 16q3-6 6 0m3-6h4m-4 4h3",'smile':"M12 22a10 10 0 1 1 .01 0M7 13q5 8 10 0M8 8v1M16 8v1",
'burst':"M13 2 15 8 21 5 18 11 23 15 16 16 17 22 11 18 5 22 6 16 1 13 7 10 4 4 10 8Z",'shield':"M12 3l9 3v5c0 5-4 8-9 11-5-3-9-6-9-11V6zM10 9l5 3-5 3Z",'chev':"M9 5l7 7-7 7"}
def uri(svg): return 'url("data:image/svg+xml,'+svg.replace('"',"'").replace('#','%23').replace('<','%3C').replace('>','%3E')+'")'
V=''.join(f"--j-{k}:"+uri(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="{d}" fill="{"#000" if k=="star" else "none"}" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')+';' for k,d in D.items())
WOOD=uri('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 252 130" preserveAspectRatio="none"><path d="M11 17L23 3H228L242 15 236 71 248 102 218 124H29L4 105 14 67Z" fill="#33281c" stroke="#1e271e" stroke-width="5"/><path d="M12 10L22 1 229 2 242 11 235 62 245 96 219 115H29L6 99 15 66Z" fill="#825030" stroke="#f3bd62" stroke-width="3"/><path d="M20 56L232 57M34 91L64 92 44 97M179 19L208 15 222 17" stroke="#603820" stroke-width="3" fill="none"/><circle cx="29" cy="17" r="4" fill="#f3bd62"/><circle cx="224" cy="17" r="4" fill="#f3bd62"/></svg>')
def px(n): return f"calc({n} * var(--v))"
def fz(n,m=11): return f"max({m}px,calc({n} * var(--v)))"
S="body.clair :is(#profile,#custom,#end,#shop,#ranks)"
MASK="-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat"
CSS=r'''/* Clairière : écrans (2026-12-29, 2e envoi d'Astra) : profil, personnaliser, fin de partie, boutique, classement, puis la partie. Écrit par outils/clairiere/ecrans.py.
   --v : 1 px de la maquette de 1920 × 1080 ; sur téléphone debout, la largeur vaut 670 --v */
.emo{font-style:normal}body.clair .emo{display:none}
body:not(.clair) .clo{display:none!important}.clo[hidden]{display:none!important}
body.clair{@V@}
@S@{--v:max(.56px,min(100vw / 1920,100vh / 1080));padding:0;backdrop-filter:none;-webkit-backdrop-filter:none;background:linear-gradient(180deg,rgba(2,28,48,.72) 0%,rgba(3,40,56,.3) 16%,rgba(3,36,48,.16) 50%,rgba(3,28,42,.82) 100%),#0c2f33 url(assets/clairiere/fond.webp) 36% 50%/cover}
@S@>.box{position:relative;box-sizing:border-box;width:min(100%,[1920]);max-width:none;min-height:100%;margin:0 auto;align-self:flex-start;padding:0 [60] [44];row-gap:0;column-gap:0;background:none;border:0;box-shadow:none;border-radius:0;text-align:left;align-items:stretch}
@S@>.box::before{content:"";position:absolute;left:[62];top:[12];width:[166];aspect-ratio:900/544;background:url(assets/logo.webp) center/contain no-repeat;pointer-events:none}
@S@ h2{font-size:[60];line-height:1;letter-spacing:-.04em;color:#fff8e1;text-align:center;text-shadow:0 .07em 0 rgba(4,29,38,.75)}
@S@ .kicker{color:var(--gold);font-size:#19#;letter-spacing:.15em;text-align:center;margin:0}
/* bouton Retour, en haut à droite */
body.clair :is(#profile-close,#custom-close,#shop-close,#ranks-close,#ranks-me){display:inline-flex;align-items:center;justify-content:center;gap:[13];height:[64];padding:0 [20];border:max(1.5px,[2]) solid var(--edge);border-radius:[24];background:var(--panel);box-shadow:var(--dim);color:#fff8e1;font:900 @f26@/1 var(--font-body);text-shadow:none;letter-spacing:0;white-space:nowrap;transition:filter .12s,transform .12s}
body.clair :is(#profile-close,#custom-close,#shop-close,#ranks-close,#ranks-me):hover{filter:brightness(1.18);transform:translateY(-2px)}
body.clair :is(#profile-close,#custom-close,#shop-close,#ranks-close,#ranks-me)::before{content:"";width:1.1em;height:1.1em;background:var(--mint);--i:var(--j-back);@M@}
body.clair #ranks-me::before{--i:var(--j-who)}
body.clair :is(#profile-close,#custom-close,#shop-close) {position:absolute;right:[60];top:[28]}
body.clair :is(#profile,#custom,#shop,#ranks,#end) kbd{background:rgba(9,33,47,.8);border:1px solid rgba(189,255,244,.28);color:#d5eaec;font-size:#17#;text-shadow:none}
/* panneaux */
body.clair .profbox .prof-id,body.clair .prof-body section,body.clair .custombox::after,body.clair #cos-hint,body.clair #cos-stats,body.clair #end-rows,body.clair #ranks-main,body.clair #ranks-stats{border:max(1.5px,[2]) solid var(--edge);border-radius:[28];background:var(--panel);box-shadow:var(--dim)}
/* ---------- profil ---------- */
body.clair #profile>.profbox{display:grid;grid-template-columns:[557] minmax(0,1fr);column-gap:[26];grid-template-rows:[126] minmax([257],auto) [22] minmax([160],auto) [28] minmax([128],auto) [22] minmax([290],auto)}
body.clair .profbox .row,body.clair .prof-body{display:contents}
body.clair .prof-head{grid-area:2/1;display:grid;grid-template-columns:[216] minmax(0,1fr);gap:[26];align-items:end;position:static;min-height:[257]}
body.clair #profile #prof-kicker{position:absolute;left:0;right:0;top:[34];font:900 [60]/1 var(--font-display);letter-spacing:-.04em;text-transform:none;color:#fff8e1;text-shadow:0 .07em 0 rgba(4,29,38,.75);pointer-events:none}
body.clair #prof-portrait{display:none}body.clair #profile.lk #prof-portrait{display:block;width:[210];height:[210]}body.clair #profile.lk #prof-hero{display:none}
body.clair #prof-hero{align-self:end;width:[250];height:[292];margin:[-40] [-17] [-10];display:block}
body.clair .prof-id{min-width:0;display:grid;grid-template-columns:minmax(0,1fr) auto;align-content:center;gap:[8] [10];padding:[20] [24]}
body.clair #profile .prof-id h2{font-size:[52];text-align:left;text-shadow:none;line-height:1.05;overflow-wrap:normal;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
body.clair #prof-star{grid-area:1/2;align-self:center;padding:.34em .6em;border-radius:.55em;background:linear-gradient(#ffdf7c,#ffb93f);color:#4a2b05;font:900 @f24@/1 var(--font-body)}
body.clair .prof-id>p,body.clair .prof-fr{grid-column:1/-1}body.clair .prof-title{font-size:#20#}
body.clair .prof-acc{display:flex;justify-content:space-between;align-items:baseline;gap:6px;margin:0;white-space:nowrap;font:800 @f22.5@/1.2 var(--font-body)}body.clair .prof-acc b{font-size:1.14em;font-weight:900}
body.clair .prof-rank{padding-top:[10];border-top:1px solid rgba(189,255,244,.2);font:800 @f22@/1.2 var(--font-body);color:#bfdbdf}body.clair .prof-rank small{display:none}body.clair .prof-rank canvas{width:[40];height:[40]}
body.clair .prof-fr{justify-self:start;margin:0;padding:[9] [16];border-radius:[13];font:900 @f19@/1 var(--font-body);border-width:max(1.5px,[2]);border-color:rgba(111,242,208,.45);background:rgba(20,80,90,.75);color:#a6f3dd}body.clair .prof-rank.no canvas{display:none}body.clair .prof-rank.no::before{content:"";width:1.2em;height:1.2em;background:var(--mint);--i:var(--j-cup);@M@}
body.clair #prof-status{grid-area:2/2/5/3;align-self:center;justify-self:center;font-size:#26#;color:#fff8e1}body.clair #prof-status:empty{display:none}
body.clair .prof-body section{min-width:0;padding:[22] [26] [24];display:flex;flex-direction:column;box-sizing:border-box}
body.clair .s-prof-chars{grid-area:4/1/7/2}body.clair .s-prof-cos{grid-area:8/1}body.clair .s-prof-stats{grid-area:2/2/5/3}body.clair .s-prof-ach{grid-area:6/2/9/3}
body.clair .prof-body section{align-self:stretch}
body.clair .prof-body h3{display:flex;align-items:center;gap:[14];margin:0 0 [14];font:900 [34]/1.05 var(--font-display);letter-spacing:-.03em;text-transform:none;color:#fff8e1}
body.clair .prof-body h3::before{content:"";flex:none;width:.98em;height:.98em;background:var(--mint);@M@}
.s-prof-stats h3{--i:var(--j-chart)}.s-prof-chars h3{--i:var(--j-who)}.s-prof-cos h3{--i:var(--j-spark)}.s-prof-ach h3{--i:var(--j-cup)}
body.clair .prof-tabs{display:grid;grid-auto-flow:column;grid-auto-columns:auto;gap:[14];margin:0 0 [18]}
body.clair :is(.prof-tabs,.cos-tabs,#ranks-tabs,.rs-modes) button{height:[62];padding:0 [16];display:flex;align-items:center;justify-content:center;gap:.45em;border:max(1.5px,[2]) solid rgba(211,255,246,.13);border-radius:[18];background:rgba(5,24,41,.72);color:#d5eaec;font:900 @f26@/1 var(--font-body);opacity:1;white-space:nowrap;transition:filter .12s}
body.clair :is(.prof-tabs,.cos-tabs,#ranks-tabs,.rs-modes) button:hover{filter:brightness(1.3)}
body.clair :is(.prof-tabs,.cos-tabs,#ranks-tabs,.rs-modes) button[aria-selected=true]{border-color:#c8ffe5;color:#032f36;background:linear-gradient(#91f5d1,#44d7c1);box-shadow:0 3px 0 #248a83}
body.clair .prof-stats .prof-stats,body.clair section>.prof-stats{flex:1;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:1fr;gap:[12]}
body.clair .prof-stats[data-m=rk]{grid-template-columns:repeat(5,minmax(0,1fr))}body.clair .prof-stats[data-m=norm]{grid-template-columns:repeat(3,minmax(0,1fr))}
body.clair .prof-stats div{display:flex;flex-wrap:wrap;align-items:center;align-content:center;justify-content:center;gap:[5] [12];padding:[8];border-radius:[18];border:max(1px,[1.6]) solid rgba(182,235,226,.2);background:linear-gradient(160deg,rgba(38,97,112,.75),rgba(18,62,80,.8));--i:var(--j-star);--ic:var(--mint)}
body.clair .prof-stats div::before{content:"";width:[34];height:[34];background:var(--ic);@M@}
body.clair .prof-stats b{font:900 [46]/1 var(--font-display);letter-spacing:-.03em;color:#fff8e1}
body.clair .prof-stats span{flex:0 0 100%;text-align:center;font:800 @f21@/1.15 var(--font-body);opacity:1;color:#bfdbdf}
body.clair .prof-stats :is([data-s=g],[data-s=ng],[data-s=bg],[data-s="@g"]){--i:var(--j-pad)}
body.clair .prof-stats :is([data-s=w],[data-s=nw],[data-s=bw],[data-s="@w"],[data-s="@peak"]){--i:var(--j-cup);--ic:var(--gold)}body.clair .prof-stats :is([data-s=w],[data-s=nw],[data-s=bw]) b{color:var(--gold)}
body.clair .prof-stats :is([data-s=k],[data-s=nk],[data-s=bk],[data-s=rk],[data-s=ct]){--i:var(--j-target);--ic:#8cc4ff}
body.clair .prof-stats :is([data-s=mk],[data-s="@streak"],[data-s="@bstreak"]){--i:var(--j-fire);--ic:#ff9b55}body.clair .prof-stats [data-s=b]{--i:var(--j-bomb);--ic:#ffb27a}
body.clair .prof-stats [data-s=kc]{--i:var(--j-kick);--ic:#9ad0ff}body.clair .prof-stats [data-s=t]{--i:var(--j-hand);--ic:#c3a6ff}body.clair .prof-stats [data-s=cp]{--i:var(--j-flag)}
body.clair .prof-stats :is([data-s="@place"],[data-s=bt],[data-s="@l10"],[data-s="%"],[data-s="@pct"]){--i:var(--j-chart)}body.clair .prof-stats [data-s="@elo"]{--ic:var(--gold)}body.clair .prof-stats [data-s=fl]{--i:var(--j-shield)}body.clair .prof-stats :is([data-s=ch],[data-s=o]){--i:var(--j-gem);--ic:#c3a6ff}
body.clair .prof-stats .prof-note{align-self:center;text-align:center;font-size:#18#;color:#a9cdd0;opacity:1}
body.clair .prof-stats:has(.prof-note){grid-auto-rows:auto;align-content:space-evenly}
body.clair .prof-chars{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:minmax([100],[106]);align-content:start;gap:[10]}
body.clair .prof-chars div{--tc:#9fc6c8;min-width:0;min-height:[100];display:grid;grid-template-columns:[56] minmax(0,1fr);gap:[7];align-items:center;padding:[6] [8] [6] [6];border-radius:[16];border:max(1.5px,[2]) solid var(--tc);background:linear-gradient(160deg,rgba(38,97,112,.7),rgba(14,50,68,.85));font:900 max(10.5px,[18.5])/1.1 var(--font-body);letter-spacing:-.02em;color:#fff8e1}
body.clair .prof-chars div:nth-child(n+7){display:none}body.clair .prof-chars canvas{width:[62];height:[70]}
body.clair .prof-chars div.fav{border-color:var(--gold);background:linear-gradient(#665234,#463721)}
body.clair .prof-chars span{min-width:0}body.clair .prof-chars small{font-size:.86em;margin-top:.15em;opacity:1;color:#cfe3e4}body.clair .prof-chars .fav small{color:var(--gold)}
body.clair .prof-chars u{display:block;height:[7];margin-top:[6];border-radius:9px;background:linear-gradient(90deg,var(--tc) var(--p),rgba(3,24,38,.75) 0)}
body.clair #profile>.profbox{padding-bottom:[26]}body.clair .prof-body .s-prof-cos{padding:[17] [24] [14]}body.clair .prof-body .s-prof-cos h3{margin-bottom:[6]}body.clair .prof-cos{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:[7] [6];align-items:end}
body.clair .prof-cos figure{grid-column:span 3;gap:[4];font:800 max(10px,[16])/1.1 var(--font-body);letter-spacing:-.02em;text-align:center}body.clair .prof-cos figure:nth-child(3){grid-column:span 6}
body.clair .prof-cos canvas.sq{width:[80];height:[80]}body.clair .prof-cos figure:nth-child(n+4) canvas.sq{width:[56];height:[56]}body.clair .prof-cos canvas.card{width:100%;height:auto;aspect-ratio:570/168}
body.clair .s-prof-ach{display:flex;flex-flow:row wrap!important;align-items:center;align-content:flex-start;column-gap:[30]}body.clair .s-prof-ach h3{margin:0}body.clair .s-prof-ach .prof-ach{flex:0 0 100%;margin-top:[16]}
body.clair .ach-bar{flex:1;height:[15];min-width:[120];border-radius:99px;background:linear-gradient(90deg,var(--gold) var(--p),rgba(4,24,40,.8) 0)}
body.clair .ach-nav{display:flex;gap:[7]}body.clair .ach-nav button{width:[54];height:[50];border-radius:[14];border:max(1.5px,[2]) solid rgba(211,255,246,.2);background:rgba(5,24,41,.72);color:#d5eaec;font:900 @f22@/1 var(--font-body);cursor:pointer}body.clair .ach-nav button[aria-current=true]{border-color:#c8ffe5;color:#032f36;background:linear-gradient(#91f5d1,#44d7c1)}
body.clair .prof-ach{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:[100];gap:[11] [13]}
body.clair .prof-ach div{position:relative;min-width:0;padding:[12] [18] [10] [60];border-radius:[17];border:max(1px,[1.6]) solid rgba(182,235,226,.2);background:rgba(7,36,54,.75);font:700 @f18@/1.2 var(--font-body);color:#bfdbdf;overflow:hidden}body.clair .prof-ach div[hidden]{display:none}
body.clair .prof-ach div::before{content:"";position:absolute;left:[18];top:50%;width:[26];height:[26];transform:translateY(-50%);background:#7fa5ac;--i:var(--j-lock);@M@}
body.clair .prof-ach div.done{border-color:rgba(255,219,103,.6);background:linear-gradient(160deg,rgba(32,92,100,.85),rgba(16,58,74,.85))}
body.clair .prof-ach div.done::before{left:[12];width:[36];height:[36];border-radius:99px;-webkit-mask:none;mask:none;background:var(--gold) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-6 -6 36 36'%3E%3Cpath d='M4 12l5 5L20 6' fill='none' stroke='%23183430' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain}
body.clair .prof-ach b{font:900 @f21.5@/1.15 var(--font-body);color:#fff8e1;padding-right:3.4em}body.clair .prof-ach div.done b{padding:0;color:var(--gold)}
body.clair .prof-ach s{position:absolute;right:[16];top:[14];text-decoration:none;font-weight:900;font-size:.94em;color:var(--mint)}
body.clair .prof-ach i{position:absolute;left:[60];right:[18];bottom:[11];height:[6];margin:0}body.clair .prof-ach i u{background:var(--mint)}
.prof-ach s{text-decoration:none}
/* ---------- personnaliser ---------- */
body.clair #custom>.custombox{display:grid;grid-template-columns:[480] minmax(0,1fr);column-gap:[36];height:max(100%,[1000]);grid-template-rows:[134] auto [28] auto minmax(0,1fr) auto minmax(0,auto) [24]}
body.clair .custombox .row{display:contents}body.clair .custombox>.kicker{position:absolute;left:0;right:0;top:[20]}body.clair .custombox>h2{position:absolute;left:0;right:0;top:[48];pointer-events:none}
body.clair #cos-stats{grid-area:2/1/3/3;max-width:none;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;padding:[14] 0;color:#fff8e1;opacity:1;font:800 @f25@/1.2 var(--font-body)}body.clair #cos-stats span{display:flex;align-items:center;justify-content:center;gap:.4em}body.clair #cos-stats span+span{border-left:1px solid rgba(189,255,244,.2)}
body.clair #cos-stats b{font-size:1.25em;font-weight:900;color:var(--gold)}body.clair #cos-stats span::before{content:"";width:1.25em;height:1.25em;background:var(--mint);--i:var(--j-pad);@M@}
body.clair #cos-stats span:nth-child(2)::before{--i:var(--j-bomb)}body.clair #cos-stats span:nth-child(3)::before{--i:var(--j-cup)}body.clair #cos-stats span:nth-child(4)::before{--i:var(--j-spark)}
body.clair .custombox::after{content:"";grid-area:4/2/9/3;z-index:0}body.clair .custombox>*{z-index:1}
body.clair .cos-tabs{grid-area:4/2;display:flex;flex-wrap:nowrap;gap:[10];margin:[22] [24] [18]}body.clair .cos-tabs button{flex:1 1 auto;padding:0 [12]}
body.clair .cos-tabs button::before,body.clair #ranks-tabs button::before{content:"";flex:none;width:1.1em;height:1.1em;background:var(--mint);@M@}body.clair .cos-tabs button[aria-selected=true]::before,body.clair #ranks-tabs button[aria-selected=true]::before{background:#032f36}
.cos-tabs [data-k=b]{--i:var(--j-bomb)}.cos-tabs [data-k=f]{--i:var(--j-fire)}.cos-tabs [data-k=e]{--i:var(--j-smile)}.cos-tabs [data-k=c]{--i:var(--j-card)}.cos-tabs [data-k=t]{--i:var(--j-cup)}.cos-tabs [data-k=m]{--i:var(--j-burst)}
body.clair #cos-hint{grid-area:5/1/9/2;align-self:end;box-sizing:border-box;width:100%;max-width:none;min-height:0;padding:[20] [28];text-align:center;font:700 @f22@/1.4 var(--font-body);color:#d8eaea}
body.clair #cos-prev{grid-area:4/1/9/2;align-self:start;margin-top:[26];display:flex;flex-direction:column;align-items:center;gap:[16];position:relative}
body.clair #cos-prev::before{content:"";position:absolute;left:50%;top:[322];width:[300];height:[54];transform:translateX(-50%);border-radius:50%;border:max(2px,[4]) solid #ffe9a0;background:radial-gradient(rgba(255,226,130,.4),transparent 70%);box-shadow:0 0 [22] rgba(255,219,103,.7),inset 0 0 [18] rgba(255,219,103,.5)}
body.clair #cos-big{width:[350];height:[350];position:relative;filter:drop-shadow(0 0 [28] rgba(255,226,140,.5))}
body.clair #cos-prev b{margin-top:[14];min-width:[330];box-sizing:border-box;padding:[14] [26];border-radius:[18];background:rgba(6,36,52,.92);text-align:center;font:900 [34]/1.1 var(--font-display);letter-spacing:-.03em;color:#fff8e1}
body.clair #cos-card{grid-area:4/1/9/2;align-self:start;width:100%;margin:[150] 0 0}
body.clair .cos-grid{grid-area:5/2;grid-template-columns:repeat(6,minmax(0,1fr));grid-auto-rows:[205];align-content:start;gap:[13];width:auto;margin:0 [24] [6];overflow-y:auto;scrollbar-width:thin;scrollbar-color:#70d3c1 transparent}
body.clair .cos-tile{justify-content:center;gap:[9];padding:[8] [6];border-radius:[20];border:max(1.5px,[2]) solid rgba(182,235,226,.2);background:linear-gradient(160deg,rgba(38,97,112,.75),rgba(16,56,74,.85));color:#fff8e1;font:900 @f21.5@/1.15 var(--font-body);transition:filter .12s}body.clair .cos-tile:hover{filter:brightness(1.18)}
body.clair .cos-tile span{white-space:normal;text-align:center}body.clair .cos-tile canvas{width:[124];height:[124]}body.clair .cos-tile[aria-checked=true]{border-color:var(--gold);border-width:max(2px,[3]);background:linear-gradient(160deg,rgba(38,97,112,.75),rgba(16,56,74,.85))}
body.clair .cos-tile[aria-checked=true]:not(:has(.slot))::after{content:"";position:absolute;right:[8];top:[8];width:[32];height:[32];border-radius:99px;background:var(--gold) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-6 -6 36 36'%3E%3Cpath d='M4 12l5 5L20 6' fill='none' stroke='%23183430' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain}
body.clair .cos-tile .slot{top:[8];right:[8];min-width:[32];padding:[7] 0;box-sizing:border-box;text-align:center;font-weight:900;font-size:#18#}
body.clair .cos-tile.locked{opacity:1;background:rgba(6,30,46,.7);border-color:rgba(182,235,226,.12);color:#9dbcc2}body.clair .cos-tile.locked canvas{display:none}body.clair .cos-tile.locked::before{content:"";width:[34];height:[34];background:#7fa5ac;--i:var(--j-lock);@M@}body.clair .cos-tile.locked span{font-size:.86em;line-height:1.25}
body.clair .cos-how{width:92%;height:[124];background:rgba(255,219,103,.12);font-size:#17#}
body.clair .cos-grid.cards{grid-template-columns:repeat(6,minmax(0,1fr));grid-auto-rows:[106]}body.clair .cos-grid.cards .cos-tile canvas{width:92%;height:auto;aspect-ratio:300/88}body.clair .cos-grid.cards .cos-tile{font-size:#17.5#;gap:[6]}body.clair .cos-grid.cards .cos-how{height:[50];width:94%;font-size:max(9px,[13])}
body.clair .cos-grid.mega .cos-tile canvas{width:[140];height:[140];border-radius:[16]}
body.clair #cos-phr-lbl{grid-area:6/2;max-width:none;text-align:center;color:var(--gold);font:900 @f24@/1 var(--font-body);margin:[12] 0 [10]}
body.clair #cos-phr{grid-area:7/2;max-width:none;align-content:start;gap:[10] [12];margin:0 [24];overflow-y:auto;scrollbar-width:thin;scrollbar-color:#70d3c1 transparent}body.clair #custom[data-k=t] #cos-phr{grid-area:5/2/8/3;gap:[13]}
body.clair #custom[data-k=c]>.custombox{grid-template-rows:[134] auto [28] auto minmax(0,auto) auto minmax([200],1fr) [24]}
body.clair .cos-phr button{padding:[9] [18];border-radius:[13];border:max(1.5px,[2]) solid rgba(182,235,226,.35);background:rgba(20,66,84,.85);color:#fff8e1;font:800 @f20@/1.15 var(--font-body)}body.clair .cos-phr button:hover{filter:brightness(1.2)}
body.clair .cos-phr button[aria-checked=true]{border-color:var(--gold);box-shadow:0 0 0 1px var(--gold)}body.clair .cos-phr button.locked{opacity:1;color:#9dbcc2;background:rgba(6,30,46,.6);border-color:rgba(182,235,226,.16)}
/* ---------- fin de partie ---------- */
body.clair #end#end>.box{display:grid;grid-template-columns:minmax(0,.86fr) minmax(0,1fr);column-gap:[50];grid-template-rows:auto auto auto auto auto auto auto auto auto auto auto auto;align-content:space-between;padding-top:[24];padding-bottom:[40]}
body.clair #end-kicker{grid-area:1/1/2/3;font:900 @f28@/1 var(--font-body);display:flex;align-items:center;justify-content:center;gap:[30]}body.clair #end-kicker::before,body.clair #end-kicker::after{content:"";width:.95em;height:.95em;background:var(--gold);--i:var(--j-star);@M@}
body.clair #end#end h2{grid-area:2/1/3/3;margin:[12] [200] [22];font-size:[72];color:#fff8e1!important;text-wrap:balance}
body.clair #end-hero{grid-area:3/1/8/2;display:block;width:100%;height:100%;min-height:[400];max-height:[560];align-self:center}
body.clair #end-score{display:none}
body.clair #end-rows{grid-area:3/2;list-style:none;margin:0 [30] 0 0;padding:[16];display:flex;flex-direction:column;gap:[2]}
body.clair #end-rows li{display:flex;align-items:center;gap:[18];min-height:[84];padding:0 [28];border-radius:[18];font:900 [35]/1.1 var(--font-body);color:#fff8e1;font-variant-numeric:tabular-nums}
body.clair #end-rows li+li:not(.top){box-shadow:0 -1px 0 rgba(189,255,244,.16)}body.clair #end-rows li.top+li:not(.top){box-shadow:none}
body.clair #end-rows i{flex:none;width:[96];font-style:normal;color:#8fb6bd;font-size:.88em}body.clair #end-rows canvas{flex:none;width:[70];height:[70];border-radius:50%;box-sizing:border-box;border:max(2px,[3]) solid var(--pc);background:#0b2c3e}
body.clair #end-rows canvas+canvas{margin-left:[-34]}
body.clair #end-rows b{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:900}body.clair #end-rows span{font-size:.94em;white-space:nowrap}
body.clair #end-rows li.top{background:linear-gradient(154deg,#ffe08a,#f8b84c 60%,#f2a93c);color:#1d2c2f;box-shadow:0 [4] 0 #a56a1c}body.clair #end-rows li.top i{color:#1d2c2f}body.clair #end-rows li.top canvas{border-color:#15384a}
body.clair #end-rows li.top b::after{content:"";display:inline-block;width:.95em;height:.95em;margin-left:.6em;vertical-align:-.1em;background:#1d2c2f;--i:var(--j-cup);@M@}body.clair #end-rows li.me:not(.top){background:rgba(111,242,208,.13)}
body.clair #end.many #end-rows li{min-height:[41];font-size:[23];padding:0 [22];border-radius:[13]}body.clair #end.many #end-rows canvas{width:[36];height:[36]}body.clair #end.many #end-rows{padding:[10] [12];gap:0}
body.clair #end :is(#end-xp,#end-fr)[hidden]{display:none}body.clair #end-elo{grid-area:4/2;margin:[14] 0 0;min-height:0;text-align:center;font-size:#26#}body.clair #end-elo:empty,body.clair #end-note:empty{display:none}
body.clair #end-note{grid-area:5/2;margin:[10] [30] 0 0!important;max-width:none;text-align:center;font-size:#21#;color:#cfe3e4;text-shadow:0 1px 3px #04222f}
body.clair #end-fr{grid-area:6/2;margin:[14] [30] 0 0}
body.clair #end-xp{grid-area:7/2;align-self:start;width:auto;margin:[16] [30] 0 0;padding:[14] [24];border-radius:[20];border:max(1.5px,[2]) solid var(--edge);background:rgba(9,42,58,.88);font-size:#20#}body.clair #end-xp :is(.lv,.sub){color:#cfe3e4;font-size:#20#}body.clair #end-xp .gain{margin:0;grid-column:1/-1;font:900 @f25@/1 var(--font-body);color:var(--gold)}body.clair #end-xp .lv b{font-size:1.15em}body.clair #end-xp .bar{height:[14]}
body.clair #end>.box::after{content:"";grid-area:8/1/12/3;margin-top:[24];border:max(1.5px,[2]) solid var(--edge);border-radius:[26];background:var(--panel);box-shadow:var(--dim)}body.clair #end>.box>*{z-index:1}
body.clair .end-pick-lb{grid-area:9/1/10/3;margin:[42] 0 [10];text-align:center;color:#fff8e1;font:900 @f21@/1 var(--font-body)}
body.clair #end-charpick{grid-area:10/1/11/3;width:auto;margin:0 [22] [18];grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:[14]}
body.clair #end-charpick button{padding:[8] [4] [10];gap:[4];border-radius:[17];border:max(1.5px,[2.5]) solid rgba(182,235,226,.3);background:radial-gradient(ellipse at 50% 35%,#29566a,#113345 74%);color:#fff8e1;font:900 @f20@/1.1 var(--font-body)}body.clair #end-charpick canvas{width:[104];height:[108]}
body.clair #end-charpick button[aria-checked=true]{border-color:var(--gold);background:radial-gradient(ellipse at 50% 30%,#866543,#473222 84%)}body.clair #end-charpick .coll-btn{color:#fff8e1;border-color:rgba(182,235,226,.3)}body.clair #end-charpick .coll-btn span{font-size:#18#}body.clair #end-charpick .coll-btn i{color:var(--gold);grid-template-columns:repeat(2,[20]);gap:[5]}body.clair #end-charpick .coll-btn i b{width:[20];height:[20]}
body.clair #end-charpick button.locked{opacity:.75}
body.clair #end .pick-hint{grid-area:11/1/12/3;margin:0 0 [14];text-align:center}
body.clair #end .row{grid-area:12/1/13/3;margin-top:[24];gap:[44];align-items:center;flex-wrap:wrap}
body.clair #end .cta{order:2;min-width:[560];height:[100];justify-content:center;padding:0 [30];border:max(2px,[4]) solid #ffe292;border-radius:[27];font:900 [48]/1 var(--font-display);letter-spacing:-.03em;box-shadow:0 [7] 0 #ad4616,0 16px 22px rgba(3,30,42,.46),inset 0 3px 0 rgba(255,244,177,.5)}body.clair #end .cta kbd{background:rgba(120,42,6,.45);border-color:rgba(255,226,146,.5);color:#fff3cf}
body.clair #end .ghost:not(.tiny){order:3;min-width:[360];height:[90];justify-content:center;border:max(1.5px,[2.5]) solid var(--edge);border-radius:[24];background:var(--panel);box-shadow:var(--dim);font:900 @f30@/1 var(--font-body)}body.clair #end #replay-btn{order:1}body.clair #end .ghost:hover{filter:brightness(1.18)}
/* ---------- boutique ---------- */
body.clair .shopbox{display:flex;min-height:100%}
body.clair #shop#shop .kicker{margin-top:[24]}body.clair .box.shopbox h2{font-size:[60];margin-top:[8]}
body.clair .shop-sub{align-self:center;display:flex;align-items:center;gap:[14];margin:[18] 0 [22];padding:[10] [28];border:max(1.5px,[2]) solid var(--edge);border-radius:[24];background:var(--panel);box-shadow:var(--dim);color:#fff8e1;font:800 @f25@/1.2 var(--font-body)}body.clair .shop-balance{display:flex;align-items:center;gap:.4em}body.clair .shop-balance b{font-size:1.25em;font-weight:900;color:var(--gold);margin:0}body.clair .shop-balance .coin{width:1.35em;height:1.35em}
body.clair #shop-time::before{content:"";display:inline-block;width:1.1em;height:1.1em;margin-right:.45em;vertical-align:-.18em;background:var(--mint);--i:var(--j-clock);@M@}
body.clair .shop-grid{flex:1;gap:[24];grid-auto-rows:minmax([322],1fr)}
body.clair .shop-card{justify-content:space-between;gap:0;padding:[16] [20] [22];overflow:hidden;border-radius:[26];border:max(1.5px,[3]) solid color-mix(in srgb,var(--tc) 78%,#fff);background:radial-gradient(ellipse 60% 70% at 50% 45%,color-mix(in srgb,var(--tc) 42%,transparent),transparent 75%),repeating-conic-gradient(from 4deg at 50% 46%,color-mix(in srgb,var(--tc) 13%,transparent) 0 7deg,transparent 7deg 15deg),linear-gradient(color-mix(in srgb,var(--tc) 24%,#0c2c44),#0a2438);box-shadow:0 [5] 0 rgba(3,28,42,.7),0 9px 16px rgba(9,35,42,.3)}
body.clair .shop-card .tier{display:flex;align-items:center;gap:[16];font:900 @f23@/1 var(--font-body);color:color-mix(in srgb,var(--tc) 60%,#fff)}body.clair .shop-card .tier::before,body.clair .shop-card .tier::after{content:"";width:1em;height:1em;background:currentColor;--i:var(--j-gem);@M@}
body.clair .shop-card canvas{flex:none;width:[200];height:[200];margin:[-8] 0 [-12]}body.clair .shop-card h3{font:900 [38]/1 var(--font-display);letter-spacing:-.03em;color:#fff8e1;text-shadow:0 .08em 0 rgba(4,29,38,.8);margin-bottom:[12]}
body.clair .shop-card .buy{min-width:[300];height:[60];padding:0 [20];border:max(1.5px,[2]) solid #ffe9a8;border-radius:[18];background:linear-gradient(#ffe08a,#f7b544);box-shadow:0 [4] 0 #a56a1c;color:#22302f;font:900 @f28@/1 var(--font-body)}body.clair .shop-card .buy .coin{width:1.05em;height:1.05em}body.clair .shop-card .buy:hover{filter:brightness(1.07)}
body.clair .shop-card .buy.poor{background:rgba(14,44,62,.92);border-color:rgba(182,235,226,.3);box-shadow:0 [4] 0 #04192a;color:#b7ced2}body.clair .shop-card .buy.sure{background:linear-gradient(#ffb14a,#fa6121);border-color:#ffe292;color:#fff;box-shadow:0 [4] 0 #ad4616}body.clair .shop-card .buy.own{background:rgba(20,80,82,.92);border-color:var(--mint);box-shadow:0 [4] 0 #04192a;color:var(--mint)}
body.clair .shop-msg{max-width:none;margin:[10] 0 0;text-align:center;font-size:#22#;color:#fff8e1;text-shadow:0 1px 3px #04222f}body.clair .shop-msg:empty{min-height:0;margin:0}
body.clair .shop-earn{align-self:center;max-width:[1100];margin:[14] 0 0;padding:0 [28];border:max(1.5px,[2]) solid var(--edge);border-radius:[22];background:var(--panel);box-shadow:var(--dim);color:#d8eaea;font:700 @f20@/1.4 var(--font-body)}body.clair .shop-earn summary{padding:[17] [10];list-style:none;font:900 @f23@/1 var(--font-body);color:#fff8e1}body.clair .shop-earn summary::-webkit-details-marker{display:none}
body.clair .shop-earn summary::before{content:"";display:inline-block;width:.9em;height:.9em;margin-right:.7em;vertical-align:-.1em;background:var(--mint);--i:var(--j-chev);@M@}body.clair .shop-earn[open] summary::before{transform:rotate(90deg)}
body.clair .shopbox>.row{display:contents}
/* ---------- classement ---------- */
body.clair .ranksbox{display:flex;height:100%;min-height:[1000]}
body.clair #ranks#ranks .kicker{margin-top:[24]}body.clair .ranksbox h2{margin-top:[8]}
body.clair .ranksbox .row{position:absolute;right:[60];top:[28];margin:0!important;gap:[20];flex-wrap:nowrap}
body.clair #ranks-stats-btn{position:absolute;right:0;top:[150];height:[50];padding:0 [20];border:max(1.5px,[2]) solid var(--edge);border-radius:[16];background:var(--panel);font:900 @f20@/1 var(--font-body);white-space:nowrap;z-index:2}
body.clair #ranks-tabs{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:[17];margin:[26] 0 [20]}body.clair #ranks-tabs button{height:[72];background:var(--panel);border-color:var(--edge);box-shadow:var(--dim)}body.clair #ranks-tabs button[aria-selected=true]{background:linear-gradient(#91f5d1,#44d7c1)}
#ranks-tabs button{--i:var(--j-timer)}#ranks-tabs [data-rk=elo]{--i:var(--j-cup)}#ranks-tabs [data-rk=sv]{--i:var(--j-wave)}#ranks-tabs [data-rk=tw]{--i:var(--j-tower)}
body.clair #ranks-status{max-width:none;text-align:center;font-size:#23#;color:#fff8e1;margin:0 0 [8]}body.clair #ranks-status:empty{display:none}
body.clair #ranks-main,body.clair #ranks-stats{flex:1 1 0;min-height:0;overflow:auto;padding:[8] [8] [12];scrollbar-width:thin;scrollbar-color:#70d3c1 transparent}body.clair #ranks-main[hidden],body.clair #ranks-stats[hidden]{display:none}
body.clair .ranktable{margin:0;border-collapse:separate;border-spacing:0}body.clair .ranktable th{padding:[13] [14];font:900 @f20@/1 var(--font-body);color:#a9cdd0;position:sticky;top:[-8];background:#133f52;z-index:1}
body.clair .ranktable td{height:[60];padding:0 [14];border-bottom:1px solid rgba(189,255,244,.13);font:800 @f25@/1 var(--font-body);color:#fff8e1}body.clair .ranktable td:nth-child(2){font-weight:900}body.clair .ranktable td:nth-child(3){font:900 @f26@/1 var(--font-body);color:var(--gold)}
body.clair .ranktable :is(th,td):first-child{text-align:center;width:[150];color:#a9cdd0}body.clair .ranktable .rk-name{background:none;box-shadow:none;animation:none;font-weight:900;font-size:.94em}body.clair .ranktable .rk-name::before,body.clair .ranktable .rk-name::after{content:none}
body.clair .ranktable .rk-ico{width:[58];height:[58];margin:0}body.clair #ranks-body tr:hover td{background:rgba(111,242,208,.08)}
body.clair .ranktable tr.me td{background:#5f5537;border-block:max(1.5px,[2]) solid var(--gold)}body.clair .ranktable tr.me td:first-child{border-left:max(1.5px,[2]) solid var(--gold);border-radius:[14] 0 0 [14]}body.clair .ranktable tr.me td:last-child{border-right:max(1.5px,[2]) solid var(--gold);border-radius:0 [14] [14] 0}
body.clair #ranks-body tr:nth-child(-n+3):not(.gap) td:first-child{color:#2a2a22;font-weight:900;background-repeat:no-repeat;background-position:center;background-size:[50] [50];background-image:radial-gradient(circle,#ffe08a 0 40%,#d8962c 66%,transparent 69%)}body.clair #ranks-body tr:nth-child(2):not(.gap) td:first-child{background-image:radial-gradient(circle,#eef6fb 0 40%,#9fb4c4 66%,transparent 69%)}body.clair #ranks-body tr:nth-child(3):not(.gap) td:first-child{background-image:radial-gradient(circle,#f2b27c 0 40%,#b0662e 66%,transparent 69%)}
body.clair .ranktable td.fr{width:[170];text-align:center}body.clair .ranktable td.fr button{padding:0 [18];height:[42];border:max(1.5px,[2]) solid rgba(111,242,208,.4);border-radius:[13];background:rgba(20,80,90,.75);color:#a6f3dd;font:900 @f19@/1 var(--font-body);box-shadow:0 2px 0 #04192a}
body.clair #ranks-stats{padding:[20] [28]}
/* ---------- partie : cartes en bandeau, panneau de bois, boutons ronds (ordinateur) ---------- */
body.clair.hudside .pcard:not([hidden]){--q:var(--k);background:none;border:0;box-shadow:none;padding:0;border-radius:0;gap:0;grid-template:"p n" auto "p t" auto "p i" 1fr "s s" auto/auto minmax(0,1fr)!important;align-content:start;text-align:left;isolation:isolate}
body.clair.hudside :is(#card3,#card1){align-content:end}
body.clair.hudside .pcard::before{content:"";grid-area:1/1/4/3;align-self:stretch;z-index:-1;margin:calc(4px * var(--k)) 0 calc(2px * var(--k)) calc(48px * var(--k));background:linear-gradient(#9e955c,#9e955c) calc(34px * var(--k)) calc(5px * var(--k))/78% max(1px,calc(1.5px * var(--k))) no-repeat,linear-gradient(#9e955c,#9e955c) calc(34px * var(--k)) calc(100% - 5px * var(--k))/72% max(1px,calc(1.5px * var(--k))) no-repeat,linear-gradient(90deg,#17392d,#102b23);clip-path:polygon(0 0,96% 0,100% 12%,92% 78%,97% 100%,0 100%);filter:none}
body.clair.hudside .portrait,body.clair.hudside.hudmany .portrait{width:calc(88px * var(--k));height:calc(88px * var(--k));background:radial-gradient(circle at 50% 38%,color-mix(in srgb,var(--pc) 45%,#17392d),#0c241c 78%);box-shadow:0 0 0 calc(4px * var(--k)) var(--pc),0 0 0 calc(7px * var(--k)) #0e281d,0 5px 12px rgba(0,0,0,.45)}
body.clair.hudside .pwrap{margin:calc(8px * var(--k)) calc(18px * var(--k)) calc(8px * var(--k)) calc(8px * var(--k))}
body.clair.hudside .pname{margin:calc(12px * var(--k)) calc(24px * var(--k)) 0 0;font-size:calc(30px * var(--k))!important;font-weight:900;letter-spacing:-.03em;display:flex;align-items:center;justify-content:space-between;gap:6px}body.clair.hudside .nm{max-width:none!important;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}
body.clair.hudside .ptag{flex:none;margin:0;color:#cfdcbf;letter-spacing:.04em;font-size:calc(14px * var(--k))!important}
body.clair.hudside .right .pname{flex-direction:row}body.clair.hudside .right .ptitle{text-align:left}body.clair.hudside .pips{justify-content:flex-start;margin:calc(5px * var(--k)) 0 0;align-self:start;min-height:calc(24px * var(--k));align-items:center}body.clair.hudside .pts{color:#fff8e1;font:900 calc(21px * var(--k))/1 var(--font-body)}body.clair.hudside .ptitle{color:#e3cf8c}
body.clair.hudside .stats{margin:calc(7px * var(--k)) 0 0;padding:calc(7px * var(--k)) calc(20px * var(--k));border:max(1px,calc(1.6px * var(--k))) solid #dbd4a5;border-radius:99px;background:#0e281d;box-shadow:0 4px 12px rgba(0,0,0,.35)}
body.clair.hudside .st canvas{display:none}body.clair.hudside .st::before{content:"";background:var(--ic);@M@}body.clair .st:nth-child(1){--i:var(--j-bomb);--ic:#c3a6ff}body.clair .st:nth-child(2){--i:var(--j-fire);--ic:#ff9b55}body.clair .st:nth-child(3){--i:var(--j-boot);--ic:#6ff2d0}body.clair .st:nth-child(4){--i:var(--j-kick);--ic:#ffdb67}body.clair .st:nth-child(5){--i:var(--j-hand);--ic:#ffb3c4}
body.clair .st b{color:#fff8e1;font-weight:900}body.clair .st.off::before{background:#c9d8cf}
body.clair.hudside .st::before{width:calc(29px * var(--k));height:calc(29px * var(--k))}body.clair.hudside .st{font-size:calc(24px * var(--k))!important;gap:calc(6px * var(--k))}
body.clair.hudside #clock{inset-block:0;margin-block:auto;height:fit-content;transform:none;max-width:calc(290px * var(--k));margin-right:calc((var(--sw) - 2 * var(--g) - min(var(--sw) - 2 * var(--g),290px * var(--k))) / 2);background:@WOOD@ center/100% 100% no-repeat;border:0;border-radius:0;box-shadow:none;padding:calc(20px * var(--k)) calc(22px * var(--k)) calc(30px * var(--k));gap:calc(4px * var(--k));filter:drop-shadow(0 6px 8px rgba(0,0,0,.4))}
body.clair.hudside #round-label{font-size:calc(17px * var(--k));font-weight:800;letter-spacing:.04em;color:#ffe2a6}body.clair.hudside #time{font-size:calc(62px * var(--k));font-weight:900;color:#fff8e1;text-shadow:0 .05em 0 rgba(51,30,14,.8);line-height:.95}body.clair.hudside #time.sudden{color:#ffb27a}
'''
def build():
    c=CSS.replace('@V@',V).replace('@WOOD@',WOOD).replace('@M@',MASK).replace('@S@',S)
    c=re.sub(r'@f([\d.]+)@',lambda m:fz(m[1],12 if float(m[1])>=24 else 11),c)
    c=re.sub(r'#([\d.]+)#',lambda m:fz(m[1]),c)
    c=re.sub(r'\[(-?[\d.]+)\]',lambda m:px(m[1]),c)
    return c
import sys
EXTRA=open(os.path.join(H,'ecrans-suite.css'),encoding='utf8').read() if len(sys.argv)<2 else ''
def full():
    global CSS; CSS=CSS+EXTRA; return build()
s=open(P,encoding='utf8').read(); A='/* Clairière : écrans (2026'; Z='/* fin du style Clairière */'
if A in s: s=s[:s.index(A)]+s[s.index(Z):]
i=s.index(Z); s=s[:i]+full()+s[i:]; open(P,'w',encoding='utf8').write(s); print('css ok')
