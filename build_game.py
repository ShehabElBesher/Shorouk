import json
import os

with open('f:/Shorouk/game/assets/textures_b64.json', 'r') as f:
    b64 = json.load(f)

html_template = '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<title>لايف شروق 🌅</title>
<meta name="description" content="لعبة تفاعلية ثلاثية الأبعاد - عيش أجواء لايف الصبح والتفاعل مع شروق!">
<meta name="theme-color" content="#5b3b8c">
<meta property="og:title" content="لايف شروق 🌅">
<meta property="og:description" content="لعبة تفاعلية ثلاثية الأبعاد - عيش أجواء لايف الصبح والتفاعل مع شروق!">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/og-cover.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="لايف شروق 🌅">
<meta name="twitter:description" content="لعبة تفاعلية ثلاثية الأبعاد - عيش أجواء لايف الصبح والتفاعل مع شروق!">
<meta name="twitter:image" content="assets/og-cover.jpg">
<link rel="icon" type="image/png" href="assets/smile.png">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;800;900&display=swap" rel="stylesheet">
<style>
:root{--ink:#23142e;--peach:#ffd9b8;--rose:#ff5d8f;--gold:#ffc83d;--card:#fff9f4;--dark:#1c1024}
*{box-sizing:border-box;margin:0;padding:0;user-select:none;-webkit-tap-highlight-color:transparent}
html,body{height:100%;overflow:hidden;font-family:'Cairo',Tahoma,sans-serif;color:var(--ink);background:#ffb98a}
#sky{position:fixed;inset:0;background:linear-gradient(#5b3b8c 0%,#ff7aa2 45%,#ffc27a 78%,#ffe6b0 100%);transition:background 1s ease}
canvas{position:fixed;inset:0;width:100%;height:100%;z-index:2}
#top{position:fixed;top:0;inset-inline:0;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.badge-live{background:#ff2d55;color:#fff;font-weight:900;padding:4px 14px;border-radius:99px;font-size:13px;letter-spacing:1px;box-shadow:0 3px 10px #ff2d5566;display:flex;align-items:center;gap:6px}
.badge-live::before{content:"";width:8px;height:8px;background:#fff;border-radius:50%;display:inline-block;animation:blink 1.2s infinite}
@keyframes blink{50%{opacity:.3}}
#bar-box{width:45%;max-width:240px;height:14px;background:#ffffff44;backdrop-filter:blur(6px);border-radius:99px;overflow:hidden;padding:2px;box-shadow:inset 0 1px 3px #0003}
#bar-box i{display:block;height:100%;width:0;background:linear-gradient(90deg,#ffbd3b,#ff6b8b);border-radius:99px;transition:width .35s cubic-bezier(.34,1.56,.64,1)}

#layer{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:4}
.cm{position:absolute;bottom:-70px;pointer-events:auto;cursor:pointer;background:#fffffff2;padding:10px 16px;border-radius:22px;font-weight:800;font-size:15px;box-shadow:0 6px 20px #00000033;animation:up 7.5s linear forwards;white-space:nowrap;display:flex;align-items:center;gap:8px;border:1.5px solid #ffffffaa;backdrop-filter:blur(8px)}
.cm.bad{background:#fff0f0f5;border-color:#ffb8b8;color:#b31435}
.cm.pop{animation:none;transform:scale(1.25);opacity:0;transition:.35s ease-out}
.cm.shatter{animation:none;transform:rotate(20deg) scale(.6);opacity:0;transition:.35s ease-out}
@keyframes up{to{transform:translateY(-105vh)}}

#nar{position:fixed;bottom:0;inset-inline:0;z-index:6;background:linear-gradient(transparent,#1a0e24f0 40%);padding:50px 20px 24px;color:#fff;font-size:17px;line-height:1.7;min-height:130px;text-align:center;text-shadow:0 2px 8px #0009}
#nar b{color:var(--gold);font-weight:900}

#card{position:fixed;inset:0;z-index:7;display:none;align-items:center;justify-content:center;background:#1a0e2477;backdrop-filter:blur(6px);padding:20px}
#card.on{display:flex}
#box{background:var(--card);border-radius:28px;padding:24px;width:min(92vw,430px);box-shadow:0 20px 50px #0008;border:2px solid #fff5ea;text-align:center}
#box h2{font-size:22px;margin-bottom:8px;font-weight:900;color:var(--ink)}
#box p{opacity:.8;margin-bottom:16px;font-size:15px;line-height:1.6}
.opt{display:block;width:100%;text-align:start;font:inherit;font-weight:800;background:#fff;border:2px solid #eed8c5;border-radius:18px;padding:13px 16px;margin-top:10px;cursor:pointer;color:var(--ink);transition:.2s}
.opt:hover,.opt:focus-visible{border-color:var(--rose);background:#fff2f6;transform:translateY(-2px)}
.gold{background:linear-gradient(135deg,#fff8db,#ffd778)!important;border:2px solid var(--gold)!important;box-shadow:0 6px 18px #ffc83d44}

#gift{position:fixed;top:16%;inset-inline:0;text-align:center;font-size:32px;font-weight:900;color:#fff;text-shadow:0 4px 16px #000a;z-index:6;opacity:0;transition:opacity .35s;pointer-events:none}

#start{position:fixed;inset:0;z-index:9;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;background:radial-gradient(circle at 50% 80%,#ffeaa0 0,#ff9c7a 30%,#d94e85 62%,#3b1c63 100%);color:#fff;text-align:center;padding:24px;overflow:hidden}
#start h1{font-size:clamp(48px,14vw,84px);font-weight:900;line-height:1.1;letter-spacing:-1px;background:linear-gradient(#fff,#ffe8b8);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 0 #7a1c5d88) drop-shadow(0 12px 28px #0006)}
#start .sub{font-size:18px;font-weight:600;max-width:360px;line-height:1.8;opacity:.95}
.chips{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;max-width:420px}
.chips span{background:#ffffff2b;border:1.5px solid #ffffff66;backdrop-filter:blur(8px);padding:8px 16px;border-radius:99px;font-weight:800;font-size:15px;box-shadow:0 4px 12px #0002}
#start button{font:inherit;font-weight:900;font-size:22px;border:0;border-radius:99px;padding:15px 50px;margin-top:8px;background:#fff;color:#c21d60;cursor:pointer;box-shadow:0 8px 0 #94174c,0 16px 32px #0005;animation:pulse 1.8s ease-in-out infinite}
#start button:active{transform:translateY(5px);box-shadow:0 3px 0 #94174c}
.fl{position:absolute;bottom:-40px;font-size:28px;opacity:.85;animation:fl 7s linear infinite}
@keyframes fl{to{transform:translateY(-110vh) rotate(25deg)}}
@keyframes pulse{50%{transform:scale(1.05)}}
</style>
</head>
<body>
<div id="sky"></div>
<div id="top">
  <div class="badge-live">LIVE</div>
  <div id="bar-box"><i></i></div>
</div>
<div id="layer"></div>
<div id="gift"></div>
<div id="nar"></div>
<div id="card"><div id="box"></div></div>

<div id="start">
  <h1>لايف شروق</h1>
  <p class="sub">شروق فتحت لايف الصبح 🌅<br>اضغط على التعليقات الحلوة عشان تضحك،<br>واضغط على المعاكسات عشان تعملها بلوك فوراً!</p>
  <div class="chips">
    <span>🌸 تعليق حلو = ضحكة جميلة</span>
    <span>😤 معاكسة = بلوك وعصبية</span>
    <span>🎁 إجابة صح = هدية</span>
  </div>
  <button id="go">ابدأ اللايف ☀️</button>
  <i class="fl" style="left:8%">🌸</i>
  <i class="fl" style="left:26%;animation-delay:-2s">❤️</i>
  <i class="fl" style="left:48%;animation-delay:-4s">✨</i>
  <i class="fl" style="left:72%;animation-delay:-1.5s">🌷</i>
  <i class="fl" style="left:88%;animation-delay:-5s">🥭</i>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
/* ===== نصوص اللعبة وتفاصيل الحوار ===== */
const TXT={
 intro:"أنا شهاب. الساعة بدري، والشمس لسه بتطلع… وهي فتحت لايف. التعليقات بتطلع على الشاشة: اضغط على الحلو منها تضحك، وعلى المعاكسات تعمل بلوك.",
 sweet:[
   "ماشاء الله جميلة 🌸",
   "ربنا يوفقك يا قمر 🤍",
   "الله يعينك يقلبي ✨",
   "صباح الخير يا فروله ☀️",
   "ضحكتك بتنوّر الدنيا كلها",
   "ربنا يحفظك ويسعدك 🌷",
   "أجمل لايف في اليوم كله",
   "ما شاء الله عليكي قمر 💫"
 ],
 bad:[
   "ممكن نتعرف؟ 😏",
   "رقمك إيه يا قمر؟",
   "ابعتي سناب بسرعة",
   "ردّي عليّا بقى متتأخريش"
 ],
 sweetSay:[
   "ضحكت… والله الدنيا نوّرت وضحكتها خطفت قلبي.",
   "بصّت على الكومنت الحلو وضحكت أجمل ضحكة في الدنيا.",
   "كلام حلو من ناس ذوق… يستاهل أجمل ابتسامة."
 ],
 badSay:[
   "اتعصبت عصبية مسكّرة… بلوك فوراً من غير تفكير!",
   "نظرة واحدة وبلوك! حد تاني عايز يجرّب عصبيتها؟ 😂",
   "بتتعصب بسرعة لما تضايق، بس عصبيتها تجنن."
 ],
 need:7,
 qs:[
  {
   q:"زائر جديد سأل: إنتي منين؟",
   hint:"ده أكتر سؤال بيتعاد كل شوية في كل لايف 😂",
   o:["من القمر 🌙","من كفر الزيات يا جماعة 😂","مش هقول لحد سر"],
   ok:1,
   good:"ردّت للمرة المليون بضحكة: من كفر الزيات يا جماعة!",
   bad:"لأ مش دي، هتفضل تتسأل لحد ما تجاوب صح! جرّب تاني."
  },
  {
   q:"كومنت جديد: رايحة فين الصبح بدري كده؟",
   hint:"الناس شايفة مواصلات، فطبعاً الفضول شغال 😂",
   o:["رايحة مشوار يا فضوليين 😂","رايحة أنام تاني","هقولكم بكرة في اللايف"],
   ok:0,
   good:"ضحكت وقالت: رايحة مشوار يا فضوليين! بس السؤال ده بيتكرر كل يوم.",
   bad:"الناس مش هتسكت بالسهولة دي! جرّب إجابة تانية."
  },
  {
   q:"سؤال أخير: بتردّي على الكومنتات ولا لأ؟",
   hint:"سؤال محتاج إجابة صريحة وواضحة 💕",
   o:["أكيد بردّ على الناس الحلوة المحترمة 💕","لأ، أنا مش بردّ خالص","بردّ بالبلوك بس 😈"],
   ok:0,
   good:"ابتسمت وقالت: أكيد بردّ على الناس الحلوة اللي تفرح القلب!",
   bad:"إجابة تنفع بس مش هي الصح هنا. جرّب تاني."
  }
 ],
 finalQ:"تعليق واحد منوّر وسط الكل… ومختلف عن الباقي 🌟",
 finalMsg:"من القاهرة. طول اليوم بفكر فيكي من بعيد، وبحترم إننا لسه منعرفش بعض. لو تسمحي، أنزل أعزمك على مانجا 🥭 والرد ليكي في كل الأحوال بكل حب واحترام.",
 yes:"أكيد 🥭 ونشرب مانجا سوا",
 maybe:"خليني أفكّر شوية 🤍",
 yesEnd:"ضحكت أجمل ضحكة وقالت أكيد! وده كان أحلى مشهد وأجمل نهاية 🥭🌅",
 maybeEnd:"قالت هتفكّر، وده حقها وكلامها في قمة الاحترام والذوق. وأنا مستني بكل هدوء 🤍"
};

const $=s=>document.querySelector(s);
const nar=$('#nar'),layer=$('#layer'),card=$('#card'),box=$('#box'),giftEl=$('#gift');
const say=t=>nar.innerHTML='<b>شهاب:</b> '+t;
const rnd=a=>a[Math.floor(Math.random()*a.length)];

/* ===== صور وتعبيرات شروق الحقيقية (Base64) ===== */
const FACE_B64 = ''' + json.dumps(b64) + ''';

/* ===== مشهد 3D (Three.js) ===== */
const R=new THREE.WebGLRenderer({antialias:true,alpha:true});
R.setPixelRatio(Math.min(devicePixelRatio,2));
document.body.insertBefore(R.domElement,$('#top'));
const sc=new THREE.Scene();
const cam=new THREE.PerspectiveCamera(46,1,.1,50);
cam.position.set(0,1.48,6.2);
cam.lookAt(0,1.35,0);

sc.add(new THREE.HemisphereLight(0xfff3e8,0x8b5b9c,1.1));
const dl=new THREE.DirectionalLight(0xffd5a5,.95);
dl.position.set(-2.5,4,5);
sc.add(dl);

const M=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.75},o));
const add=(p,g,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);p.add(o);return o};

// الشمس والسحب والخلفية
const sun=add(sc,new THREE.SphereGeometry(1.15,32,32),new THREE.MeshBasicMaterial({color:0xfff2ab}),-3.2,-1.2,-6);
for(let i=0;i<5;i++){
  const c=add(sc,new THREE.SphereGeometry(.7+Math.random()*.4,16,16),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.55}),-5+i*2.6,3+Math.random()*1.2,-5);
  c.scale.set(2.2,.7,.7);
}
add(sc,new THREE.CircleGeometry(9,48),M(0x56a8a2,{roughness:.4}),0,-1.35,0).rotation.x=-Math.PI/2;

// تجهيز تكستشرات التعبيرات
const texLoader=new THREE.TextureLoader();
const textures={};
for(const k in FACE_B64){
  textures[k]=texLoader.load(FACE_B64[k]);
  textures[k].minFilter=THREE.LinearFilter;
  textures[k].magFilter=THREE.LinearFilter;
}

// مجسم الشخصية
const girl=new THREE.Group();
sc.add(girl);

const navy=M(0x191826,{roughness:.85});
const ink=new THREE.MeshBasicMaterial({color:0x0e0a16,side:THREE.BackSide});
const outl=(m,k=1.04)=>{const o=new THREE.Mesh(m.geometry,ink);o.scale.copy(m.scale).multiplyScalar(k);o.position.copy(m.position);m.parent.add(o)};

// جسم العباية
const body=add(girl,new THREE.ConeGeometry(1,1.95,40),navy,0,.08,0);
outl(body,1.035);

// شال الكتف والحجاب
const drape=add(girl,new THREE.SphereGeometry(1,40,28),navy,0,.76,-.05);
drape.scale.set(1.15,.38,.85);
outl(drape,1.035);

// غطاء الرأس من الخلف
const shell=add(girl,new THREE.SphereGeometry(.90,48,40),navy,0,1.44,-.22);
shell.scale.set(1,1.08,.9);
outl(shell,1.03);

// صفيحة الوجه المنحنية ثلاثية الأبعاد
const faceGeo=new THREE.PlaneGeometry(1.48,1.60,32,32);
const pos=faceGeo.attributes.position;
for(let i=0;i<pos.count;i++){
  const px=pos.getX(i), py=pos.getY(i);
  pos.setZ(i, -(px*px*0.16 + (py-0.05)*(py-0.05)*0.11));
}
faceGeo.computeVertexNormals();

const faceMat=new THREE.MeshBasicMaterial({
  map:textures.neutral,
  transparent:true,
  side:THREE.DoubleSide,
  depthWrite:false
});
const facePlate=add(girl,faceGeo,faceMat,0,1.38,0.80);

// إطار الحجاب الدائري الأمامي
const rim=add(girl,new THREE.TorusGeometry(.65,.095,24,64),navy,0,1.38,.82);
rim.scale.set(1.0,1.06,.7);

// الأيدي
const skinMat=M(0xf3ceb2,{roughness:.6});
const hand=add(girl,new THREE.SphereGeometry(.17,16,16),skinMat,.95,.55,.7);
add(girl,new THREE.SphereGeometry(.17,16,16),skinMat,-.95,.45,.7);

// نظام التعبيرات والحالات
let mood='neutral',moodT=0;
let faceScaleTarget=1, faceScaleCur=1;

function setMood(m,ms=1800){
  mood=m;
  moodT=performance.now()+ms;
  faceScaleCur=1.06; // ارتداد لطيف عند تغير التعبير
  if(textures[m]){
    facePlate.material.map=textures[m];
    facePlate.material.needsUpdate=true;
  }
}

/* ===== تأثيرات بصرية ===== */
const fx=[];
function heart(c,s){
  const sh=new THREE.Shape();
  sh.moveTo(0,.25);
  sh.bezierCurveTo(0,.25,-.05,0,-.25,0);
  sh.bezierCurveTo(-.55,0,-.55,.35,-.55,.35);
  sh.bezierCurveTo(-.55,.55,-.35,.77,0,.95);
  sh.bezierCurveTo(.35,.77,.55,.55,.55,.35);
  sh.bezierCurveTo(.55,.35,.55,0,.25,0);
  sh.bezierCurveTo(.1,0,0,.25,0,.25);
  const g=new THREE.ExtrudeGeometry(sh,{depth:.18,bevelEnabled:false});
  g.center();
  g.rotateZ(Math.PI);
  const m=new THREE.Mesh(g,M(c,{roughness:.35}));
  m.scale.setScalar(s);
  return m;
}

function burst(n){
  for(let i=0;i<n;i++){
    const h=heart(rnd([0xff4d7d,0xff7aa2,0xff2d55,0xff9ebb]),.22+Math.random()*.2);
    h.position.set((Math.random()-.5)*2.2,1.8+Math.random()*.5,.9);
    sc.add(h);
    fx.push({m:h,vx:(Math.random()-.5)*.9,vy:1.2+Math.random(),life:2.2,spin:1.2});
  }
}

function steam(){
  for(let i=0;i<6;i++){
    const s=add(sc,new THREE.SphereGeometry(.12,12,12),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.85}),(i-2.5)*.32,2.8,.5);
    fx.push({m:s,vx:(Math.random()-.5)*.2,vy:1.1+Math.random()*.4,life:1.3,spin:0});
  }
}

function dropGift(i){
  let g=new THREE.Group();
  if(i===0){
    add(g,new THREE.SphereGeometry(.28,16,16),M(0xd81b4a),0,.25,0).scale.y=1.2;
    add(g,new THREE.CylinderGeometry(.03,.03,.7),M(0x2e8b57),0,-.2,0);
    const l=add(g,new THREE.SphereGeometry(.12,8,8),M(0x2e8b57),.14,-.15,0);
    l.scale.set(1.6,.4,.8);
  } else if(i===1){
    g=heart(0xff2d55,.75);
  } else {
    add(g,new THREE.TorusGeometry(.38,.14,12,24),M(0xd9831f),0,0,-.05);
    add(g,new THREE.SphereGeometry(.3,20,20),M(0xffc247),0,0,.05);
    [-1,1].forEach(s=>add(g,new THREE.SphereGeometry(.04,8,8),M(0x222),s*.1,.05,.32));
    add(g,new THREE.SphereGeometry(.07,8,8),M(0x222),0,-.05,.34);
  }
  g.position.set(1.5,4.5,1);
  sc.add(g);
  fx.push({m:g,vx:-.3,vy:-2.4,life:2.6,spin:2,floor:1.35});
}

function gift(i){
  dropGift(i);
  const n=["وردة حُمرة 🌹","قلب كبير ❤️","أسد الدعم 🦁"][i];
  giftEl.textContent='هدية اللايف: '+n;
  giftEl.style.opacity=1;
  setTimeout(()=>giftEl.style.opacity=0,1900);
}

function resize(){
  const w=innerWidth,h=innerHeight;
  R.setSize(w,h);
  cam.aspect=w/h;
  cam.position.z=w/h<.8?8.4:6.2;
  cam.updateProjectionMatrix();
}
addEventListener('resize',resize);
resize();

let t0=performance.now(),last=t0,sunY=-1.2;
R.setAnimationLoop(()=>{
  const now=performance.now(),dt=Math.min((now-last)/1000,.05);
  last=now;
  const t=(now-t0)/1000;
  
  if(mood!=='neutral'&&now>moodT){
    setMood('neutral',10000);
  }
  
  // ترطيب الحركة والارتداد للوجه
  faceScaleCur += (faceScaleTarget - faceScaleCur) * 0.12;
  facePlate.scale.set(faceScaleCur, faceScaleCur, 1);
  
  // حركات تفاعلية حسب المزاج
  if(mood==='smile' || mood==='laugh'){
    hand.position.y=.55+Math.sin(t*10)*.18;
    girl.position.y=Math.sin(t*2)*.04 + Math.abs(Math.sin(t*8))*.09;
    girl.rotation.z=Math.sin(t*2)*.02;
    facePlate.material.color.setRGB(1.0, 0.98, 0.98);
  } else if(mood==='angry'){
    girl.position.y=Math.sin(t*2)*.04;
    girl.rotation.z=Math.sin(t*38)*.035; // اهتزاز الغضب
    facePlate.material.color.setRGB(1.0, 0.86, 0.86); // تورد خفيف من الغضب
  } else {
    // neutral
    girl.position.y=Math.sin(t*2)*.04;
    girl.rotation.z=Math.sin(t)*.015;
    hand.position.y=.55;
    facePlate.material.color.setRGB(1.0, 1.0, 1.0);
  }
  
  sunY=Math.min(1.6,sunY+dt*.04);
  sun.position.y=sunY;
  
  for(let i=fx.length-1;i>=0;i--){
    const f=fx[i];
    f.life-=dt;
    f.m.position.x+=f.vx*dt;
    f.m.position.y+=f.vy*dt;
    f.m.rotation.y+=f.spin*dt*2;
    if(f.floor&&f.m.position.y<f.floor){
      f.m.position.y=f.floor;
      f.vy=0;
    }
    if(f.life<0){
      sc.remove(f.m);
      fx.splice(i,1);
    }
  }
  R.render(sc,cam);
});

/* ===== منطق اللعبة والأطوار ===== */
let hearts=0,spawnId=0,stage=0;
const bar=$('#bar-box i');
const SKY=[
  'linear-gradient(#6fb6ff,#bfe4ff 60%,#fff3c9)',
  'linear-gradient(#3f95f0,#8fd0ff 55%,#ffe9a0)',
  'linear-gradient(#e0688f,#ff9a6a 55%,#ffd27a)',
  'linear-gradient(#0e0b2b,#2b1b5e 60%,#5a3a8a)'
];

function setSky(i){
  const e=$('#sky');
  e.style.opacity=0;
  setTimeout(()=>{
    e.style.background=SKY[Math.min(i,3)];
    e.style.opacity=1;
    sun.visible=i<3;
  },500);
}

function spawn(){
  const bad=Math.random()<.38, d=document.createElement('div');
  d.className='cm'+(bad?' bad':'');
  d.textContent=rnd(bad?TXT.bad:TXT.sweet);
  d.style.left=(8+Math.random()*58)+'vw';
  
  const hit=()=>{
    if(d.dataset.done)return;
    d.dataset.done=1;
    const r=d.getBoundingClientRect();
    d.style.transform=`translateY(${r.top-innerHeight}px)`;
    if(bad){
      d.classList.add('shatter');
      setMood('angry',2000);
      steam();
      say(rnd(TXT.badSay));
    } else {
      d.classList.add('pop');
      setMood('smile',2000);
      burst(6);
      hearts++;
      bar.style.width=Math.min(100,hearts/TXT.need*100)+'%';
      say(rnd(TXT.sweetSay));
      if(hearts>=TXT.need){
        clearInterval(spawnId);
        setTimeout(()=>{
          layer.innerHTML='';
          questions(0);
        },1500);
      }
    }
    setTimeout(()=>d.remove(),400);
  };
  
  d.addEventListener('pointerdown',hit);
  layer.appendChild(d);
  setTimeout(()=>d.remove(),7500);
}

function show(html){
  box.innerHTML=html;
  card.classList.add('on');
}

function questions(i){
  stage=2;
  bar.style.width='100%';
  if(i>=TXT.qs.length) return final();
  const q=TXT.qs[i];
  setSky(i);
  setMood('neutral',3000);
  say("المتابعين بدأوا يسألوا أسئلة حماسية… اختار ردّها الصح!");
  show(`<h2>${q.q}</h2><p>${q.hint}</p>`+q.o.map((o,k)=>`<button class="opt" data-k="${k}">${o}</button>`).join(''));
  
  box.querySelectorAll('.opt').forEach(b=>{
    b.onclick=()=>{
      if(+b.dataset.k===q.ok){
        card.classList.remove('on');
        setMood('laugh',2800);
        burst(12);
        gift(i%3);
        say(q.good);
        setTimeout(()=>questions(i+1),3400);
      } else {
        setMood('angry',1600);
        steam();
        say(q.bad);
        b.style.opacity=.4;
        b.disabled=true;
      }
    };
  });
}

function final(){
  stage=3;
  setSky(3);
  setMood('neutral',4000);
  say("آخر مرحلة في اللايف… ومعاها تعليق مميز ومختلف جداً 🌟");
  show(`<h2>${TXT.finalQ}</h2><div class="opt gold" style="cursor:default">🥭 ${TXT.finalMsg}</div>
  <button class="opt" data-k="y">${TXT.yes}</button><button class="opt" data-k="m">${TXT.maybe}</button>`);
  
  box.querySelectorAll('button').forEach(b=>{
    b.onclick=()=>{
      const y=b.dataset.k==='y';
      card.classList.remove('on');
      setMood(y?'laugh':'smile',7000);
      burst(y?35:14);
      if(y){
        gift(0);
        setTimeout(()=>gift(1),900);
        setTimeout(()=>gift(2),1800);
      }
      say(y?TXT.yesEnd:TXT.maybeEnd);
      setTimeout(()=>show(`<h2>خلص لايف الصبح 🌅✨</h2><p>شكراً إنك لعبت وعشت أجواء اللايف مع شروق.</p><button class="opt" onclick="location.reload()">إعادة اللعب من البداية 🔄</button>`),5000);
    };
  });
}

$('#go').onclick=()=>{
  $('#start').remove();
  say(TXT.intro);
  stage=1;
  setMood('neutral',5000);
  setTimeout(()=>{
    spawn();
    spawnId=setInterval(spawn,1150);
  },800);
};

say(TXT.intro);
</script>
</body>
</html>
'''

# Write to f:/Shorouk/game/index.html
with open('f:/Shorouk/game/index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)
print('Successfully written f:/Shorouk/game/index.html')

# Also write to c:/Users/sh_be/Downloads/live-shorouk.html
dl_path = r'c:\Users\sh_be\Downloads\live-shorouk.html'
with open(dl_path, 'w', encoding='utf-8') as f:
    f.write(html_template)
print(f'Successfully updated {dl_path}')
