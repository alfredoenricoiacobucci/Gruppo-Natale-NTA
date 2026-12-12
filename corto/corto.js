/* ===== Cortometraggio finale: 20 secondi, disegnato a mano su canvas, sincronizzato con l'audio =====
   Sorgenti in corto/: audio.py fa la voce, monta.py rimette tutto dentro la pagina. */
let filmOn=false,filmRaf=0,filmAu=null,filmBuf=null;
const FILM=(()=>{
const R=CORTO.righe,DUR=20,W=1600,H=900,INK='#14110f',PI=Math.PI;
const TAGLI=[0,6.5,10.35,15.1,18.7];
const cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,mix=(a,b,k)=>a+(b-a)*k,sg=(t,a,b)=>cl((t-a)/(b-a));
const io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,4),sin=Math.sin,cos=Math.cos;
const rnd=i=>{const x=sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
let g,T=0,C={x:0,y:0,z:1,r:0},col=[],VW=0,nomiB=[];
const bocca=chi=>{let m=0;for(const r of R)if(r.chi===chi&&T>=r.t&&T<r.t+r.d){const q=(T-r.t)*25,i=q|0;m=Math.max(m,mix(+r.m[i]||0,+r.m[i+1]||0,q-i)/9)}return m};
/* camera: inquadra il punto (x,y) del mondo */
function cam(x,y,z,r=0,sh=0){const h=3/z;C={x:x+sin(T*1.3)*h+(rnd(T*60|0)-.5)*sh/z,y:y+sin(T*1.7+1)*h+(rnd((T*60|0)+99)-.5)*sh/z,z,r:r+sin(T*.9)*.002};piano(1)}
/* piano(p): strato con parallasse, p<1 lontano, p>1 vicino */
function piano(p){const z=1+(C.z-1)*Math.min(1,.35+.65*p);g.setTransform(K,0,0,K,0,0);g.translate(W/2,H/2);g.rotate(C.r);g.scale(p===1?C.z:z,p===1?C.z:z);g.translate(-C.x*p,-C.y*(p<1?mix(1,p,.6):p))}
let K=1;
const cielo=(a,b,c)=>{g.setTransform(K,0,0,K,0,0);const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,a);q.addColorStop(c?.55:1,b);if(c)q.addColorStop(1,c);g.fillStyle=q;g.fillRect(0,0,W,H)};
const velo=(c,a)=>{g.setTransform(K,0,0,K,0,0);g.globalAlpha=a;g.fillStyle=c;g.fillRect(0,0,W,H);g.globalAlpha=1};
const alone=(x,y,r,c,a=1)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.slice(0,7)+'00');g.globalAlpha=a;g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.globalAlpha=1};
const vign=(a=.55)=>{g.setTransform(K,0,0,K,0,0);const q=g.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,W*.62);q.addColorStop(0,'#00000000');q.addColorStop(1,'#000000');g.globalAlpha=a;g.fillStyle=q;g.fillRect(0,0,W,H);g.globalAlpha=1};
function P(pts,fill,w=6,st=INK,chiudi=true){g.beginPath();pts.forEach((p,i)=>p.length===2?(i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])):p.length===4?g.quadraticCurveTo(...p):g.bezierCurveTo(...p));if(chiudi)g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(w){g.lineWidth=w;g.strokeStyle=st;g.stroke()}}
function E(x,y,rx,ry,fill,w=6,st=INK,a=0){g.beginPath();g.ellipse(x,y,rx,ry,a,0,2*PI);if(fill){g.fillStyle=fill;g.fill()}if(w){g.lineWidth=w;g.strokeStyle=st;g.stroke()}}
const B=(x,y,w,h,r,fill,lw=6,st=INK)=>{g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.stroke()}};
/* ---- testa: dietro(), volto, davanti() ---- */
function testa(o){const lx=(o.lk?o.lk[0]:0),ly=(o.lk?o.lk[1]:0),hx=lx*11,hy=ly*7,m=o.m||0,k=o.k,pelle=o.pelle||'#ffe9cf';
  g.save();g.rotate((o.tilt||0)+m*.025*sin(T*17));
  if(k==='maria')P([[-50,-4],[-58,-64,50,-72,52,-4],[60,44,44,74],[-44,74],[-62,44,-50,-4]],'#3f78d8');
  if(k==='cap')P([[-50,0],[-62,-70,4,-74],[64,-66,52,2],[52,40,34,56],[-34,56],[-54,38,-50,0]],o.c);
  if(k==='joe')P([[-40,10],[-52,90,0,128],[52,90,40,10]],'#f3f6ff');
  if(k==='donna')P([[-48,-6],[-52,-60,0,-60],[54,-58,50,-4],[60,50,40,70],[24,40],[-24,40],[-40,70],[-60,48,-48,-6]],'#6b3f24');
  E(0,0,43,44+m*2,pelle);
  g.save();g.beginPath();g.ellipse(0,0,43,45,0,0,2*PI);g.clip();
  if(k==='giuseppe')P([[-50,-4],[-30,8+hy,hx,9+hy],[34,8+hy,50,-4],[50,60],[-50,60]],'#7a4a26',0);
  E(hx-24,hy+12,8,5,'#ff9d7a66',0);E(hx+24,hy+12,8,5,'#ff9d7a66',0);g.restore();
  /* occhi */
  const bl=o.occhi==='chiusi'?0:((T*.31+(o.seme||0)*.37)%1)<.035?.08:1,ap=(o.ap==null?1:o.ap)*bl;
  for(const s of[-1,1]){const ex=hx+s*16,ey=hy-6,ry=13*ap;if(ry<2){P([[ex-9,ey],[ex,ey+4,ex+9,ey]],null,4,INK,false);continue}
    E(ex,ey,10,ry,'#fff',3.5);g.save();g.beginPath();g.ellipse(ex,ey,10,ry,0,0,2*PI);g.clip();E(ex+lx*4.5,ey+ly*5,5*(o.pup||1),5.6*(o.pup||1),INK,0);E(ex+lx*4.5+1.8,ey+ly*5-2,1.6,1.6,'#fff',0);g.restore();
    const b=o.br||0,al=o.brAlt||0;P([[ex-11,ey-19-al+(s<0?-b:b)*7],[ex+11,ey-19-al+(s<0?b:-b)*7]],null,k==='joe'?9:6,k==='joe'?'#dfe6fb':INK,false)}
  if(k!=='giuseppe'&&k!=='joe')P([[hx-3+lx*3,hy+4],[hx+5+lx*6,hy+9,hx-1+lx*2,hy+11]],null,3.5,INK,false);
  if(k==='joe'||k==='giuseppe')E(hx+lx*4,hy+7,8,6.5,'#ffc79f',3.5);
  /* bocca */
  const mx=hx,my=hy+22,w=o.bw||13,s=o.sm||0;
  if(m>.1){P([[mx-w,my],[mx,my-5-m*3,mx+w,my],[mx+w*.8,my+8+m*20,mx,my+9+m*20],[mx-w*.8,my+8+m*20,mx-w,my]],'#5a1420',4);if(m>.35)E(mx,my+6+m*15,w*.5,4*m,'#f0646e',0)}
  else if(o.o)E(mx,my+3,5,7,'#5a1420',4);
  else P([[mx-w,my-s*4],[mx,my+s*8,mx+w,my-s*4]],null,4.5,INK,false);
  /* copricapi davanti */
  if(k==='maria')P([[-46,-8],[-40,-50,0,-50],[42,-50,47,-8],[34,-34,0,-33],[-34,-34,-46,-8]],'#5a92ee');
  if(k==='cap')P([[-46,-4],[-42,-50,2,-51],[44,-50,47,-4],[34,-33,0,-32],[-34,-33,-46,-4]],o.c);
  if(k==='donna')P([[-45,-8],[-44,-50,0,-50],[46,-50,46,-8],[30,-20,10,-36],[-14,-18,-45,-8]],'#6b3f24');
  if(k==='uomo')P([[-44,-14],[-46,-54,4,-56],[50,-52,44,-12],[34,-30,0,-30],[-30,-30,-44,-14]],'#2c211c');
  if(k==='giuseppe'){P([[-44,-12],[-46,-52,0,-54],[46,-52,44,-12],[20,-30,-44,-12]],'#5d371b');P([[-44,-25],[0,-38,44,-25],[43,-15],[0,-28,-43,-15]],'#d9c08c',4)}
  if(k==='guardia'){P([[0,-52],[-6,-96,-58,-74],[-50,-60,-20,-46]],'#d4372c');P([[-48,-10],[-50,-60,0,-60],[50,-60,48,-10],[30,-26,0,-25],[-30,-26,-48,-10]],'#9aa3ad');P([[-48,-10],[-30,-26,0,-25],[30,-26,48,-10]],null,9,'#6d7680',false)}
  if(k==='joe'){P([[-60,-26],[0,-44,60,-26],[44,-18],[0,-32,-44,-18]],'#16245f');P([[-40,-34],[-14,-110,22+sin(T*3)*6,-168],[26,-90,42,-34],[0,-46,-40,-34]],'#22358a');const q=[];for(let i=0;i<10;i++){const a=i*PI/5-PI/2,r=i%2?6:14;q.push([2+cos(a)*r,-78+sin(a)*r])}P(q,'#f7cf46',0)}
  g.restore()}
/* ---- corpo da stickman ---- */
function omo(o){const s=o.s||1,f=o.f||1,a=o.amp||0,ph=(o.w||0);g.save();g.translate(o.x,o.y);g.scale(s*f,s);g.rotate(o.lean||0);g.lineCap=g.lineJoin='round';
  const by=-Math.abs(sin(ph))*9*a;g.translate(0,by);
  const c=o.c||'#888';
  const arto=(x,y,A,w=10)=>{const ex=x+sin(A[0])*34,ey=y+cos(A[0])*34,mx=ex+sin(A[1])*34,my=ey+cos(A[1])*34;P([[x,y],[ex,ey],[mx,my]],null,w,INK,false);return[mx,my]};
  if(!o.noG)for(const q of[-1,1]){const h=ph+(q>0?PI:0),fx=q*13*(1-a)+sin(h)*42*a,fy=-Math.max(0,cos(h))*26*a-by;P([[q*8,-72],[(q*8+fx)/2+12*a,(-72+fy)/2,fx,fy],[fx+12,fy]],null,10,INK,false)}
  const L=o.aL||[-.35+sin(ph+PI)*.8*a,-.15+sin(ph+PI)*.8*a],Rr=o.aR||[.35+sin(ph)*.8*a,.5+sin(ph)*.8*a];
  if(o.mantello)P([[-18,-146],[-60-a*40+sin(T*9)*8,-100,-58-a*50+sin(T*8)*10,-30],[-10,-60]],o.mantello);
  const mL=arto(-16,-136,L);if(o.manoL){g.save();g.translate(...mL);o.manoL();g.restore()}
  P([[-17,-148],[0,-154,17,-148],[30,-64,36,-48],[0,-40,-36,-48],[-30,-64,-17,-148]],c);
  if(o.k==='guardia'){P([[-20,-128],[20,-128],[24,-92],[-24,-92]],'#c9a23a',4)}
  if(o.cinta)P([[-27,-84],[0,-78,27,-84]],null,7,o.cinta,false);
  g.save();g.translate((o.lk?o.lk[0]:0)*3,-190+(o.giu||0));testa(o);g.restore();
  const mR=arto(16,-136,Rr);if(o.mano){g.save();g.translate(...mR);o.mano();g.restore()}
  g.restore()}
const bastone=()=>P([[0,-110],[0,108]],null,9,'#7a4a26',false);
const lancia=()=>{P([[0,-150],[0,104]],null,7,'#6b4a2a',false);P([[-11,-146],[0,-190],[11,-146]],'#cfd6dd',4)};
const fiamma=(x,y,s=1)=>{const q=sin(T*23)*4+sin(T*37)*3;g.save();g.translate(x,y);g.scale(s,s);alone(0,-14,150,'#ffb347',.5);P([[-13,0],[-20,-26,q,-52],[20,-24,13,0],[0,10,-13,0]],'#ff8a1f',0);P([[-7,0],[-10,-16,q*.6,-30],[10,-14,7,0]],'#ffe27a',0);g.restore()};
const bimbo=()=>{g.save();g.rotate(sin(T*5)*.05);E(0,0,34,20,'#fffdf6',5);P([[-26,-8],[-6,4,-20,14]],null,3,'#cbbfa8',false);E(22,-6,15,15,'#ffdcb8',4.5);
  const pi=(T>3.8&&T<4.7);if(pi)E(23,0,6,7,'#5a1420',3);else P([[18,0],[23,4,28,0]],null,3,INK,false);for(const s of[-1,1])P(pi?[[22+s*6-3,-9],[22+s*6+3,-7]]:[[22+s*6-3,-7],[22+s*6,-5,22+s*6+3,-7]],null,3,INK,false);g.restore()};
function stelle(n,dy=0){for(let i=0;i<n;i++){const a=.35+.65*Math.abs(sin(T*(1+rnd(i)*2)+i));g.globalAlpha=a;E(rnd(i)*2600-1300,rnd(i+50)*1500-1500+dy,1.5+rnd(i+9)*2.5,1.5+rnd(i+9)*2.5,'#fff',0)}g.globalAlpha=1}
function cometa(x,y,s){g.save();g.translate(x,y);g.scale(s,s);alone(0,0,260,'#ffe9a0',.75);P([[0,0],[120,-90,300,-150],[160,-50,0,0]],'#ffe9a055',0);g.rotate(T*.3);const q=[];for(let i=0;i<16;i++){const a=i*PI/8,r=i%2?14:i%4?38:64;q.push([cos(a)*r,sin(a)*r])}P(q,'#fff3c4',0);g.restore()}
/* bue */
function bue(x,y,s,m,lk){g.save();g.translate(x,y);g.scale(s,s);g.lineJoin=g.lineCap='round';
  P([[-120,200],[-130,30,-50,0],[60,0],[130,40,120,200]],'#8a5a35');
  for(const q of[-1,1]){P([[q*44,-48],[q*100,-60,q*104,-112],[q*70,-92,q*28,-70]],'#f4ead2',5);P([[q*48,-30],[q*112,-44,q*108,-8],[q*76,6,q*46,-8]],'#74482a',5)}
  P([[-50,-60],[0,-84,50,-60],[58,0,42,50],[0,70,-42,50],[-58,0,-50,-60]],'#9c6840');P([[-22,-72],[-4,-40,4,-34],[14,-50,24,-72]],'#5f3a20',4);
  for(const q of[-1,1]){E(q*26,-18,11,12,'#fff',4);E(q*26+lk*5,-16,6,7,INK,0);P([[q*26-13,-28],[q*26+13,-28]],null,5,INK,false)}
  const r=m>.1?0:sin(T*7)*5;E(r*.6,44,44,28+m*8,'#e9b99a',5);E(-16+r*.6,36,5,6,INK,0);E(16+r*.6,36,5,6,INK,0);
  if(m>.1)E(0,60,15,6+m*13,'#5a1420',4);else{P([[-16+r,56],[r,62,18+r,56]],null,4,INK,false);P([[14+r,58],[44+r,66,60+r,50]],null,4,'#d9b84e',false)}g.restore()}
/* asino con cavalca() sopra */
function asino(x,y,ph,amp,su,vel){g.save();g.translate(x,y+-Math.abs(sin(ph))*16*amp);g.rotate(sin(ph*1)*.05*amp);g.lineCap=g.lineJoin='round';
  const z=(px,h,c)=>{const fx=px+sin(h)*52*amp,fy=-Math.max(0,cos(h))*34*amp;P([[px,-96],[(px+fx)/2+10,-50,fx,fy]],null,17,INK,false);P([[px,-96],[(px+fx)/2+10,-50,fx,fy]],null,8,c,false)};
  z(-74,ph+PI*.9,'#6f6a70');z(66,ph+.5,'#6f6a70');
  P([[-100,-134],[-140,-120,-138,-70-vel*30]],null,7,INK,false);
  P([[-104,-120],[-100,-172,0,-160],[70,-166,96,-150],[120,-90,70,-84],[-60,-76],[-108,-80,-104,-120]],'#938d95');
  z(-60,ph,'#938d95');z(80,ph+PI*.9+.5,'#938d95');
  P([[-42,-164],[0,-156,36,-164],[42,-110],[0,-102,-46,-110]],'#c8452f',5);su&&su();
  P([[66,-150],[104,-230,132,-246],[190,-238,206,-200],[200,-178,172,-184],[134,-178,104,-110]],'#938d95');
  for(const q of[0,20])P([[116+q,-240],[104+q-vel*36,-300+vel*20,124+q-vel*30,-314+vel*26],[140+q,-280,136+q,-242]],q?'#a39da5':'#7d7780',5);
  E(188,-196,20,17,'#e5dfe2',4);E(196,-200,3,4,INK,0);E(152,-222,9,10,'#fff',4);E(155,-221,5,5,INK,0);if(vel>.4){P([[176,-182],[188,-172,202,-184]],'#fff',4);E(172,-176+sin(T*30)*3,7,12,'#f0646e',3)}g.restore()}
/* neve in primo piano */
function neve(n,v=1,vx=-500){g.setTransform(K,0,0,K,0,0);g.fillStyle='#fff';for(let i=0;i<n;i++){const d=.5+rnd(i)*1.6,x=((rnd(i+7)*W*1.2+T*vx*d*v)%(W*1.2)+W*1.2)%(W*1.2)-W*.1,y=((rnd(i+31)*H+T*330*d*v)%H);g.globalAlpha=.5+.5*rnd(i+3);g.beginPath();g.ellipse(x,y,5*d,2.6*d,-.5,0,2*PI);g.fill()}g.globalAlpha=1}
/* ---- scenografie ---- */
function notte(){cielo('#0b1030','#26306e','#54488c');piano(.25);stelle(120);cometa(-400,-600,1.15);piano(.5);P([[-2200,60],[-900,-210,-200,-60],[500,-260,1200,-40],[1800,-160,2400,60],[2400,900],[-2200,900]],'#1d2350',0);piano(1);P([[-2600,0],[2600,0],[2600,900],[-2600,900]],'#151936',0)}
function stalla(){P([[-470,0],[-470,-300],[50,-300],[50,0]],'#5a3b22',8);for(let i=0;i<6;i++)P([[-470+i*87,-300],[-470+i*87,0]],null,4,'#3a2414',false);
  P([[-540,-280],[-210,-500],[120,-280],[104,-254],[-210,-462],[-524,-254]],'#c99a4b',8);P([[-470,-292],[-210,-462],[50,-292]],'#472d18',6);
  alone(-330,-180,170,'#ffc45e',.5);B(-380,-230,100,86,6,'#ffcf6b',8);P([[-330,-230],[-330,-144]],null,6,INK,false);P([[-380,-187],[-280,-187]],null,6,INK,false);
  const b=Math.max(...[.08,.27,.46].map(k=>T>k&&T<k+.12?1-(T-k)/.12:0));g.save();g.translate(b*-5,0);B(-130,-232,140,232,4,'#8a5a30',8);for(const x of[-84,-38])P([[x,-228],[x,-4]],null,4,'#54341a',false);E(-14,-112,7,7,'#d9b84e',4);g.restore();if(b>0)for(let i=0;i<5;i++)P([[20,-190+i*30],[20+30*(1-b)+20,-200+i*34]],null,4,'#ffe9a0',false)}
function interno(){cielo('#3a2312','#6a3f1e');piano(.7);for(let i=-9;i<10;i++)B(i*118-58,-700,112,820,4,i%2?'#5f3b1f':'#68421f',4,'#3a2312');piano(1);alone(60,-330,620,'#ffb84d',.55);P([[-1400,0],[1400,0],[1400,700],[-1400,700]],'#3d2614',0);for(let i=0;i<60;i++)P([[i*40-1200,6+rnd(i)*40],[i*40-1170+rnd(i+3)*30,-8+rnd(i)*40]],null,5,'#d9b457',false);
  P([[240,-620],[240,-420]],null,4,INK,false);g.save();g.translate(240,-420);g.rotate(sin(T*2)*.1);B(-22,0,44,56,8,'#ffdf8a');fiamma(0,48,.5);g.restore()}
const guardia=(x,o)=>omo(Object.assign({x,y:0,f:-1,k:'guardia',c:'#a3261f',br:.9,sm:-.6},o));
const famiglia=(x,y,ph,amp,vel,lkM,lkG,gx=-300)=>{const mG=bocca('giuseppe'),mM=bocca('maria');
  omo({x:x+gx,y,s:1.02,k:'giuseppe',c:'#b98a4e',w:ph*1.1,amp,lk:lkG,m:mG,seme:2,lean:vel*.18,cinta:'#6b3f1e',aR:amp>.6?null:[.9,.5],brAlt:vel*5,mano:bastone});
  asino(x,y,ph,amp,()=>omo({x:-8,y:-72,s:.94,k:'maria',c:'#dfe9ff',noG:1,lk:lkM,m:mM,seme:5,br:-.5,brAlt:3,aL:[-.3,1.2],aR:[.4,-1.3],mano:()=>{g.translate(-4,-6);bimbo()}}),vel)};
function deserto(v=0){cielo('#f2884b','#ffc56e','#ffe9ad');piano(.12);alone(330,-330,420,'#fff1b8',.9);E(330,-330,92,92,'#fff6d6',0);piano(.3);for(const[x,s]of[[-520,1],[-230,.6],[760,.8]]){P([[x-230*s,40],[x,-300*s],[x+230*s,40]],'#d98b4c',0);P([[x,-300*s],[x+230*s,40],[x+60*s,40]],'#b86a3a',0)}
  piano(.6);P([[-4200,20],[-2600,-150,-1500,-10],[-700,-150,200,-10],[1200,-170,2000,0],[3000,-120,4200,20],[4200,900],[-4200,900]],'#e6a35a',0);piano(1);P([[-5200,0],[5200,0],[5200,1200],[-5200,1200]],'#f0bb70',0);for(let i=0;i<70;i++){const x=i*140-4900;P([[x,40+rnd(i)*150],[x+50,30+rnd(i)*150,x+100,40+rnd(i)*150]],null,5,'#d99a52',false)}}
const squadra=(t,x,y,s,o={},n=5)=>{for(let i=0;i<n;i++)omo(Object.assign({x:x+i*88*s,y:y+(i%2)*16*s,s:s*(i%2?1.04:.97),k:'cap',c:col[t],seme:i+t*5,w:T*9+i*1.7,amp:.6,br:t<2?.7:0,sm:.7,lk:[.8,.1]},typeof o==='function'?o(i):o))};
/* ---- le inquadrature: [inizio, fine, disegno(t,k)] ---- */
const Q=[
/* 1 STALLA. Dalla stella alla porta */
[0,2.22,(t)=>{const k=io(sg(t,0,1.15)),q=sg(t,1.15,2.22);cam(mix(-70,70,k)+q*20,mix(-700,-196,k),mix(.86,1.95,k)+q*.3,mix(.05,0,k));notte();stalla();const m=bocca('guardia'),bus=t<.62?(sin(t*33)>0?1.75:1.3):1.1;
  guardia(290,{lk:[.8,0],seme:3,mano:lancia,aR:[.3,.9],brAlt:-3});guardia(112,{m,lk:[.9,-.05],seme:1,lean:m*.06,aR:[bus,bus+.35],aL:[-.9,-2.4],manoL:()=>{P([[0,30],[0,-40]],null,9,'#6b4a2a',false);fiamma(0,-40,.9)}});vign(.6)}],
/* Giuseppe in primo piano */
[2.22,3.78,(t)=>{const k=sg(t,2.22,3.78);cam(mix(22,10,k),-180,mix(3.9,4.6,io(k)));interno();const m=bocca('giuseppe'),pan=sg(t,2.22,2.42);
  omo({x:0,y:0,k:'giuseppe',c:'#b98a4e',m,lk:[t<3.5?.85:mix(.85,-.6,sg(t,3.5,3.65)),-.05],ap:1.15,pup:.8,brAlt:8*out(pan),br:-.7,sm:.5,giu:mix(-9,0,out(pan)),aR:[1.2,2.5+sin(t*9)*.08],seme:2});
  for(let i=0;i<2;i++){const d=(t*1.1+i*.5)%1;g.globalAlpha=1-d;P([[46+i*5,-236+d*54],[38+i*5,-220+d*54,46+i*5,-214+d*54],[54+i*5,-220+d*54,46+i*5,-236+d*54]],'#8fd3ff',2.5)}g.globalAlpha=1;vign(.5)}],
/* il pianto: Maria culla */
[3.78,4.7,(t)=>{const k=out(sg(t,3.78,4.0));cam(mix(-120,-352,k),-158,3.4+sg(t,3.8,4.7)*.6,.03,k<1?0:7);interno();
  omo({x:-360,y:0,k:'maria',c:'#dfe9ff',lk:[sin(t*14)*.9,.1],ap:1.25,pup:.7,brAlt:8,br:-.8,o:1,aL:[-.3,1.2],aR:[.4,-1.3],seme:5,tilt:sin(t*12)*.05,mano:()=>{g.translate(-4,-6);g.rotate(sin(t*24)*.16);bimbo()}});
  for(let i=0;i<6;i++){const a=-1.5+i*.5,r=62+((t*3+i*.3)%1)*34;P([[-350+sin(a)*r,-104-cos(a)*r*.8],[-350+sin(a)*(r+16),-104-cos(a)*(r+16)*.8]],null,5,'#fff3c4',false)}vign(.5)}],
/* Giuseppe e il bue */
[4.7,6.5,(t)=>{const k=sg(t,4.7,6.5),mu=t>6.12?sin(PI*sg(t,6.12,6.5+.2)):0,gira=sg(t,5.95,6.1);cam(mix(112,126,k),-178,mix(2.2,2.75,io(k)));interno();
  bue(220,-150+mix(60,0,out(sg(t,4.7,5.05))),1,mu,t<5.2?-1:mix(-1,0,sg(t,5.3,5.5)));
  omo({x:0,y:0,k:'giuseppe',c:'#b98a4e',m:bocca('giuseppe'),lk:[t<5.95?mix(.1,.85,sg(t,4.75,4.9)):mix(.85,0,gira),0],ap:1.05,brAlt:5,br:-.4,sm:mix(.3,1,gira),bw:mix(13,17,gira),aR:[1.25,1.75],aL:[-.3,.4],seme:2});vign(.5)}],
/* 2 DESERTO. Fuga al galoppo */
[6.5,7.1,(t)=>{const u=t-6.5,x=u*1700;cam(x-70,-190,1.45,-.03,9);deserto();for(let i=0;i<9;i++){const d=(t*3+i*.21)%1;g.globalAlpha=.75*(1-d);E(x-150-d*260-i*9,-18-d*60*rnd(i),22+d*56,16+d*42,'#fbe0ae',0)}g.globalAlpha=1;famiglia(x,0,t*24,1,1,[.9,0],[.9,0],-330);
  g.setTransform(K,0,0,K,0,0);for(let i=0;i<12;i++){const y=rnd(i)*H,q=((rnd(i+4)*2400-t*5200)%2400+2400)%2400-400;P([[q,y],[q+240,y]],null,4,'#fff6d688',false)}}],
/* Maria: «Ci stanno seguendo.» */
[7.1,8.28,(t)=>{const k=sg(t,7.1,8.28),x=t*70;cam(x+6,-236,mix(3.1,3.7,io(k)));deserto();famiglia(x,0,t*6,.4,0,[mix(.6,-1,io(sg(t,7.15,7.5))),0],[.6,0],-330)}],
/* Giuseppe: «Chi?» */
[8.28,8.95,(t)=>{const x=t*70;cam(x-318,-178,4);deserto();famiglia(x,0,t*6,.4,0,[-.8,0],[mix(.2,.95,out(sg(t,8.28,8.42))),-.2],-330)}],
/* «Tutti.» e la camera scopre le squadre */
[8.95,10.35,(t)=>{const x=t*70,k=io(sg(t,9.36,9.98));cam(mix(x+6,x-840,k),mix(-236,-250,k),mix(3.8,.6,k));deserto();
  const al=t>9.9?1:0;[[0,-2060,0,1],[2,-1640,-26,1],[1,-1220,0,1],[3,-800,-26,1]].forEach(([q,px,y,s])=>{squadra(q,x+px,y,s,i=>al&&i===2?{aR:[2.6,2.8+sin(t*26)*.45],sm:1,bw:17}:{},4)});
  famiglia(x,0,t*6,.4,0,[mix(-1,0,sg(t,9,9.15)),0],[.9,0],-330)}],
/* 3 JOE GAETA dal basso */
[10.35,12.95,(t)=>{const k=sg(t,10.35,12.95),m=bocca('joe'),l=[10.38,10.5,11.75].some(q=>t>q&&t<q+.07),col1=out(sg(t,12.7,12.95));cam(mix(0,10,k),mix(-250,-214,io(k)),mix(1.15,3.3,io(k)),mix(-.09,.05,k),4+m*16);
  cielo(l?'#dfe9ff':'#0c1440',l?'#b8ccff':'#33549a',l?'#fff':'#9fc4ee');piano(.3);P([[-1300,200],[-900,-260],[-700,-90],[-380,-420],[-60,0],[300,-360],[560,-80],[900,-300],[1400,200]],'#2d4a8c',0);
  if(l){piano(.4);P([[260,-900],[190,-560],[250,-570],[170,-240]],null,12,'#fff',false)}
  piano(1);P([[-420,900],[-190,60],[-110,20],[-60,0],[80,0],[140,30],[230,90],[460,900]],'#e8f3ff',7);P([[-60,0],[80,0],[40,120],[-20,90]],'#bcd9f5',0);alone(98,-330,330,'#8fe0ff',.4+m*.5+col1);
  omo({x:0,y:0,k:'joe',c:'#22358a',mantello:'#16245f',m:Math.min(1,m*1.25),bw:17,br:1.2,ap:.95,sm:.8,lk:[sin(t*2)*.4,.15],aL:[-1.5-m*.4,-2.4-m*.5+sin(t*20)*.05],aR:[mix(1.3,2.2,m*.5+col1),mix(2,2.7,m)],seme:4,mano:()=>{P([[0,-120],[0,90]],null,9,'#5d4632',false);alone(0,-134,90,'#aef0ff',.9);P([[0,-172],[20,-134],[0,-104],[-20,-134]],'#c8f6ff',5)}});
  neve(110,1.3,-900);vign(.55);if(col1>0)velo('#e9fbff',col1)}],
/* i maestri nel ghiaccio */
[12.95,14.55,(t)=>{const k=io(sg(t,12.95,13.5));cam(mix(-330,122,k),mix(-150,-182,k),mix(1.35,3.2,k)+sg(t,13.5,14.55)*.5);ghiacciaia(t,0);neve(40,.6,-260);vign(.4);velo('#e9fbff',1-sg(t,12.95,13.2))}],
/* la porta */
[14.55,15.1,(t)=>{const k=sg(t,14.55,14.8);cam(770,-186,1.9+k*.15,0,t>14.8?14*(1-sg(t,14.8,15)):0);ghiacciaia(t,k*k);neve(k<1?60:14,k<1?1:.3,-500);vign(.4)}],
/* 4 NASCONDIGLIO: porta sfondata */
[15.1,15.52,(t)=>{const k=out(sg(t,15.1,15.4));cam(0,-170,mix(1.95,1.6,k),0,26*(1-k));rifugio();alone(0,-170,900,'#ffe6a6',.75*k);g.globalAlpha=.35*k;P([[-100,-300],[100,-300],[560,360],[-560,360]],'#ffe6a6',0);g.globalAlpha=1;B(-112,-300,224,300,0,'#fff3cf',9);
  for(let i=0;i<4;i++)omo({x:[-54,52,-4,96][i]*mix(.8,1.5,k),y:[0,4,26,-6][i]+k*30,s:mix(.95,1.12,k),k:'cap',c:VW,w:t*20+i,amp:.8,br:.9,ap:1.1,o:1,seme:i,f:i===3?-1:1});
  for(const s of[-1,1]){g.save();g.translate(s*112,-150);g.rotate(s*k*1.15);g.translate(s*k*250,k*20);B(s<0?0:-112,-150,112,300,4,'#7a4c28',8);g.restore()}
  for(let i=0;i<12;i++){const a=rnd(i)*PI,r=k*(180+rnd(i+5)*330);g.save();g.translate(cos(a)*r,-160-sin(a)*r*.6+k*k*80);g.rotate(i+k*6);B(-22,-5,44,10,2,'#a06a3a',4);g.restore()}}],
/* dal fondo della culla */
[15.52,17.62,(t)=>{const k=sg(t,15.52,17.62),mA=bocca('a'),mB=bocca('b'),v=sg(t,16.62,16.8),z=sg(t,17.45,17.62);cam(mix(-70,80,io(sg(t,16.5,16.95)))+z*z*700,-20,1.16+k*.16,mix(-.05,.05,k),0);
  cielo('#2b1a10','#6b4322');piano(.6);for(let i=-7;i<8;i++)P([[i*210,-900],[i*60,900]],null,16,'#3a2314',false);alone(0,-360,760,'#ffd98a',.6);piano(1);
  const en=i=>out(sg(t,15.5+i*.07,15.78+i*.07)),vis=(x,y,s,o,e)=>{g.save();g.translate(x,y+(1-e)*560);g.scale(s,s);g.lineCap=g.lineJoin='round';P([[-30,38],[-96,70,-118,330],[118,330],[96,70,30,38]],VW,5);testa(Object.assign({k:'cap',c:VW},o));g.restore()};
  vis(-470,20,2,{lk:[.6,.8],ap:1,seme:7,o:1,tilt:.16,brAlt:4},en(2));vis(500,10,2.05,{lk:[mix(-.6,.95,sg(t,17.2,17.35)),mix(.8,0,v)],ap:1,seme:8,sm:-.4,tilt:-.14},en(3));
  vis(-165,-10,2.75,{m:mA,lk:[mix(.05,.95,v),mix(.75,.1,v)],ap:1.08,br:-.5,brAlt:mix(6,1,v),sm:-.7,seme:1,tilt:-.05},en(0));
  vis(205,0,2.75,{m:mB,lk:[t>17.2?.95:mix(0,-.75,sg(t,16.65,16.8)),t>17.2?.1:.5],ap:t>17.2?1.25:.85,br:t>17.2?-.6:.7,brAlt:t>17.2?9:0,sm:-.2,seme:2,tilt:.06},en(1));
  g.setTransform(K,0,0,K,0,0);g.beginPath();g.rect(-40,-40,W+80,H+80);g.ellipse(W/2-z*z*900,H/2-30,760,430,0,0,2*PI,true);g.fillStyle='#7a4c28';g.fill('evenodd');g.lineWidth=16;g.strokeStyle=INK;g.beginPath();g.ellipse(W/2-z*z*900,H/2-30,760,430,0,0,2*PI);g.stroke();
  for(let i=0;i<44;i++){const a=i/44*2*PI,x=W/2-z*z*900+cos(a)*762,y=H/2-30+sin(a)*432;P([[x,y],[x-cos(a+rnd(i)-.5)*(50+rnd(i+2)*50),y-sin(a+rnd(i)-.5)*(50+rnd(i+2)*40)]],null,8,i%2?'#e3bd5c':'#c99a3e',false)}}],
/* lo scrigno */
[17.62,18.7,(t)=>{const k=sg(t,17.62,18.7),w=out(sg(t,17.62,17.85)),a=t>17.75?sin(t*70)*.022*sg(t,17.75,18.3):0,ap=out(sg(t,18.28,18.7));cam(mix(-700,0,w),mix(-110,-120,k),mix(1.5,2.7,k*k),0,sg(t,17.8,18.6)*10);rifugio();alone(0,-130,700,'#ffd35e',.25+.75*ap);
  g.save();g.rotate(a);P([[-120,-112],[120,-112],[112,0],[-112,0]],'#8a5228',8);for(const x of[-74,74])P([[x-11,-112],[x+11,-112],[x+10,0],[x-10,0]],'#d9a93a',5);
  g.save();g.translate(0,-112);g.globalAlpha=ap;P([[-112,0],[-420,-620],[420,-620],[112,0]],'#ffe9a0aa',0);g.globalAlpha=1;g.translate(-120,0);g.rotate(-ap*.42);P([[0,0],[4,-74,60,-80],[180,-80],[236,-74,240,0]],'#a3652f',8);for(const x of[46,194])P([[x-11,0],[x-11,-76],[x+11,-76],[x+11,0]],'#d9a93a',5);B(98,-16,44,40,7,'#f2c94c',6);E(120,2,5,6,INK,0);g.restore();g.restore();vign(.6);velo('#fff6d0',Math.pow(sg(t,18.4,18.7),2))}],
/* nero */
[18.7,99,(t)=>{g.setTransform(K,0,0,K,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);velo('#fff6d0',1-out(sg(t,18.7,19)));const k=out(sg(t,18.85,19.5));g.globalAlpha=k;g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font=`800 ${118}px ${FONT}`;g.letterSpacing='-4px';g.fillText('Aprite lo scrigno.',W/2,H/2+(1-k)*26);g.letterSpacing='0px';g.globalAlpha=1}]];
function ghiacciaia(t,ch){cielo('#6fa5d8','#cfe6f8');piano(.7);for(let i=-8;i<14;i++)P([[i*190,120],[i*190+20,-560],[i*190+170,-600],[i*190+188,120]],i%2?'#a9cfee':'#9cc5e8',4,'#7fb0da');piano(1);P([[-1500,0],[2200,0],[2200,700],[-1500,700]],'#eaf5fd',0);
  const kk=['uomo','donna','uomo','donna'],cc=['#5f8f4e','#b0506e','#c98b3a','#5b6fb5'],m=bocca('maestro');
  nomiB.forEach((n,i)=>{const x=-530+i*217*1,px=[-560,122,-330,-110][i]??x,parla=i===1;
    omo({x:px,y:-14,k:kk[i],c:cc[i],s:.98,m:parla?m:0,lk:parla?[t>13.3?.95:0,0]:[0,0],ap:parla?1:1.2,o:!parla,br:parla?-.6:-.3,brAlt:parla?5:8,sm:-.6,seme:parla?3:40+i,aL:parla?[-.4,-.2]:[-1.3,-2.5],aR:parla?[.4,.2]:[1.3,2.5],pelle:'#dcecff'});
    P([[px-92,0],[px-98,-130,px-84,-256],[px,-280,px+86,-254],[px+100,-120,px+92,0]],'#8fd0f566',7,'#4f9fd0');P([[px-66,-220],[px-72,-130]],null,10,'#ffffffcc',false);P([[px+52,-236],[px+70,-222]],null,9,'#ffffffcc',false);
    g.font=`800 26px ${FONT}`;const w=g.measureText(n).width+34;B(px-w/2,-40,w,42,10,'#fff',5);g.fillStyle=INK;g.textAlign='center';g.textBaseline='middle';g.fillText(n,px,-18)});
  /* porta a destra, con Joe */
  B(640,-300,190,300,4,'#1a2a66',10);if(ch<1){stelleFisse()}g.save();g.translate(830,0);g.scale(mix(.22,1,ch),1);B(-190,-300,190,300,4,'#b5763d',9);for(const x of[-130,-64])P([[x,-296],[x,-4]],null,5,'#7a4c28',false);E(-160,-140,9,9,'#f2c94c',5);g.restore();
  omo({x:mix(905,880,ch),y:8,f:-1,k:'joe',c:'#22358a',lk:[mix(.4,-.2,ch),0],br:-.8,brAlt:4,sm:-.5,ap:1,aR:[1.4,1.5],aL:[-.3,-.1],seme:4})}
const stelleFisse=()=>{for(let i=0;i<16;i++)E(655+rnd(i)*160,-285+((rnd(i+8)*270+T*200)%270),4,4,'#fff',0)};
function rifugio(){cielo('#1c120c','#3b2415');piano(1);for(let i=-9;i<10;i++)B(i*130,-760,124,760,3,i%2?'#3a2415':'#432a18',4,'#24160c');P([[-1700,0],[1700,0],[1700,800],[-1700,800]],'#2b1a0f',0);for(let i=0;i<50;i++)P([[i*50-1250,10+rnd(i)*110],[i*50-1215,2+rnd(i)*110]],null,5,'#b08a3c',false)}
let FONT='sans-serif';
function sub(t){const r=R.find(r=>t>=r.t-.04&&t<r.t+r.d+.06);if(!r||t>=18.7)return;g.setTransform(K,0,0,K,0,0);g.font=`800 54px ${FONT}`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=14;g.strokeStyle='#000';g.strokeText(r.txt,W/2,H-82);g.fillStyle='#fff';g.fillText(r.txt,W/2,H-82)}
function disegna(cv,t){g=cv.getContext('2d');K=cv.width/W;T=t;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.lineCap=g.lineJoin='round';const q=Q.find(q=>t>=q[0]&&t<q[1])||Q[Q.length-1];g.save();q[2](t);g.restore();sub(t)}
return{DUR,TAGLI,disegna,prepara(){const cs=getComputedStyle(document.documentElement);col=T4.map(t=>cs.getPropertyValue('--t'+t).trim()||'#888');VW=col[ordine(calc())[0]];nomiB=BOSS.map(esc);FONT=getComputedStyle(document.body).fontFamily}}})();
function film(){stopFilm();tinte();FILM.prepara();const d=document.createElement('div');d.id='film';d.innerHTML='<canvas role="img" aria-label="Cortometraggio"></canvas>';document.body.appendChild(d);filmOn=true;
  const cv=d.firstChild,misura=()=>{const k=Math.min(innerWidth/16,innerHeight/9),q=Math.min(2,devicePixelRatio||1);cv.style.width=k*16+'px';cv.style.height=k*9+'px';cv.width=Math.min(2560,Math.round(k*16*q));cv.height=Math.round(cv.width*9/16)};misura();d._misura=misura;addEventListener('resize',misura);
  /* l'orologio è l'audio; se il browser lo blocca si va avanti muti */
  const c=ac();let src=null,t0=0,off=0,ok=false,ult=0,base=0,da=performance.now();
  const parti=o=>{if(src)try{src.stop()}catch(e){}if(!filmBuf||o>=FILM.DUR-.05){ok=false;return}src=c.createBufferSource();src.buffer=filmBuf;src.connect(uscita());t0=c.currentTime+.02;off=o;src.start(t0,o);ok=true};
  filmAu={pause(){if(src)try{src.stop()}catch(e){}}};
  (async()=>{try{filmBuf=filmBuf||await decodifica(Uint8Array.from(atob(CORTO.audio),x=>x.charCodeAt(0)).buffer)}catch(e){}if(filmOn&&d.isConnected)parti(ult)})();
  const ora=()=>{const p=performance.now();if(ok&&c.state==='running'){const t=off+Math.max(0,c.currentTime-t0-(c.outputLatency||0));base=t;da=p;if(t>=FILM.DUR-.05)ok=false;return t}return base+(p-da)/1000};
  const giro=()=>{if(!filmOn)return;FILM.disegna(cv,d._fermo??(ult=ora()));filmRaf=requestAnimationFrame(giro)};
  d._avanti=()=>{const n=FILM.TAGLI.find(x=>x>ult+.05);if(n==null)return;ult=base=n;da=performance.now();parti(n)};d._ora=()=>[ult,ok,c.state];
  giro()}
function stopFilm(){filmOn=false;cancelAnimationFrame(filmRaf);if(filmAu){filmAu.pause();filmAu=null}document.querySelectorAll('#film').forEach(x=>{removeEventListener('resize',x._misura);x.remove()})}
