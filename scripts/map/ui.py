import sys,re
p=sys.argv[1];h=open(p).read()
def rep(a,b,cnt=1):
    global h
    assert h.count(a)==cnt,(h.count(a),a[:80]);h=h.replace(a,b)
# ---- theme vars
rep(":root{color-scheme:light dark;--bg:light-dark(#ffffff,#121014);--card:light-dark(#f4f2f3,#1d1a1f);",
    ":root{color-scheme:light dark;--bg:light-dark(#f6f4f1,#121014);--surf:light-dark(#ffffff,#1d1a1f);--acc:light-dark(#e8492c,#ff7a5c);--accbg:light-dark(#ffe9e3,#3a1f19);--card:light-dark(#ffffff,#1d1a1f);")
# ---- header band: compact, no nav strip
a=h[h.index(".band{position:relative;"):h.index(".band .wrap{")]
rep(a,".band{position:relative;overflow:hidden;color:#fff;padding:14px 16px 84px;background:linear-gradient(180deg,#0f1c38 0%,#24376a 45%,#7d5a8c 75%,#e0927a 100%)}.band nav{display:none}")
rep(".sky{position:absolute;left:0;right:0;bottom:47px;width:100%;height:118px;",".sky{position:absolute;left:0;right:0;bottom:-6px;width:100%;height:104px;")
rep("h1{font-size:40px;line-height:1.05;font-weight:800;margin:0}","h1{font-size:34px;line-height:1.05;font-weight:800;margin:6px 0 0}")
css='''
.top{display:flex;align-items:center;gap:10px;justify-content:space-between}
.loc{display:flex;flex-direction:column;min-width:0}.loc small{font-size:12px;opacity:.85}
.loc select{appearance:none;-webkit-appearance:none;background:transparent url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='white' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 4px center;color:#fff;border:0;font:700 16px "Public Sans",sans-serif;padding:2px 22px 2px 0;min-height:32px;max-width:62vw}
.loc select option{color:#17151a}
.rbtn{min-height:40px}
.filters{padding:0 16px 4px;border:0;margin-top:-30px;position:relative;z-index:2}
.sbar{display:flex;gap:8px;align-items:center;background:var(--surf);border-radius:16px;box-shadow:0 6px 24px rgba(15,28,56,.14);padding:6px 6px 6px 14px}
.sbar svg{width:20px;height:20px;flex:none;fill:none;stroke:var(--mute);stroke-width:2;stroke-linecap:round}
.sbar input[type=search]{border:0;background:transparent;padding:8px 0;min-height:44px;flex:1;font-size:16px}
.sbar input:focus{outline:none}.sbar:focus-within{box-shadow:0 0 0 3px var(--redink),0 6px 24px rgba(15,28,56,.14)}
.fbtn{flex:none;width:44px;height:44px;border-radius:12px;border:0;background:var(--accbg);color:var(--acc);display:grid;place-items:center;position:relative}
.fbtn svg{stroke:currentColor}.fbtn b{position:absolute;top:4px;right:4px;min-width:16px;height:16px;border-radius:8px;background:var(--acc);color:#fff;font-size:10px;line-height:16px}
.fpanel{background:var(--surf);border-radius:16px;padding:10px 12px;margin-top:10px;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.fpanel h4{margin:6px 0 0;font-size:13px;color:var(--mute);font-weight:600}
.cats{display:flex;gap:14px;overflow-x:auto;padding:14px 2px 6px;scrollbar-width:none}.cats::-webkit-scrollbar{display:none}
.cat{flex:none;width:68px;border:0;background:none;padding:0;display:flex;flex-direction:column;align-items:center;gap:6px;font-size:12.5px;font-weight:600;color:var(--ink)}
.cat .ic{width:60px;height:60px;border-radius:18px;display:grid;place-items:center;background:linear-gradient(145deg,var(--k),color-mix(in srgb,var(--k) 55%,#000));box-shadow:0 4px 12px color-mix(in srgb,var(--k) 35%,transparent)}
.cat .ic svg{width:28px;height:28px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.cat[aria-pressed=true] .ic{outline:3px solid var(--ink);outline-offset:2px}.cat span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:68px}
.cat.all .ic{background:var(--surf);box-shadow:inset 0 0 0 1.5px var(--line)}.cat.all .ic svg{stroke:var(--ink)}
.dates{padding:0 0 6px}
.sec{margin:26px 0 10px;display:flex;align-items:baseline;justify-content:space-between;gap:10px}
.sec h2{margin:0;font-size:21px;font-weight:800}.sec p{margin:0;color:var(--mute);font-size:13px}
.hero{position:relative;border-radius:20px;overflow:hidden;color:#fff;min-height:220px;display:flex;flex-direction:column;justify-content:flex-end;padding:18px;background:linear-gradient(160deg,var(--k),color-mix(in srgb,var(--k) 45%,#0b0b10));margin-top:18px}
.hero .big{position:absolute;right:-18px;top:-10px;width:190px;height:190px;opacity:.22;fill:none;stroke:#fff;stroke-width:1.2}
.hero .eyebrow{font-size:13px;font-weight:700;opacity:.9}
.hero h3{font-size:26px;line-height:1.15;margin:4px 0 6px;font-weight:800}
.hero p{margin:0 0 12px;font-size:15px;opacity:.95}
.hero .row2{display:flex;gap:8px;flex-wrap:wrap}
.cta{border:0;border-radius:999px;padding:10px 18px;min-height:44px;font-weight:700;background:#fff;color:#17151a;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
.cta.ghost{background:rgba(255,255,255,.18);color:#fff}
.rail{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 10px;scrollbar-width:none}.rail::-webkit-scrollbar{display:none}
.tile{flex:none;width:236px;scroll-snap-align:start;background:var(--surf);border-radius:18px;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.07);display:flex;flex-direction:column}
.tile .ph{height:112px;position:relative;background:linear-gradient(150deg,var(--k),color-mix(in srgb,var(--k) 50%,#0b0b10));display:grid;place-items:center}
.tile .ph svg{width:46px;height:46px;fill:none;stroke:#fff;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;opacity:.95}
.tile .ph .sv{position:absolute;top:8px;right:8px;width:40px;height:40px;border-radius:50%;border:0;background:rgba(255,255,255,.9);display:grid;place-items:center;color:#17151a}
.tile .ph .sv svg{width:20px;height:20px;stroke:#17151a;stroke-width:2}.tile .ph .sv[aria-pressed=true]{background:var(--acc)}.tile .ph .sv[aria-pressed=true] svg{stroke:#fff;fill:#fff}
.tile .bd{padding:10px 12px 12px;display:flex;flex-direction:column;gap:4px;flex:1}
.tile h3{margin:0;font-size:16px;line-height:1.25;font-weight:800;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.tile h3 a{text-decoration:none}.tile .m{font-size:13px;color:var(--mute)}
.bdg{display:flex;gap:6px;flex-wrap:wrap;margin-top:auto;padding-top:6px}
.b{font-size:12px;font-weight:700;padding:3px 8px;border-radius:999px;background:light-dark(#f0ede9,#2a262d);color:var(--ink)}
.b.hot{background:var(--accbg);color:var(--acc)}.b.go{background:light-dark(#e3f4ea,#173326);color:light-dark(#1d7a45,#7fd6a3)}.b.k{background:color-mix(in srgb,var(--k) 16%,transparent);color:color-mix(in srgb,var(--k) 75%,var(--ink))}
.again{background:var(--surf);border-radius:18px;padding:4px 14px;box-shadow:0 2px 12px rgba(0,0,0,.06)}
.again li{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}.again li:last-child{border:0}
.again ul{list-style:none;margin:0;padding:0}.again .dot{width:40px;height:40px;border-radius:12px;flex:none;display:grid;place-items:center;background:linear-gradient(150deg,var(--k),color-mix(in srgb,var(--k) 50%,#0b0b10))}
.again .dot svg{width:22px;height:22px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.again .t{flex:1;min-width:0}.again .t b{display:block;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.again .t span{font-size:13px;color:var(--mute)}
.again a.go2{flex:none;border-radius:999px;padding:8px 14px;min-height:40px;display:inline-flex;align-items:center;background:var(--accbg);color:var(--acc);font-weight:700;font-size:14px;text-decoration:none}
.card{background:var(--surf);border-radius:18px;padding:14px 14px 10px;border-left:0;box-shadow:0 2px 12px rgba(0,0,0,.06)}
.card .meta .k{color:color-mix(in srgb,var(--k) 75%,var(--ink))}
.bnav{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;justify-content:space-around;background:color-mix(in srgb,var(--surf) 94%,transparent);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-top:1px solid var(--line);padding:6px 8px calc(6px + env(safe-area-inset-bottom))}
.bnav a{flex:1;max-width:160px;display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 4px;min-height:52px;text-decoration:none;font-size:12px;font-weight:700;color:var(--mute);border-radius:12px}
.bnav svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.bnav a[aria-current=page]{color:var(--acc)}.bnav a[aria-current=page] svg{fill:var(--accbg)}
main{padding-bottom:96px}.toast{bottom:84px}
'''
rep("@media(prefers-reduced-motion:reduce){.toast{transition:none}}","@media(prefers-reduced-motion:reduce){.toast{transition:none}}"+css)
# ---- header html
a=h[h.index('<div class="wrap">\n<h1>Around DC</h1>'):h.index('</div></header>')]
rep(a,'''<div class="wrap">
<div class="top"><label class="loc"><small>Distances from</small><select id="homesel" aria-label="Distances from"></select></label><button id="refresh" class="rbtn" hidden>Find new picks</button></div>
<h1>Around DC</h1>
<p class="sub"><span id="sub">Weekend picks from Baltimore to Chantilly</span></p>
<nav aria-label="Views"></nav>
''')
# ---- filters html
a=h[h.index('<section class="filters" id="filters">'):h.index('</div></section>')+len('</div></section>')]
rep(a,'''<section class="filters" id="filters"><div class="wrap">
<div class="sbar"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input type="search" id="q" placeholder="Search picks, places or kinds" aria-label="Search"><button class="fbtn" id="fbtn" aria-expanded="false" aria-controls="fpanel" aria-label="Filters"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M7 12h10M10 18h4"/></svg><b id="fcount" hidden></b></button></div>
<div class="fpanel" id="fpanel" hidden><h4>Area</h4><div class="scroll" id="f-area" aria-label="Area"></div><div class="row"><button class="chip" id="f-hidden" aria-pressed="false">Show hidden picks</button></div></div>
<div class="cats" id="f-kind" aria-label="Kinds"></div>
<div class="scroll dates" id="f-date" aria-label="When"></div>
<div class="row"><span class="count" id="count"></span></div>
</div></section>''')
rep('<div class="toast" id="toast" role="status"></div>','''<div class="toast" id="toast" role="status"></div>
<nav class="bnav" aria-label="Views"><a href="#picks" id="t-picks"><svg viewBox="0 0 24 24"><path d="M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6h-6v6H4a1 1 0 01-1-1z"/></svg>Home</a><a href="#map" id="t-map"><svg viewBox="0 0 24 24"><path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/></svg>Map</a><a href="#plan" id="t-plan"><svg viewBox="0 0 24 24"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/></svg>Plan</a></nav>''')
rep('Swipe left or right to switch between Picks, Map and Plan','Swipe left or right to switch between Home, Map and Plan')
# ---- glyphs + homes
rep("const AREAS=[","""const GL={Jazz:'<path d="M9 18V5l10-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="16" cy="16" r="3"/>',Comedy:'<rect x="9" y="2" width="6" height="11" rx="3"/><path d="M5 10a7 7 0 0014 0M12 17v4M8 21h8"/>',Theater:'<path d="M4 4h10v6a5 5 0 01-10 0z"/><path d="M14 8h6v6a5 5 0 01-8.5 3.5"/><path d="M7 8h.01M11 8h.01M7 12q2 1.5 4 0"/>',Market:'<path d="M3 9l2-5h14l2 5"/><path d="M3 9h18v2a3 3 0 01-6 0 3 3 0 01-6 0 3 3 0 01-6 0z"/><path d="M5 13v7h14v-7"/>',Skating:'<path d="M6 3h5v8l7 3v3H5z"/><path d="M4 21h16M8 17v4M16 17v4"/>',Lights:'<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z"/>',Exhibit:'<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 16l5-5 4 4 3-3 6 6"/><circle cx="16" cy="9" r="1.5"/>',Sports:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',Festival:'<path d="M5 21V4"/><path d="M5 4h12l-3 4 3 4H5"/>',Outdoors:'<path d="M3 20l6-10 4 6 3-4 5 8z"/><circle cx="17" cy="6" r="2"/>','Food & drink':'<path d="M7 3v8M4 3v5a3 3 0 006 0V3M7 11v10M17 21V3c-2 1-3.5 4-3.5 8h3.5"/>',Class:'<path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5M8 7h7"/>',Perfume:'<rect x="6" y="9" width="12" height="12" rx="3"/><path d="M10 9V6h4v3M12 6V3M9 3h6"/>'};
const gl=k=>'<svg viewBox="0 0 24 24" aria-hidden="true">'+(GL[k]||GL.Festival)+'</svg>';
const HOMES=[['Union Station',38.8973,-77.0063],['Capitol Hill',38.8899,-76.9905],['Navy Yard',38.8764,-77.0035],['Dupont Circle',38.9096,-77.0434],['Georgetown',38.9055,-77.063],['Arlington',38.8868,-77.0954],['Old Town Alexandria',38.8048,-77.0469],['Bethesda',38.9847,-77.0947],['Silver Spring',38.9907,-77.0261],['Tysons',38.9187,-77.2311],['Baltimore',39.2856,-76.61],['Annapolis',38.9784,-76.4922]];
const AREAS=[""")
# ---- chips(): kinds as category tiles, filter badge
a=h[h.index(" $('#f-kind').innerHTML="):h.index(" $('#f-hidden').setAttribute('aria-pressed',S.hidden)}")]
rep(a," $('#f-kind').innerHTML='<button class=\"cat all\" data-f=\"kinds\" data-v=\"\" aria-pressed=\"'+!S.kinds.length+'\"><span class=\"ic\"><svg viewBox=\"0 0 24 24\"><rect x=\"4\" y=\"4\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"13\" y=\"4\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"4\" y=\"13\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"13\" y=\"13\" width=\"7\" height=\"7\" rx=\"2\"/></svg></span><span>All</span></button>'+Object.keys(KC).map(k=>'<button class=\"cat\" data-f=\"kinds\" data-v=\"'+esc(k)+'\" aria-pressed=\"'+S.kinds.includes(k)+'\" style=\"--k:'+KC[k]+'\"><span class=\"ic\">'+gl(k)+'</span><span>'+esc(k)+'</span></button>').join('');\n const nf=S.areas.length+(S.hidden?1:0);$('#fcount').hidden=!nf;$('#fcount').textContent=nf;\n")
# ---- tile, hero, sections
rep("function grouped(list){","""function dist(e){return mi(HOME.lat,HOME.lng,e.lat,e.lng)}
function badges(e){const t=ymd(today()),d=dist(e),b=[];const nd=Math.round((P(e.end)-today())/864e5);
 if(e.start<=t&&e.end>=t&&e.start===e.end)b.push('<span class="b hot">Today</span>');else if(e.start>t&&e.start===e.end)b.push('<span class="b">'+esc(P(e.start).toLocaleDateString('en-US',{weekday:'short'}))+'</span>');
 if(e.end>e.start&&nd<=4&&nd>=0)b.push('<span class="b hot">Ends soon</span>');
 b.push('<span class="b">'+(d<1?d.toFixed(1):d.toFixed(0))+' mi</span>');
 if(/free/i.test(e.price||''))b.push('<span class="b go">Free</span>');else if(e.price)b.push('<span class="b">'+esc(String(e.price).slice(0,16))+'</span>');
 if(marks[e.id]?.vote===1)b.push('<span class="b go">You liked</span>');return b.join('')}
function tile(e){const mk=marks[e.id]||{},u=link(e.url);return '<article class="tile" style="--k:'+(KC[e.kind]||'#888')+'"><div class="ph">'+gl(e.kind)+'<button class="sv" data-act="star" data-id="'+esc(e.id)+'" aria-pressed="'+!!mk.star+'" aria-label="'+(mk.star?'Saved to plan':'Save to plan')+'">'+ICON.star+'</button></div><div class="bd"><span class="m"><b style="color:color-mix(in srgb,var(--k) 75%,var(--ink))">'+esc(e.kind)+'</b> · '+esc(e.area)+'</span><h3>'+(u?'<a href="'+esc(u)+'" target="_blank" rel="noopener">'+esc(e.title)+'</a>':esc(e.title))+'</h3><span class="m">'+esc(e.place)+'</span><div class="bdg">'+badges(e)+'</div></div></article>'}
function score(e){let s=0;const ms=Object.values(marks);const lk=ms.filter(m=>m.vote===1||m.star),dk=ms.filter(m=>m.vote===-1);
 s+=lk.filter(m=>m.kind===e.kind).length*2+lk.filter(m=>m.area===e.area).length*.5+lk.filter(m=>m.place===e.place).length*1.5-dk.filter(m=>m.kind===e.kind).length*2;
 if(e.start===e.end)s+=1.5;if(e.kind==='Jazz'||e.kind==='Perfume'||e.kind==='Comedy')s+=.8;s-=dist(e)/40;return s}
function home(list){const t=ymd(today()),pool=list.filter(e=>!marks[e.id]?.star);const rec=pool.slice().sort((a,b)=>score(b)-score(a));
 const one=rec.find(e=>e.start===e.end)||rec[0];let h='';
 if(one){const mk=marks[one.id]||{},u=link(one.url);h+='<section class="hero" style="--k:'+(KC[one.kind]||'#888')+'"><svg class="big" viewBox="0 0 24 24" aria-hidden="true">'+(GL[one.kind]||GL.Festival)+'</svg><span class="eyebrow">Featured '+(S.range==='wk1'?'next weekend':S.range==='wk0'?'this weekend':'for you')+' · '+esc(one.kind)+'</span><h3>'+esc(one.title)+'</h3><p>'+esc(when(one))+' · '+esc(one.place)+'</p><div class="row2"><button class="cta" data-act="star" data-id="'+esc(one.id)+'">'+(mk.star?'Saved to your plan':'Save to your plan')+'</button>'+(u?'<a class="cta ghost" href="'+esc(u)+'" target="_blank" rel="noopener">See details</a>':'')+'</div></section>'}
 const r=rec.filter(e=>e!==one).slice(0,10);if(r.length)h+='<div class="sec"><h2>Recommended for you</h2><p>From your stars and thumbs</p></div><div class="rail">'+r.map(tile).join('')+'</div>';
 const nb=pool.filter(e=>e!==one).sort((a,b)=>dist(a)-dist(b)).slice(0,10);if(nb.length)h+='<div class="sec"><h2>Close to '+esc(HOME.name)+'</h2><p>Nearest first</p></div><div class="rail">'+nb.map(tile).join('')+'</div>';
 const st=EV.filter(e=>marks[e.id]?.star&&e.end>=t).sort((a,b)=>(a.start+(a.time||'99')).localeCompare(b.start+(b.time||'99'))).slice(0,4);
 h+='<div class="sec"><h2>Your plan</h2>'+(st.length?'<p><a href="#plan">See all</a></p>':'')+'</div>'+(st.length?'<div class="again"><ul>'+st.map(e=>'<li style="--k:'+(KC[e.kind]||'#888')+'"><span class="dot">'+gl(e.kind)+'</span><span class="t"><b>'+esc(e.title)+'</b><span>'+esc(when(e))+'</span></span><a class="go2" href="'+esc('https://www.google.com/maps/dir/?api=1&destination='+e.lat+','+e.lng)+'" target="_blank" rel="noopener">Go</a></li>').join('')+'</ul></div>':'<p class="empty" style="padding:6px 0">Tap the star on any pick to save it to your plan.</p>');
 return h}
function grouped(list){""")
# ---- render picks branch
rep(" if(tb==='picks')$('#view').innerHTML=banner+(list.length?grouped(list):'<p class=\"empty\">Nothing matches these filters. Try All dates or fewer filters.</p>');",
    " if(tb==='picks'){const plain=!S.q&&!S.kinds.length&&!S.areas.length;$('#view').innerHTML=banner+(list.length?(plain?home(list)+'<div class=\"sec\"><h2>All picks</h2><p>'+list.length+' in these dates</p></div>':'')+grouped(list):'<p class=\"empty\">Nothing matches these filters. Try All dates or fewer filters.</p>')}")
# ---- filter button toggle + home select
rep(" if(b.id==='f-hidden'){"," if(b.id==='fbtn'){const pn=$('#fpanel');pn.hidden=!pn.hidden;b.setAttribute('aria-expanded',!pn.hidden);return}\n if(b.id==='f-hidden'){")
rep("const b=ev.target.closest('[data-f],[data-act],[data-m],[data-key],#f-hidden');","const b=ev.target.closest('[data-f],[data-act],[data-m],[data-key],#f-hidden,#fbtn');")
rep("$('#q').addEventListener('input',e=>{S.q=e.target.value;render()});","""$('#q').addEventListener('input',e=>{S.q=e.target.value;render()});
$('#homesel').innerHTML=HOMES.map(([n])=>'<option>'+esc(n)+'</option>').join('');
$('#homesel').addEventListener('change',e=>{const x=HOMES.find(z=>z[0]===e.target.value);if(!x)return;HOME={name:x[0],lat:x[1],lng:x[2]};try{localStorage.setItem('home',x[0])}catch(err){}render()});
function savedHome(){let n='';try{n=localStorage.getItem('home')||''}catch(err){}const x=HOMES.find(z=>z[0]===n);if(x)HOME={name:x[0],lat:x[1],lng:x[2]};$('#homesel').value=HOME.name}""")
rep("BASE=j.events||[];if(j.home)HOME=j.home;","BASE=j.events||[];if(j.home)HOME=j.home;savedHome();")
open(p,'w').write(h)
