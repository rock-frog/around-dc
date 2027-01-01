const BOX={region:[37.95,39.6,-77.95,-76.15],dc:[38.79,38.98,-77.16,-76.9],bal:[39.17,39.47,-76.92,-76.4]};
const K0=Math.cos(38.85*Math.PI/180),LIM=[37.95,39.6,-77.95,-76.15];
let BM=null,BMP=null,BMtried=false,V=null,MW=0,MH=0,MLIST=[],MG={},sMin=1,mapMoved=false,mapRaf=0;
const cw=r=>'M'+r.map(p=>(p[0]*K0).toFixed(4)+' '+(-p[1]).toFixed(4)).join('L');
function loadBM(){if(BMtried)return;BMtried=true;fetch('basemap.json').then(r=>r.ok?r.json():null).then(j=>{if(!j)return;BM=j;
 const poly=a=>a.map(p=>p.map(r=>cw(r)+'Z').join('')).join('');
 BMP={water:poly(j.water||[]),urban:poly(j.urban||[]),rivers:(j.rivers||[]).map(cw).join('')};['o','s','p','m'].forEach(k=>BMP[k]=((j.roads||{})[k]||[]).map(cw).join(''));
 if(tab()==='map')drawMap(EV.filter(e=>shown(e)))}).catch(()=>{})}
function fit(b){const[la0,la1,lo0,lo1]=b;return{cx:(lo0+lo1)/2,cy:(la0+la1)/2,s:Math.min(MW/((lo1-lo0)*K0),MH/(la1-la0))}}
function clampV(){sMin=fit(BOX.region).s*0.9;V.s=Math.max(sMin,Math.min(V.s,sMin*40));V.cx=Math.max(LIM[2],Math.min(LIM[3],V.cx));V.cy=Math.max(LIM[0],Math.min(LIM[1],V.cy))}
const scr=(la,lo)=>[(lo-V.cx)*K0*V.s+MW/2,(V.cy-la)*V.s+MH/2];
function drawMap(list){const box=$('#mapbox');if(!box)return;loadBM();MLIST=list;
 MW=box.clientWidth||360;MH=Math.round(Math.min(Math.max(360,MW*1.15),innerHeight*0.66));if(!V){V=fit(BOX[S.map]);}clampV();
 const B=BMP;let h='<svg id="mapsvg" role="img" aria-label="Map of the picks" width="'+MW+'" height="'+MH+'" viewBox="0 0 '+MW+' '+MH+'"><g id="mbase">';
 if(B)h+='<path class="m-urban" d="'+B.urban+'"/><path class="m-water" d="'+B.water+'"/><path class="m-river" d="'+B.rivers+'"/><path class="m-r m-o" d="'+B.o+'"/><path class="m-r m-s" d="'+B.s+'"/><path class="m-c m-pc" d="'+B.p+'"/><path class="m-r m-p" d="'+B.p+'"/><path class="m-c m-mc" d="'+B.m+'"/><path class="m-r m-m" d="'+B.m+'"/>';
 else h+='<path class="m-water" d="M'+(LIM[2]*K0)+' '+(-LIM[1])+'H'+(LIM[3]*K0)+'V'+(-LIM[0])+'H'+(LIM[2]*K0)+'Z" opacity="0"/>'+COAST.map(c=>'<path class="m-coast" d="'+cw(c.map(p=>[p[1],p[0]]))+'"/>').join('');
 h+='</g><g id="mtop"></g></svg><div class="mzoom"><button type="button" data-z="1" aria-label="Zoom in">+</button><button type="button" data-z="-1" aria-label="Zoom out">−</button></div>';
 box.innerHTML=h;MG={};list.forEach(e=>{const key=e.lat.toFixed(3)+','+e.lng.toFixed(3);(MG[key]=MG[key]||[]).push(e)});mapFrame();
 const sel=MG[S.sel];$('#mapsel').innerHTML=sel?'<h2>'+esc(sel[0].place)+'</h2><p class="acts"><a href="'+esc('https://www.google.com/maps/search/?api=1&query='+sel[0].lat+','+sel[0].lng)+'" target="_blank" rel="noopener">'+ICON.pin+'Open in Google Maps</a></p><div class="grid">'+sel.map(e=>card(e)).join('')+'</div>':''}
function mapFrame(){mapRaf=0;const g=$('#mbase'),top=$('#mtop');if(!g||!top)return;const s=V.s,z=s/sMin;
 g.setAttribute('transform','matrix('+s+',0,0,'+s+','+(MW/2-V.cx*K0*s).toFixed(2)+','+(MH/2+V.cy*s).toFixed(2)+')');
 const w=(a,b,c)=>Math.min(c,a+b*Math.log2(z)).toFixed(2),st=$('#mapsvg').style;
 st.setProperty('--wm',w(2,1,6));st.setProperty('--wp',w(1.3,.7,4.5));st.setProperty('--ws',w(.9,.5,3.2));st.setProperty('--wo',w(.5,.35,2.2));st.setProperty('--wr',w(1.2,.6,3.5));
 st.setProperty('--wmc',(+w(2,1,6)+2).toFixed(2));st.setProperty('--wpc',(+w(1.3,.7,4.5)+1.5).toFixed(2));
 const inb=(x,y,m)=>x>-m&&y>-m&&x<MW+m&&y<MH+m,taken=[],fits=(x0,y0,x1,y1)=>{if(taken.some(b=>x0<b[2]&&x1>b[0]&&y0<b[3]&&y1>b[1]))return false;taken.push([x0,y0,x1,y1]);return true};
 let pins='',lab='',sh='';const[hx,hy]=scr(HOME.lat,HOME.lng);
 const lim=z<1.6?1:z<3.2?2:3,TW=(BM?.towns||PLACES.map(p=>[p[0],p[1],p[2],1]));
 const putT=([n,la,lo,rk])=>{if(rk>lim)return;const[x,y]=scr(la,lo);if(!inb(x,y,0))return;const fs=rk===0?15:rk===3?11.5:12.5,tw=n.length*fs*.56;
  if(!fits(x-tw/2-2,y-fs+2,x+tw/2+2,y+4))return;lab+='<text class="m-t'+(rk===0?' big':rk===3?' sm':'')+'" x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" text-anchor="middle">'+esc(n)+'</text>'};
 TW.filter(t=>t[3]<=1).forEach(putT);taken.push([hx-12,hy-12,hx+12,hy+12]);
 Object.entries(MG).forEach(([key,es])=>{const e=es[0],[x,y]=scr(e.lat,e.lng);if(!inb(x,y,20))return;const r=7+Math.min(es.length,6);taken.push([x-r,y-r,x+r,y+r]);
  pins+='<g data-key="'+esc(key)+'"><circle class="dot'+(S.sel===key?' sel':'')+'" cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+r+'" fill="'+(es.some(q=>marks[q.id]?.star)?'#c8102e':(KC[e.kind]||'#888'))+'"/>'+(es.length>1?'<text class="n" x="'+x.toFixed(1)+'" y="'+(y+3.5).toFixed(1)+'" text-anchor="middle">'+es.length+'</text>':'')+'</g>'});
 TW.filter(t=>t[3]>1).forEach(putT);
 if(BM)(BM.shields||[]).filter(q=>q.t==='I'||z>=1.6).forEach(q=>q.at.forEach(([lo,la])=>{const[x,y]=scr(la,lo);if(!inb(x,y,-10))return;const iw=q.n.length*7+10;
  if(!fits(x-iw/2-4,y-9,x+iw/2+4,y+9))return;sh+=q.t==='I'?'<g class="m-sh"><path d="M'+(x-iw/2).toFixed(1)+' '+(y-8).toFixed(1)+'h'+iw+'v9q0 6-'+(iw/2)+' 8q-'+(iw/2)+'-2-'+(iw/2)+'-8z" fill="#2d5fb5" stroke="#fff" stroke-width="1.2"/><text x="'+x.toFixed(1)+'" y="'+(y+3.5).toFixed(1)+'" text-anchor="middle" fill="#fff">'+esc(q.n)+'</text></g>':'<g class="m-sh"><rect x="'+(x-iw/2).toFixed(1)+'" y="'+(y-8).toFixed(1)+'" width="'+iw+'" height="16" rx="4" fill="#fff" stroke="#555" stroke-width="1"/><text x="'+x.toFixed(1)+'" y="'+(y+3.5).toFixed(1)+'" text-anchor="middle" fill="#222">'+esc(q.n)+'</text></g>'}));
 const home=inb(hx,hy,12)?'<path d="M'+hx+' '+(hy-11)+'l3.2 6.6 7.3 1-5.3 5.1 1.3 7.2-6.5-3.4-6.5 3.4 1.3-7.2-5.3-5.1 7.3-1z" fill="#c8102e" stroke="#fff" stroke-width="1.5"/>':'';
 top.innerHTML=sh+pins+lab+home}
const mapLater=()=>{if(!mapRaf)mapRaf=requestAnimationFrame(mapFrame)};
function zoomAt(px,py,f){const lo=V.cx+(px-MW/2)/(V.s*K0),la=V.cy-(py-MH/2)/V.s;V.s*=f;clampV();V.cx=lo-(px-MW/2)/(V.s*K0);V.cy=la+(py-MH/2)/V.s;clampV();mapLater()}
const MP=new Map();let mp0=null;
function mpos(e){const r=$('#mapbox').getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]}
document.addEventListener('pointerdown',e=>{if(!e.target.closest('#mapsvg')||!V)return;MP.set(e.pointerId,mpos(e));if(MP.size===1){mapMoved=false;mp0=mpos(e)}},{passive:true});
addEventListener('pointermove',e=>{if(!MP.has(e.pointerId)||!V)return;const old=[...MP.values()],p=mpos(e),prev=MP.get(e.pointerId);MP.set(e.pointerId,p);
 if(MP.size===1){if(Math.hypot(p[0]-mp0[0],p[1]-mp0[1])>6)mapMoved=true;if(!mapMoved)return;V.cx-=(p[0]-prev[0])/(V.s*K0);V.cy+=(p[1]-prev[1])/V.s;clampV();mapLater()}
 else if(MP.size===2){mapMoved=true;const now=[...MP.values()],d0=Math.hypot(old[0][0]-old[1][0],old[0][1]-old[1][1]),d1=Math.hypot(now[0][0]-now[1][0],now[0][1]-now[1][1]);
  const m0=[(old[0][0]+old[1][0])/2,(old[0][1]+old[1][1])/2],m1=[(now[0][0]+now[1][0])/2,(now[0][1]+now[1][1])/2];
  V.cx-=(m1[0]-m0[0])/(V.s*K0);V.cy+=(m1[1]-m0[1])/V.s;if(d0>0)zoomAt(m1[0],m1[1],d1/d0);else mapLater()}});
const mpEnd=e=>{MP.delete(e.pointerId)};addEventListener('pointerup',mpEnd);addEventListener('pointercancel',mpEnd);
document.addEventListener('click',e=>{if(mapMoved&&e.target.closest('#mapsvg')){e.stopPropagation();e.preventDefault();mapMoved=false;return}
 const z=e.target.closest('[data-z]');if(z&&V){e.stopPropagation();zoomAt(MW/2,MH/2,z.dataset.z==='1'?2:.5)}},true);
document.addEventListener('wheel',e=>{if(!e.target.closest('#mapsvg')||!V)return;e.preventDefault();const[x,y]=mpos(e);zoomAt(x,y,Math.exp(-e.deltaY*(e.deltaMode?0.05:0.0018)))},{passive:false});
document.addEventListener('dblclick',e=>{if(!e.target.closest('#mapsvg')||!V||e.target.closest('[data-key]'))return;const[x,y]=mpos(e);zoomAt(x,y,2)});
let roW=0;const ro=new ResizeObserver(()=>{const b=$('#mapbox');if(tab()!=='map'||!b)return;if(b.clientWidth!==roW){roW=b.clientWidth;drawMap(EV.filter(e=>shown(e)))}});
