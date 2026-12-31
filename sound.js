// Ήχος V8 που συντίθεται στον browser: παλμοί καύσης, σωλήνες εξαγωγής, συντονισμοί. Χωρίς αρχεία ήχου.
const SND=(()=>{
let ctx,out,eng,lp,src=[],on=true,cur=1000,hold=0,last=0,timers=[];
const BASE=[1400,3300,6400];
function loop(c,rpm,cycles){ // κλειστή λούπα: τα φίλτρα κάνουν δύο γύρους, κρατάμε τον δεύτερο
  const sr=c.sampleRate,cyc=sr*120/rpm,n=Math.round(cyc*cycles),x=[new Float32Array(n),new Float32Array(n)];
  const amp=[1,.8,.94,.7,1.05,.76,.9,.84],jit=[0,.012,-.008,.016,-.01,.006,-.014,.009],tau=sr*(rpm>5000?.00055:rpm>2500?.0008:.0012);
  for(let k=0;k<cycles;k++)for(let i=0;i<8;i++){
    const at=(k+(i+jit[i]+(Math.random()-.5)*.012)/8)*cyc,a=amp[i]*(.94+Math.random()*.12),b=x[i%2],L=tau*12|0;
    for(let s=0;s<L;s++){const t=s/tau;b[((at|0)+s+n)%n]+=a*(t*Math.exp(1-t)-.32*(t/3)*Math.exp(1-t/3)+(Math.random()-.5)*.55*Math.exp(-t/2.6))}}
  const y=new Float32Array(n);
  x.forEach((e,b)=>{const D=Math.round(sr*(b?.0052:.0041)),d=new Float32Array(D);let p=0,q=0;
    for(let r=0;r<2;r++)for(let s=0;s<n;s++){const f=d[q];p+=.42*(f-p);const v=e[s]-.58*p;d[q]=v;q=(q+1)%D;if(r)y[s]+=v}});
  for(const[f,g,Q]of[[120,5,1.1],[260,6,1.4],[560,7,1.6],[1250,6,1.5],[2700,4,1.2]]){
    const A=10**(g/40),w=2*Math.PI*f/sr,al=Math.sin(w)/(2*Q),a0=1+al/A,b0=(1+al*A)/a0,b1=-2*Math.cos(w)/a0,b2=(1-al*A)/a0,a2=(1-al/A)/a0;let x1=0,x2=0,y1=0,y2=0;const o=y.slice();
    for(let r=0;r<2;r++)for(let s=0;s<n;s++){const v=b0*o[s]+b1*x1+b2*x2-b1*y1-a2*y2;x2=x1;x1=o[s];y2=y1;y1=v;if(r)y[s]=v}}
  let m=0,e=0;for(const v of y)m+=v/n;for(const v of y)e+=(v-m)**2/n;e=Math.sqrt(e);
  const buf=c.createBuffer(1,n,sr),o=buf.getChannelData(0);for(let s=0;s<n;s++)o[s]=Math.tanh((y[s]-m)/e*1.35)*.5;return buf}
function build(c){ctx=c;src=[];cur=1000;
  const comp=c.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=5;out=c.createGain();out.gain.value=on?.8:0;out.connect(comp).connect(c.destination);
  eng=c.createGain();eng.gain.value=0;lp=c.createBiquadFilter();lp.type="lowpass";lp.frequency.value=1200;lp.Q.value=.6;
  const hp=c.createBiquadFilter();hp.type="highpass";hp.frequency.value=48;lp.connect(hp).connect(eng).connect(out);
  BASE.forEach((r,i)=>{const s=c.createBufferSource(),g=c.createGain();s.buffer=loop(c,r,[12,26,48][i]);s.loop=true;g.gain.value=0;s.connect(g).connect(lp);s.start();src.push([s,g])})}
function rpm(r,tc=.05,t=ctx.currentTime){cur=r;const u=(a,b)=>Math.min(1,Math.max(0,(r-a)/(b-a))),m1=u(1900,2900),m2=u(4300,5600);
  [Math.cos(m1*Math.PI/2),Math.sin(m1*Math.PI/2)*Math.cos(m2*Math.PI/2),Math.sin(m2*Math.PI/2)].forEach((w,i)=>{src[i][1].gain.setTargetAtTime(w,t,tc);src[i][0].playbackRate.setTargetAtTime(r/BASE[i],t,tc)});
  lp.frequency.setTargetAtTime(1500+r*1.05,t,tc)}
const vol=(v,tc,t=ctx.currentTime)=>eng.gain.setTargetAtTime(v,t,tc);
function clear(){timers.forEach(clearTimeout);timers=[];const t=ctx.currentTime;for(const p of[eng.gain,lp.frequency,...src.flatMap(([s,g])=>[g.gain,s.playbackRate])]){const v=p.value;p.cancelScheduledValues(t);p.setValueAtTime(v,t)}}
function burst(t,f,q,len,g){const n=ctx.sampleRate*len|0,b=ctx.createBuffer(1,n,ctx.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.exp(-6*i/n);
  const s=ctx.createBufferSource(),bp=ctx.createBiquadFilter(),a=ctx.createGain();s.buffer=b;bp.type="bandpass";bp.frequency.value=f;bp.Q.value=q;a.gain.value=g;s.connect(bp).connect(a).connect(out);s.start(t)}
const pop=(t,g)=>{burst(t,150+Math.random()*90,.7,.13,g*2.2);burst(t,900+Math.random()*700,.8,.05,g)};
const ready=()=>ctx&&(ctx.state=="running"||ctx.offline);
const api={
  build,
  unlock(){if(!on)return;try{if(!ctx)build(new(window.AudioContext||window.webkitAudioContext)());if(ctx.state!="running")ctx.resume()}catch{}},
  set(v){on=v;if(ctx)out.gain.setTargetAtTime(v?.8:0,ctx.currentTime,.03)},
  // μαρσάρισμα στην εκκίνηση
  blip(n=1){if(!ctx||!on)return;clear();const t=ctx.currentTime;vol(.5,.04);for(let i=0;i<n;i++){rpm(5600,.09,t+i*.55);rpm(1100,.16,t+i*.55+.26)}hold=t+n*.55+.2;if(n>1)vol(0,.35,t+n*.55+.35)},
  // όσο τρέχει ο χρόνος, v από 0 ως 1
  run(v){if(!ready())return;const t=ctx.currentTime;if(t<hold||t-last<.045)return;last=t;rpm(1050+v*7900,.06);vol(.3+.32*v,.08)},
  // σωστή: ανέβασμα ταχύτητας
  up(){if(!ready())return;clear();hold=0;const t=ctx.currentTime,r=Math.max(cur,3800);vol(.6,.01);rpm(r+900,.05);const s=t+.17;
    vol(.04,.008,s);burst(s,2100,3,.05,.5);burst(s+.05,3100,4,.035,.35);pop(s+.03,.55);
    vol(.62,.012,s+.085);rpm(r*.62,.03,s+.06);rpm(r*.62+1500,.35,s+.14);vol(0,.3,s+.75);rpm(1200,.4,s+.75)},
  // λάθος: αφήνει το γκάζι, σκάσιμο στην εξάτμιση
  down(){if(!ready())return;clear();hold=0;const t=ctx.currentTime;rpm(900,.42);vol(.3,.12);[.16,.27,.33,.49,.62].forEach((d,i)=>pop(t+d+Math.random()*.03,.75-.1*i));vol(0,.28,t+.8)},
  // τέλος χρόνου: χτυπάει στον κόφτη και σβήνει
  limit(){if(!ready())return;clear();hold=0;const t=ctx.currentTime;rpm(8900,.02);for(let i=0;i<9;i++){vol(.08,.008,t+i*.075);vol(.62,.008,t+i*.075+.038)}pop(t+.7,.8);rpm(850,.35,t+.7);vol(0,.3,t+.95)},
  stop(){if(!ctx)return;clear();vol(0,.08)}};
document.addEventListener("visibilitychange",()=>{if(ctx&&!ctx.offline)document.hidden?ctx.suspend():on&&ctx.resume()});
return api})();
