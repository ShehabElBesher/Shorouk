import json
import os

with open('f:/Shorouk/game/assets/textures_b64.json', 'r') as f:
    b64 = json.load(f)

html_template = '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<title>لايف شروق الحياة 🌅</title>
<meta name="description" content="لعبة معمولة مخصوص ليكي… تفكّرك بالأيام الحلوة وبأول مرة شوفتك فيها يا شروق الحياة، بكل تفاصيلها وضحكتك اللي تنوّر الدنيا 🌅🤍">
<meta name="theme-color" content="#5b3b8c">
<meta property="og:site_name" content="لايف شروق الحياة">
<meta property="og:title" content="لايف شروق الحياة 🌅✨">
<meta property="og:description" content="لعبة معمولة مخصوص ليكي… تفكّرك بالأيام الحلوة وبأول مرة شوفتك فيها يا شروق الحياة، بكل تفاصيلها وضحكتك اللي تنوّر الدنيا 🌅🤍">
<meta property="og:type" content="website">
<meta property="og:url" content="https://shehabelbesher.github.io/Shorouk/">
<meta property="og:image" content="https://shehabelbesher.github.io/Shorouk/assets/og-cover.jpg">
<meta property="og:image:secure_url" content="https://shehabelbesher.github.io/Shorouk/assets/og-cover.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="لايف شروق الحياة 🌅✨">
<meta name="twitter:description" content="لعبة معمولة مخصوص ليكي… تفكّرك بالأيام الحلوة وبأول مرة شوفتك فيها يا شروق الحياة 🌅🤍">
<meta name="twitter:image" content="https://shehabelbesher.github.io/Shorouk/assets/og-cover.jpg">
<link rel="icon" type="image/png" href="assets/smile.png">
<link rel="apple-touch-icon" href="assets/smile.png">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;800;900&display=swap" rel="stylesheet">
<style>
:root{
  --ink:#23142e;
  --peach:#ffd9b8;
  --rose:#ff4d7d;
  --gold:#ffc83d;
  --card:#fff9f4;
  --dark:#160b21;
}
*{box-sizing:border-box;margin:0;padding:0;user-select:none;-webkit-tap-highlight-color:transparent}
html,body{
  height:100%;overflow:hidden;
  font-family:'Cairo',Tahoma,sans-serif;
  color:var(--ink);
  background:#2b1644;
  touch-action:manipulation;
}
#sky{
  position:fixed;inset:0;
  background:linear-gradient(180deg,#5b3b8c 0%,#d95b8c 42%,#ff9f7a 75%,#ffe6b0 100%);
  transition:opacity .7s ease, background 1s ease;
  z-index:0;
}
canvas{position:fixed;inset:0;width:100%;height:100%;z-index:2;cursor:pointer}

/* ===== Top TikTok Live POV Header ===== */
#top{
  position:fixed;top:0;inset-inline:0;
  padding:12px 14px;
  display:flex;justify-content:space-between;align-items:flex-start;
  gap:10px;
  z-index:6;
  pointer-events:none;
}
.streamer-pill{
  pointer-events:auto;
  display:flex;align-items:center;gap:10px;
  background:#150a2088;
  backdrop-filter:blur(12px);
  border:1.5px solid #ffffff30;
  padding:5px 8px 5px 14px;
  border-radius:99px;
  color:#fff;
  box-shadow:0 6px 20px #00000044;
}
.streamer-pill .avatar{
  width:42px;height:42px;border-radius:50%;
  object-fit:cover;
  border:2px solid var(--rose);
  background:#1a1024;
  flex-shrink:0;
}
.streamer-pill .meta{display:flex;flex-direction:column;line-height:1.2}
.streamer-pill .name{font-weight:900;font-size:14px;display:flex;align-items:center;gap:4px}
.taps-row{
  display:inline-flex;align-items:center;gap:4px;
  font-size:12px;font-weight:800;color:#ffd0de;
  margin-top:2px;
  transition:transform .12s cubic-bezier(.34,1.56,.64,1);
}
.taps-row.bump{transform:scale(1.22);color:#fff}

.top-end{
  pointer-events:auto;
  display:flex;flex-direction:column;align-items:flex-end;gap:6px;
}
.live-row{display:flex;align-items:center;gap:6px}
.badge-live{
  background:linear-gradient(135deg,#ff2d55,#ff5d8f);
  color:#fff;font-weight:900;
  padding:4px 11px;border-radius:99px;font-size:12px;letter-spacing:.5px;
  box-shadow:0 3px 12px #ff2d5566;
  display:flex;align-items:center;gap:5px;
}
.badge-live::before{
  content:"";width:7px;height:7px;background:#fff;border-radius:50%;
  display:inline-block;animation:blink 1.2s infinite;
}
.viewers-pill{
  background:#150a2088;backdrop-filter:blur(10px);
  border:1px solid #ffffff28;color:#fff;
  padding:4px 10px;border-radius:99px;font-size:12px;font-weight:800;
}
.mute-btn{
  background:#150a2088;backdrop-filter:blur(10px);
  border:1px solid #ffffff28;color:#fff;
  width:28px;height:28px;border-radius:50%;
  display:grid;place-items:center;font-size:13px;cursor:pointer;
}
.goal-wrap{
  background:#150a2077;backdrop-filter:blur(10px);
  border:1px solid #ffffff24;border-radius:14px;
  padding:5px 10px;min-width:136px;
}
.goal-lbl{
  display:flex;justify-content:space-between;align-items:center;
  font-size:11px;font-weight:800;color:#fff;margin-bottom:4px;gap:8px;
}
.goal-lbl b{color:var(--gold)}
#bar-box{
  width:100%;height:8px;background:#ffffff30;
  border-radius:99px;overflow:hidden;
}
#bar-box i{
  display:block;height:100%;width:0;
  background:linear-gradient(90deg,#ffc83d,#ff4d7d);
  border-radius:99px;
  transition:width .4s cubic-bezier(.34,1.56,.64,1);
}

/* ===== Floating Tap-Tap Hearts & Hint ===== */
#tap-layer{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:7}
.tap-heart{
  position:fixed;pointer-events:none;
  font-size:26px;line-height:1;
  transform:translate(-50%,-50%) scale(.4);
  animation:tapFloat 1.15s cubic-bezier(.22,.8,.36,1) forwards;
  filter:drop-shadow(0 3px 8px #00000044);
}
.tap-plus{
  position:fixed;pointer-events:none;
  font-size:14px;font-weight:900;color:#fff;
  text-shadow:0 2px 6px #000a;
  transform:translate(-50%,-100%);
  animation:plusFloat .85s ease-out forwards;
}
@keyframes tapFloat{
  0%{opacity:0;transform:translate(-50%,-50%) scale(.35) rotate(var(--r0,0deg))}
  18%{opacity:1;transform:translate(-50%,-85%) scale(1.3) rotate(var(--r1,10deg))}
  65%{opacity:.95;transform:translate(calc(-50% + var(--dx,12px)),-165%) scale(1.05) rotate(var(--r2,-10deg))}
  100%{opacity:0;transform:translate(calc(-50% + var(--dx2,-8px)),-250%) scale(.75) rotate(var(--r1,12deg))}
}
@keyframes plusFloat{
  0%{opacity:1;transform:translate(-50%,-80%) scale(.9)}
  100%{opacity:0;transform:translate(-50%,-210%) scale(1.15)}
}
@keyframes blink{50%{opacity:.25}}

/* ===== Floating Live Comments ===== */
#layer{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:4}
.cm{
  position:absolute;bottom:145px;
  pointer-events:auto;cursor:pointer;
  background:#fffffff0;color:var(--ink);
  padding:9px 15px;border-radius:20px;
  font-weight:800;font-size:14.5px;
  box-shadow:0 8px 22px #00000038;
  animation:up 10.5s linear forwards;
  white-space:nowrap;
  display:inline-flex;align-items:center;gap:7px;
  border:1.5px solid #ffffffdd;
  backdrop-filter:blur(8px);
  max-width:74vw;
}
.cm::before{content:"💬";font-size:13px}
.cm.bad{background:#fff0f2f5;border-color:#ff9fb0;color:#a8102f}
.cm.bad::before{content:"🚫";font-size:13px}
.cm.pop{animation:none;transform:scale(1.22);opacity:0;transition:.35s ease-out}
.cm.shatter{animation:none;transform:rotate(16deg) scale(.55);opacity:0;transition:.35s ease-out}
@keyframes up{
  0%{opacity:0;transform:translateY(32px) scale(.92)}
  10%{opacity:1;transform:translateY(0) scale(1)}
  82%{opacity:.96}
  100%{opacity:0;transform:translateY(-28vh) scale(.95)}
}

/* ===== Typewriter Story Box ===== */
#nar-wrap{
  position:fixed;bottom:0;inset-inline:0;z-index:8;
  padding:12px 14px 16px;
  background:linear-gradient(transparent,#12071dd8 35%,#12071df5 100%);
  display:flex;justify-content:center;
  pointer-events:none;
}
#nar{
  pointer-events:auto;
  width:min(94vw,540px);
  background:#1f112fe6;
  backdrop-filter:blur(14px);
  border:1.5px solid #ffffff28;
  border-radius:22px;
  padding:14px 18px;
  color:#fff;
  box-shadow:0 12px 34px #00000066;
  cursor:pointer;
}
.nar-head{
  display:flex;justify-content:space-between;align-items:center;
  margin-bottom:6px;
}
.nar-speaker{
  display:inline-flex;align-items:center;gap:6px;
  color:var(--gold);font-weight:900;font-size:14px;
}
.nar-hint{font-size:11px;color:#ffffff88;font-weight:700}
#nar-text{
  font-size:16px;line-height:1.75;font-weight:600;
  min-height:54px;
  color:#fff8f2;
}
.caret{
  display:inline-block;width:2px;height:1.05em;
  background:var(--gold);vertical-align:-2px;margin-inline-start:3px;
  animation:caretBlink .75s infinite;
}
@keyframes caretBlink{50%{opacity:0}}
#nar-actions{
  margin-top:10px;
  display:none;
  justify-content:flex-end;
  align-items:center;
  gap:10px;
}
#nar-actions.show{display:flex}
.next-btn{
  font:inherit;font-weight:900;font-size:14.5px;
  background:linear-gradient(135deg,#ffc83d,#ff8c42);
  color:#23142e;border:0;border-radius:99px;
  padding:8px 20px;cursor:pointer;
  box-shadow:0 4px 14px #ffc83d55;
  animation:pulseSoft 1.8s ease-in-out infinite;
}
.next-btn:active{transform:scale(.96)}
@keyframes pulseSoft{50%{transform:scale(1.04)}}

/* ===== Quiz & End Modal Card ===== */
#card{
  position:fixed;inset:0;z-index:10;
  display:none;align-items:center;justify-content:center;
  background:#12071d80;backdrop-filter:blur(7px);
  padding:18px;
}
#card.on{display:flex}
#box{
  background:var(--card);border-radius:28px;padding:24px;
  width:min(92vw,430px);
  box-shadow:0 24px 55px #00000088;
  border:2px solid #fff5ea;text-align:center;
  animation:cardPop .28s cubic-bezier(.34,1.56,.64,1);
}
@keyframes cardPop{from{opacity:0;transform:scale(.9) translateY(12px)}to{opacity:1;transform:none}}
#box h2{font-size:21px;margin-bottom:8px;font-weight:900;color:var(--ink)}
#box p{opacity:.82;margin-bottom:14px;font-size:14.5px;line-height:1.65}
.opt{
  display:block;width:100%;text-align:start;
  font:inherit;font-weight:800;font-size:15px;
  background:#fff;border:2px solid #eed8c5;border-radius:18px;
  padding:12px 15px;margin-top:10px;cursor:pointer;color:var(--ink);
  transition:.18s;
}
.opt:hover,.opt:focus-visible{border-color:var(--rose);background:#fff2f6;transform:translateY(-2px)}
.opt:disabled{cursor:not-allowed}
.gold{
  background:linear-gradient(135deg,#fff8db,#ffd778)!important;
  border:2px solid var(--gold)!important;
  box-shadow:0 6px 18px #ffc83d44;
  line-height:1.75;font-size:15px;
}

/* ===== Gift Banner ===== */
#gift{
  position:fixed;top:15%;inset-inline:0;
  text-align:center;font-size:26px;font-weight:900;
  color:#fff;text-shadow:0 4px 16px #000a;
  z-index:7;opacity:0;transition:opacity .35s, transform .35s;
  transform:translateY(8px);pointer-events:none;
}
#gift.show{opacity:1;transform:translateY(0)}

/* ===== Start Screen ===== */
#start{
  position:fixed;inset:0;z-index:12;
  display:flex;flex-direction:column;align-items:center;justify-content:safe center;
  gap:clamp(6px,1.5vh,14px);
  background:radial-gradient(circle at 50% 78%,#ffeaa0 0,#ff9c7a 30%,#d94e85 62%,#3b1c63 100%);
  color:#fff;text-align:center;padding:clamp(10px,2.2vh,24px) 18px;
  overflow-x:hidden;overflow-y:auto;
}
.start-avatar{
  width:clamp(66px,13vh,108px);height:clamp(66px,13vh,108px);border-radius:50%;
  border:3.5px solid #ffffffbb;
  box-shadow:0 12px 30px #00000055;
  object-fit:cover;background:#1a1024;flex-shrink:0;
}
#start h1{
  font-size:clamp(34px,7.5vh,68px);font-weight:900;line-height:1.1;
  background:linear-gradient(#fff,#ffe8b8);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 4px 0 #7a1c5d88) drop-shadow(0 12px 28px #0006);
}
#start .sub{
  font-size:clamp(13px,2.2vh,16.5px);font-weight:700;
  max-width:410px;line-height:1.65;opacity:.96;
}
.chips{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;max-width:450px}
.chips span{
  background:#ffffff2b;border:1.5px solid #ffffff66;backdrop-filter:blur(8px);
  padding:clamp(4px,.9vh,7px) clamp(10px,2vw,14px);border-radius:99px;
  font-weight:800;font-size:clamp(11px,1.8vh,13.5px);
  box-shadow:0 4px 12px #0002;
}
#start button{
  font:inherit;font-weight:900;font-size:clamp(16px,2.8vh,20px);border:0;border-radius:99px;
  padding:clamp(9px,1.7vh,13px) clamp(30px,6vw,46px);margin-top:4px;
  background:#fff;color:#c21d60;cursor:pointer;flex-shrink:0;
  box-shadow:0 6px 0 #94174c,0 14px 28px #0005;
  animation:pulse 1.8s ease-in-out infinite;
}
#start button:active{transform:translateY(5px);box-shadow:0 3px 0 #94174c}
#start > *:not(.fl){position:relative;z-index:2}
.fl{position:absolute;bottom:-40px;font-size:28px;opacity:.75;pointer-events:none;z-index:0;animation:fl 7s linear infinite}
@keyframes fl{to{transform:translateY(-110vh) rotate(25deg)}}
@keyframes pulse{50%{transform:scale(1.05)}}
@media(prefers-reduced-motion:reduce){.cm{animation-duration:15s}}
</style>
</head>
<body>
<div id="sky"></div>

<div id="top">
  <div class="streamer-pill">
    <img class="avatar" id="hud-avatar" alt="شروق">
    <div class="meta">
      <div class="name">شروق ☁️</div>
      <div class="taps-row" id="taps-pill">❤️ <span id="tap-count">0</span> تكبيس</div>
    </div>
  </div>
  <div class="top-end">
    <div class="live-row">
      <button class="mute-btn" id="mute-btn" title="الصوت" aria-label="الصوت">🔊</button>
      <div class="viewers-pill">👁️ <span id="viewers">258</span></div>
      <div class="badge-live">LIVE</div>
    </div>
    <div class="goal-wrap">
      <div class="goal-lbl"><span>هدف اللايف 🌸</span><b id="goal-txt">0/7</b></div>
      <div id="bar-box"><i></i></div>
    </div>
  </div>
</div>

<div id="layer"></div>
<div id="tap-layer"></div>
<div id="gift"></div>

<div id="nar-wrap">
  <div id="nar">
    <div class="nar-head">
      <span class="nar-speaker">✍️ شهاب (الراوي)</span>
      <span class="nar-hint" id="nar-hint">اضغط لتسريع الكتابة أو التكملة</span>
    </div>
    <div id="nar-text"></div>
    <div id="nar-actions">
      <button class="next-btn" id="next-btn">التالي ◀</button>
    </div>
  </div>
</div>

<div id="card"><div id="box"></div></div>

<div id="start">
  <img class="start-avatar" id="start-avatar" alt="شروق">
  <h1>لايف شروق</h1>
  <p class="sub">شروق فتحت لايف الصبح بدري 🌅<br>اقرأ القصة على مهلك، اضغط على التعليقات الحلوة، واعمل بلوك للمعاكسات — وكبّس على الشاشة تبعتلها قلوب زي تيك توك!</p>
  <div class="chips">
    <span>❤️ اضغط في أي مكان = تكبيس قلوب</span>
    <span>🌸 تعليق حلو = ضحكة شروق</span>
    <span>😤 معاكسة = بلوك وعصبية</span>
    <span>🎁 إجابة صح = هدية لايف</span>
  </div>
  <button id="go">ادخل اللايف ☀️</button>
  <i class="fl" style="left:8%">🌸</i>
  <i class="fl" style="left:26%;animation-delay:-2s">❤️</i>
  <i class="fl" style="left:48%;animation-delay:-4s">✨</i>
  <i class="fl" style="left:72%;animation-delay:-1.5s">🌷</i>
  <i class="fl" style="left:88%;animation-delay:-5s">🥭</i>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
/* ===== نصوص اللعبة والقصة ===== */
const TXT={
 intro:"أنا راجل مبرمج، وكنت سهران بالليل شغال وبرفع شغل على منصة لعميل لحد ما الصبح بدأ يطلع… وفجأة لقيت لايف مكتوب عليه «شروق»، ودخلت… وكان بجد أجمل شروق طلع على يومي.",
 startPlay:"التعليقات بدأت تظهر على الشاشة… اضغط على الكلام الحلو عشان تضحك، واعمل بلوك للمعاكسات، وكبّس على الشاشة في أي مكان عشان تبعتلها قلوب ❤️",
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
   "ضحكت… والله الدنيا نوّرت وضحكتها خطفت قلبي من أول نظرة.",
   "بصّت على الكومنت الحلو وضحكت أجمل ضحكة في الدنيا كلها.",
   "كلام حلو من ناس ذوق… يستاهل أجمل ابتسامة وإشراقة على وشها."
 ],
 badSay:[
   "اتعصبت عصبية مسكّرة… نظرة واحدة وبلوك فوراً من غير تفكير!",
   "كشّرت وعملت بلوك في ثانية! حد تاني عايز يجرّب عصبيتها؟ 😂",
   "بتتعصب بسرعة لما حد يضايقها، بس حتى عصبيتها تجنن."
 ],
 tapMilestones:[
   "شكراً على التكبيس المستمر! القلوب مالية الشاشة قدامها ❤️",
   "اللايف مولّع قلوب! كل ضغطة منك بتفرحها أكتر ✨",
   "ده أحلى دعم في لايف الصبح… مكملين! 💖"
 ],
 need:7,
 toQuiz:"اللايف كبر والضحكة مالية المكان… والمتابعين بدأوا يكتبوا أسئلة كتير ليها. تعالَ نشوف هترد إزاي!",
 qs:[
  {
   q:"زائر جديد سأل: إنتي منين؟",
   hint:"ده أكتر سؤال بيتعاد كل شوية في كل لايف 😂",
   o:["من القمر 🌙","من كفر الزيات يا جماعة 😂","مش هقول لحد سر"],
   ok:1,
   good:"ردّت للمرة المليون بضحكة جميلة: من كفر الزيات يا جماعة! 😂",
   bad:"لأ مش دي، هتفضل تتسأل نفس السؤال! جرّب إجابة تانية."
  },
  {
   q:"كومنت جديد: رايحة فين الصبح بدري كده؟",
   hint:"الناس شايفة مشوار الصبح، فطبعاً الفضول شغال 😂",
   o:["رايحة مشوار يا فضوليين 😂","رايحة أنام تاني","هقولكم بكرة في اللايف"],
   ok:0,
   good:"ضحكت وقالت بعفوية: رايحة مشوار يا فضوليين! المشوار سر بس السؤال بيتكرر كل يوم.",
   bad:"الناس مش هتسكت بالسهولة دي! جرّب إجابة تانية."
  },
  {
   q:"سؤال أخير: بتردّي على الكومنتات ولا لأ؟",
   hint:"سؤال محتاج إجابة صريحة وواضحة 💕",
   o:["أكيد بردّ على الناس الحلوة المحترمة 💕","لأ، أنا مش بردّ خالص","بردّ بالبلوك بس 😈"],
   ok:0,
   good:"ابتسمت وقالت بذوق: أكيد بردّ على الناس الحلوة اللي كلامها يفرح القلب! 💕",
   bad:"إجابة تنفع هزار، بس مش هي الإجابة الصح هنا. جرّب تاني."
  }
 ],
 toFinal:"الشمس بدأت تغرب والجو بقى هادي… وسط كل الكومنتات، ظهر تعليق واحد منوّر ومختلف جداً عن الباقي.",
 finalQ:"تعليق واحد منوّر وسط الكل 🌟",
 finalMsg:"من القاهرة. طول اليوم بفكر فيكي من بعيد، وبحترم إننا لسه منعرفش بعض. لو تسمحي، أجي لحد عندك يا ست البنات أعزمك على مانجا 🥭 والرد ليكي في كل الأحوال بكل حب واحترام.",
 yes:"أكيد 🥭 ونشرب مانجا سوا",
 maybe:"خليني أفكّر شوية 🤍",
 yesEnd:"ضحكت أجمل ضحكة في الدنيا وقالت أكيد! القلوب والهدايا ملّت الشاشة… وده كان أحلى مشهد وأجمل نهاية في اليوم كله 🥭🌅",
 maybeEnd:"بصّت بكسوف وابتسامة هادية وقالت هتفكّر، وده حقها وكلامها في قمة الاحترام والذوق. وأنا مستني بكل هدوء 🤍"
};

const $=s=>document.querySelector(s);
const nar=$('#nar'),narText=$('#nar-text'),narActions=$('#nar-actions'),nextBtn=$('#next-btn');
const layer=$('#layer'),tapLayer=$('#tap-layer'),card=$('#card'),box=$('#box'),giftEl=$('#gift');
const tapCountEl=$('#tap-count'),tapsPill=$('#taps-pill'),goalTxt=$('#goal-txt'),bar=$('#bar-box i');
const rnd=a=>a[Math.floor(Math.random()*a.length)];

/* ===== صور وتعبيرات شروق الحقيقية (Base64) ===== */
const FACE_B64 = ''' + json.dumps(b64) + ''';
$('#hud-avatar').src = FACE_B64.smile;
$('#start-avatar').src = FACE_B64.smile;

/* ===== مؤثرات صوتية خفيفة مدمجة (Web Audio API) ===== */
let audioCtx=null, muted=false;
function beep(type){
  if(muted) return;
  try{
    if(!audioCtx) audioCtx=new (window.AudioContext||window.webkitAudioContext)();
    if(audioCtx.state==='suspended') audioCtx.resume();
    const o=audioCtx.createOscillator(), g=audioCtx.createGain();
    o.connect(g); g.connect(audioCtx.destination);
    const t=audioCtx.currentTime;
    if(type==='tap'){
      o.type='sine'; o.frequency.setValueAtTime(580+Math.random()*160,t);
      o.frequency.exponentialRampToValueAtTime(920,t+.06);
      g.gain.setValueAtTime(.05,t); g.gain.exponentialRampToValueAtTime(.001,t+.08);
      o.start(t); o.stop(t+.08);
    }else if(type==='sweet'){
      o.type='triangle'; o.frequency.setValueAtTime(523,t);
      o.frequency.setValueAtTime(659,t+.07);
      g.gain.setValueAtTime(.08,t); g.gain.exponentialRampToValueAtTime(.001,t+.22);
      o.start(t); o.stop(t+.22);
    }else if(type==='bad'){
      o.type='sawtooth'; o.frequency.setValueAtTime(220,t);
      o.frequency.exponentialRampToValueAtTime(110,t+.14);
      g.gain.setValueAtTime(.06,t); g.gain.exponentialRampToValueAtTime(.001,t+.16);
      o.start(t); o.stop(t+.16);
    }else if(type==='gift'){
      o.type='sine'; o.frequency.setValueAtTime(523,t);
      o.frequency.setValueAtTime(659,t+.08);
      o.frequency.setValueAtTime(784,t+.16);
      o.frequency.setValueAtTime(1046,t+.24);
      g.gain.setValueAtTime(.08,t); g.gain.exponentialRampToValueAtTime(.001,t+.45);
      o.start(t); o.stop(t+.45);
    }
  }catch(e){}
}
$('#mute-btn').onclick=(e)=>{
  e.stopPropagation();
  muted=!muted;
  $('#mute-btn').textContent=muted?'🔇':'🔊';
};

/* ===== نظام كتابة القصة تدريجياً (Typewriter) والتحكم بالانتقال ===== */
let typeTimer=null, fullNar='', isTyping=false, onNextAction=null;

function finishTyping(){
  if(typeTimer){clearInterval(typeTimer);typeTimer=null;}
  isTyping=false;
  narText.textContent=fullNar;
  if(onNextAction){
    narActions.classList.add('show');
  }
}

function say(text, opts={}){
  if(typeTimer){clearInterval(typeTimer);typeTimer=null;}
  fullNar=text;
  isTyping=true;
  onNextAction=opts.onNext||null;
  narActions.classList.remove('show');
  if(opts.btnText) nextBtn.textContent=opts.btnText;
  else nextBtn.textContent='التالي ◀';

  let idx=0;
  narText.innerHTML='<span class="caret"></span>';
  const speed=opts.speed||30;
  typeTimer=setInterval(()=>{
    idx++;
    if(idx>=fullNar.length){
      finishTyping();
    }else{
      narText.innerHTML=fullNar.slice(0,idx).replace(/</g,'&lt;')+'<span class="caret"></span>';
    }
  },speed);
}

nar.addEventListener('click',(e)=>{
  e.stopPropagation();
  if(e.target===nextBtn) return;
  if(isTyping){
    finishTyping();
  }else if(onNextAction && narActions.classList.contains('show')){
    const fn=onNextAction; onNextAction=null;
    narActions.classList.remove('show');
    fn();
  }
});
nextBtn.addEventListener('click',(e)=>{
  e.stopPropagation();
  if(isTyping){finishTyping();return;}
  if(onNextAction){
    const fn=onNextAction; onNextAction=null;
    narActions.classList.remove('show');
    fn();
  }
});

/* ===== إعداد قماش الدانتيل وتطريز العباية والحجاب (Procedural Textures) ===== */
function makeLaceTexture(){
  const c=document.createElement('canvas'); c.width=c.height=256;
  const ctx=c.getContext('2d');
  ctx.fillStyle='#14111c'; ctx.fillRect(0,0,256,256);
  // نسيج دانتيل ناعم وزخارف وردية داكنة مثل العباية في الصورة
  ctx.strokeStyle='#241e33'; ctx.lineWidth=1.4;
  for(let y=0;y<256;y+=32){
    for(let x=0;x<256;x+=32){
      const ox=(y/32)%2?16:0;
      ctx.beginPath(); ctx.arc((x+ox)%256,y+16,10,0,Math.PI*2); ctx.stroke();
      ctx.fillStyle='#2a223b';
      for(let k=0;k<6;k++){
        const a=k*Math.PI/3;
        ctx.beginPath();
        ctx.arc((x+ox)%256+Math.cos(a)*5, y+16+Math.sin(a)*5, 2.2, 0, Math.PI*2);
        ctx.fill();
      }
    }
  }
  const tex=new THREE.CanvasTexture(c);
  tex.wrapS=tex.wrapT=THREE.RepeatWrapping;
  tex.repeat.set(3,4);
  return tex;
}

function makeHijabTexture(){
  const c=document.createElement('canvas'); c.width=c.height=128;
  const ctx=c.getContext('2d');
  ctx.fillStyle='#110f17'; ctx.fillRect(0,0,128,128);
  ctx.strokeStyle='#191622'; ctx.lineWidth=1;
  for(let i=-128;i<256;i+=6){
    ctx.beginPath(); ctx.moveTo(i,0); ctx.lineTo(i+128,128); ctx.stroke();
  }
  const tex=new THREE.CanvasTexture(c);
  tex.wrapS=tex.wrapT=THREE.RepeatWrapping;
  tex.repeat.set(3,3);
  return tex;
}

function makeCuffTexture(){
  const c=document.createElement('canvas'); c.width=256; c.height=128;
  const ctx=c.getContext('2d');
  ctx.fillStyle='#15121d'; ctx.fillRect(0,0,256,128);
  // تطريز ورد أحمر عنابي وأوراق خضراء داكنة على أطراف الأكمام
  for(let x=24;x<256;x+=48){
    ctx.fillStyle='#2b4b38';
    ctx.beginPath(); ctx.ellipse(x-12,72,10,5,-.5,0,Math.PI*2); ctx.fill();
    ctx.beginPath(); ctx.ellipse(x+12,68,10,5,.5,0,Math.PI*2); ctx.fill();
    ctx.fillStyle='#8c1d3d';
    ctx.beginPath(); ctx.arc(x,64,13,0,Math.PI*2); ctx.fill();
    ctx.fillStyle='#b8294f';
    ctx.beginPath(); ctx.arc(x-2,62,7,0,Math.PI*2); ctx.fill();
  }
  const tex=new THREE.CanvasTexture(c);
  tex.wrapS=THREE.RepeatWrapping;
  return tex;
}

/* ===== مشهد 3D (Three.js) ===== */
const R=new THREE.WebGLRenderer({antialias:true,alpha:true});
R.setPixelRatio(Math.min(devicePixelRatio,2));
document.body.insertBefore(R.domElement,$('#top'));
const sc=new THREE.Scene();
const cam=new THREE.PerspectiveCamera(44,1,.1,50);
cam.position.set(0,1.25,6.2);
cam.lookAt(0,.78,0);

sc.add(new THREE.HemisphereLight(0xfff4eb,0x73498c,1.15));
const dl=new THREE.DirectionalLight(0xffd7ad,1.0);
dl.position.set(-2.5,4.2,5);
sc.add(dl);
const rimLight=new THREE.DirectionalLight(0xff8eb6,.65);
rimLight.position.set(3,2.5,-3);
sc.add(rimLight);

const M=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.72},o));
const add=(p,g,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);p.add(o);return o};

// الشمس والسحب والأرضية
const sun=add(sc,new THREE.SphereGeometry(1.15,32,32),new THREE.MeshBasicMaterial({color:0xfff2ab}),-3.1,-1.0,-6);
for(let i=0;i<5;i++){
  const c=add(sc,new THREE.SphereGeometry(.7+Math.random()*.4,16,16),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.5}),-5+i*2.6,2.9+Math.random()*1.1,-5);
  c.scale.set(2.2,.7,.7);
}
add(sc,new THREE.CircleGeometry(10,48),M(0x52a39e,{roughness:.48}),0,-1.32,0).rotation.x=-Math.PI/2;

// تكستشرات التعبيرات الحقيقية
const texLoader=new THREE.TextureLoader();
const textures={};
for(const k in FACE_B64){
  textures[k]=texLoader.load(FACE_B64[k]);
  textures[k].minFilter=THREE.LinearFilter;
  textures[k].magFilter=THREE.LinearFilter;
}

/* ===== مجسم شروق المحسّن (عباية دانتيل سوداء + طرحة بطرف طويل + أكمام مطرزة وإسورة ذهب) ===== */
const girl=new THREE.Group();
sc.add(girl);

const laceTex=makeLaceTexture();
const hijabTex=makeHijabTexture();
const cuffTex=makeCuffTexture();

const abayaMat=new THREE.MeshStandardMaterial({
  map:laceTex,bumpMap:laceTex,bumpScale:.025,
  color:0xffffff,roughness:.68,metalness:.08
});
const hijabMat=new THREE.MeshStandardMaterial({
  map:hijabTex,color:0xffffff,roughness:.85,metalness:.03
});
const cuffMat=new THREE.MeshStandardMaterial({
  map:cuffTex,color:0xffffff,roughness:.7
});
const goldMat=new THREE.MeshStandardMaterial({
  color:0xffd36b,metalness:.88,roughness:.22
});
const skinMat=M(0xf2c5a6,{roughness:.58});
const ink=new THREE.MeshBasicMaterial({color:0x0c0813,side:THREE.BackSide});
const outl=(m,k=1.028)=>{
  const o=new THREE.Mesh(m.geometry,ink);
  o.scale.copy(m.scale).multiplyScalar(k);
  o.position.copy(m.position);
  o.rotation.copy(m.rotation);
  m.parent.add(o);
  return o;
};

// 1. فستان / عباية دانتيل سوداء متناسقة (خصر رشيق وتنورة منسدلة بكسرات)
const profile=[
  new THREE.Vector2(0.01, -1.28),
  new THREE.Vector2(0.68, -1.25),
  new THREE.Vector2(0.62, -0.88),
  new THREE.Vector2(0.54, -0.45),
  new THREE.Vector2(0.45, -0.05),
  new THREE.Vector2(0.32,  0.28), // الخصر
  new THREE.Vector2(0.39,  0.48), // الصدر
  new THREE.Vector2(0.43,  0.70), // أعلى الصدر
  new THREE.Vector2(0.38,  0.84), // الأكتاف
  new THREE.Vector2(0.20,  0.90), // الياقة
  new THREE.Vector2(0.01,  0.90)
];
const dressGeo=new THREE.LatheGeometry(profile,48);
// إضافة كسرات ناعمة في الجزء السفلي وتشكيل بيضاوي للجسم
const dPos=dressGeo.attributes.position;
for(let i=0;i<dPos.count;i++){
  const x=dPos.getX(i), y=dPos.getY(i), z=dPos.getZ(i);
  const ang=Math.atan2(z,x);
  const pleat=y<0.28 ? 1 + 0.055*Math.sin(ang*7 + y*1.5)*Math.min(1,(0.28-y)/0.8) : 1;
  dPos.setX(i, x*1.06*pleat);
  dPos.setZ(i, z*0.74*pleat);
}
dressGeo.computeVertexNormals();
const dressMesh=add(girl,dressGeo,abayaMat,0,0,0);
outl(dressMesh,1.025);

// 2. الرقبة والطرحة المنسدلة على الصدر والطرف الطويل المنسدل
add(girl,new THREE.CylinderGeometry(.14,.17,.20,24),skinMat,0,.97,.04);

// طيّات الطرحة الناعمة حول الرقبة وأعلى الصدر
const neckWrap=add(girl,new THREE.TorusGeometry(.22,.085,18,44),hijabMat,0,.89,.05);
neckWrap.rotation.set(1.22,0,.14);
neckWrap.scale.set(1.14,1.0,.84);

const chestDrape=add(girl,new THREE.SphereGeometry(.42,32,24),hijabMat,0,.78,.08);
chestDrape.scale.set(.90,.44,.52);
chestDrape.rotation.x=.32;

// طرف الطرحة الطويل المنسدل على الكتف الأيسر (مثل الصورة المرفقة)
const tailCurve=new THREE.CatmullRomCurve3([
  new THREE.Vector3(-0.24, 0.94, -0.02),
  new THREE.Vector3(-0.44, 0.72, -0.07),
  new THREE.Vector3(-0.53, 0.25, -0.04),
  new THREE.Vector3(-0.57,-0.25,  0.02),
  new THREE.Vector3(-0.60,-0.68,  0.07)
]);
const tailGeo=new THREE.TubeGeometry(tailCurve,28,0.088,12,false);
const hijabTail=add(girl,tailGeo,hijabMat,0,0,0);
hijabTail.scale.set(1.25,1,.30);

// 3. الذراع الأيسر (منسدل بأناقة بجانب الخصر مع كم مطرز وإسورة ذهب)
const leftArmGroup=new THREE.Group();
leftArmGroup.position.set(-0.39,0.74,0.02);
girl.add(leftArmGroup);

const lArmCurve=new THREE.CatmullRomCurve3([
  new THREE.Vector3( 0.00,  0.00, 0.00),
  new THREE.Vector3(-0.14, -0.26, 0.05),
  new THREE.Vector3(-0.13, -0.54, 0.13),
  new THREE.Vector3(-0.04, -0.76, 0.18)
]);
const lSleeve=add(leftArmGroup,new THREE.TubeGeometry(lArmCurve,24,.10,16,false),abayaMat,0,0,0);
outl(lSleeve,1.03);
const lCuff=add(leftArmGroup,new THREE.CylinderGeometry(.085,.12,.14,24),cuffMat,-0.04,-0.74,0.18);
lCuff.rotation.z=.22; lCuff.rotation.x=-.15;
const lBracelet=add(leftArmGroup,new THREE.TorusGeometry(.064,.013,12,28),goldMat,-0.02,-0.82,0.19);
lBracelet.rotation.x=Math.PI/2;
add(leftArmGroup,new THREE.SphereGeometry(.072,16,16),skinMat,-0.01,-0.88,0.20).scale.set(.85,1.25,.75);

// 4. الذراع الأيمن (مرفوع في وضعية اللايف ليتفاعل ويلوح، بكم مطرز وإسورة وهاتف أنيق)
const rightArmGroup=new THREE.Group();
rightArmGroup.position.set(0.39,0.74,0.02);
girl.add(rightArmGroup);

const rArmCurve=new THREE.CatmullRomCurve3([
  new THREE.Vector3(0.00,  0.00, 0.00),
  new THREE.Vector3(0.17, -0.28, 0.06),
  new THREE.Vector3(0.27, -0.14, 0.25),
  new THREE.Vector3(0.21,  0.06, 0.34)
]);
const rSleeve=add(rightArmGroup,new THREE.TubeGeometry(rArmCurve,24,.10,16,false),abayaMat,0,0,0);
outl(rSleeve,1.03);
const rCuff=add(rightArmGroup,new THREE.CylinderGeometry(.082,.118,.14,24),cuffMat,0.22,0.02,0.32);
rCuff.rotation.z=-.35; rCuff.rotation.x=.45;
const rBracelet=add(rightArmGroup,new THREE.TorusGeometry(.064,.014,12,28),goldMat,0.19,0.09,0.35);
rBracelet.rotation.set(1.2,0,-.3);
const handMat=M(0xe6b494,{roughness:.85});
const hand=add(rightArmGroup,new THREE.SphereGeometry(.065,16,16),handMat,0.18,0.16,0.36);
hand.scale.set(.82,1.05,.55);
// هاتف أنيق نحيف في اليد (مثل الصورة المرفقة)
const phone=add(rightArmGroup,new THREE.BoxGeometry(.13,.25,.018),M(0x16141f,{roughness:.4,metalness:.3}),0.16,0.23,0.39);
phone.rotation.set(-.12,-.28,.14);
const camIsland=add(phone,new THREE.BoxGeometry(.045,.075,.006),M(0x0c0a12,{roughness:.3,metalness:.5}),-.032,.075,.011);
[-.02,0,.02].forEach((ly)=>add(camIsland,new THREE.CylinderGeometry(.008,.008,.006,12),M(0x282636,{metalness:.8,roughness:.2}),0,ly,.003).rotation.x=Math.PI/2);

// 5. مجموعة الرأس والوجه (تتحرك بسلاسة ككتلة واحدة)
const headGroup=new THREE.Group();
headGroup.position.set(0,1.44,0.06);
girl.add(headGroup);

const shell=add(headGroup,new THREE.SphereGeometry(.55,48,40),hijabMat,0,.04,-.18);
shell.scale.set(.96,1.08,.82);
outl(shell,1.028);

// صفيحة الوجه المنحنية ثلاثية الأبعاد (أمام غطاء الرأس بالكامل بلا تداخل)
const faceGeo=new THREE.PlaneGeometry(.88,1.02,32,32);
const pos=faceGeo.attributes.position;
for(let i=0;i<pos.count;i++){
  const px=pos.getX(i), py=pos.getY(i);
  pos.setZ(i, -(px*px*0.28 + (py-0.02)*(py-0.02)*0.18));
}
faceGeo.computeVertexNormals();

const faceMat=new THREE.MeshBasicMaterial({
  map:textures.neutral,
  transparent:true,
  side:THREE.DoubleSide,
  depthWrite:false
});
const facePlate=add(headGroup,faceGeo,faceMat,0,.03,.44);

// إطار الحجاب الرقيق الطبيعي حول الوجه البيضاوي
const rim=add(headGroup,new THREE.TorusGeometry(.415,.046,24,64),hijabMat,0,.03,.45);
rim.scale.set(.94,1.12,.64);

const chinWrap=add(headGroup,new THREE.TorusGeometry(.26,.042,16,40),hijabMat,0,-.45,.12);
chinWrap.rotation.x=1.25;

// نظام التعبيرات والحالات
let mood='neutral',moodT=0;
let faceScaleTarget=1, faceScaleCur=1;

function setMood(m,ms=2400){
  mood=m;
  moodT=performance.now()+ms;
  faceScaleCur=1.06;
  if(textures[m]){
    facePlate.material.map=textures[m];
    facePlate.material.needsUpdate=true;
  }
}

/* ===== نظام Tap-Tap القلوب (تيك توك) وعداد التفاعل ===== */
let taps=0;
const HEART_ICONS=['❤️','🩷','💖','💛','🧡','✨','🌸','🫶'];

function formatNum(n){
  return n>=1000 ? (n/1000).toFixed(1).replace(/\\.0$/,'')+'K' : String(n);
}

function spawnTapHeart(x,y){
  const el=document.createElement('div');
  el.className='tap-heart';
  el.textContent=rnd(HEART_ICONS);
  el.style.left=x+'px';
  el.style.top=y+'px';
  el.style.setProperty('--r0',(Math.random()*30-15)+'deg');
  el.style.setProperty('--r1',(Math.random()*40-20)+'deg');
  el.style.setProperty('--r2',(Math.random()*40-20)+'deg');
  el.style.setProperty('--dx',(Math.random()*56-28)+'px');
  el.style.setProperty('--dx2',(Math.random()*70-35)+'px');
  tapLayer.appendChild(el);
  setTimeout(()=>el.remove(),1150);

  if(taps%3===0){
    const p=document.createElement('div');
    p.className='tap-plus';
    p.textContent='+1 ❤️';
    p.style.left=x+'px';
    p.style.top=(y-10)+'px';
    tapLayer.appendChild(p);
    setTimeout(()=>p.remove(),850);
  }
}

function triggerTap(x,y){
  taps++;
  tapCountEl.textContent=formatNum(taps);
  tapsPill.classList.remove('bump');
  void tapsPill.offsetWidth;
  tapsPill.classList.add('bump');
  setTimeout(()=>tapsPill.classList.remove('bump'),130);

  beep('tap');
  spawnTapHeart(x,y);

  // استجابة حركية خفيفة وقلوب ثلاثية الأبعاد عند التكبيس المتواصل
  faceScaleCur=1.03;
  if(taps%10===0){
    burst(4);
    if(mood==='neutral' || mood==='shy') setMood('smile',1800);
    if(stage===1 && !isTyping && !onNextAction){
      say(rnd(TXT.tapMilestones));
    }
  }
}

document.addEventListener('pointerdown',(e)=>{
  if(stage===0) return;
  if(e.target.closest('.cm, button, #nar, #card.on #box, #top')) return;
  triggerTap(e.clientX, e.clientY);
});

// تحديث بسيط لعدد المشاهدين لإضفاء طابع لايف حقيقي
setInterval(()=>{
  if(stage===0) return;
  const curV=parseInt($('#viewers').textContent,10)||258;
  const nextV=Math.max(180, curV + Math.floor(Math.random()*9 - 4));
  $('#viewers').textContent=nextV;
},3200);

/* ===== تأثيرات بصرية ثلاثية الأبعاد ===== */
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
  const g=new THREE.ExtrudeGeometry(sh,{depth:.16,bevelEnabled:false});
  g.center();
  g.rotateZ(Math.PI);
  const m=new THREE.Mesh(g,M(c,{roughness:.35}));
  m.scale.setScalar(s);
  return m;
}

function burst(n){
  for(let i=0;i<n;i++){
    const h=heart(rnd([0xff4d7d,0xff7aa2,0xff2d55,0xff9ebb]),.18+Math.random()*.16);
    h.position.set((Math.random()-.5)*1.8,1.5+Math.random()*.5,.9);
    sc.add(h);
    fx.push({m:h,vx:(Math.random()-.5)*.9,vy:1.1+Math.random()*.9,life:2.2,spin:1.3});
  }
}

function steam(){
  for(let i=0;i<6;i++){
    const s=add(sc,new THREE.SphereGeometry(.10,12,12),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.85}),(i-2.5)*.26,2.2,.4);
    fx.push({m:s,vx:(Math.random()-.5)*.22,vy:1.0+Math.random()*.4,life:1.3,spin:0});
  }
}

function dropGift(i){
  let g=new THREE.Group();
  if(i===0){
    add(g,new THREE.SphereGeometry(.26,16,16),M(0xd81b4a),0,.25,0).scale.y=1.2;
    add(g,new THREE.CylinderGeometry(.03,.03,.65),M(0x2e8b57),0,-.2,0);
    const l=add(g,new THREE.SphereGeometry(.11,8,8),M(0x2e8b57),.14,-.15,0);
    l.scale.set(1.6,.4,.8);
  } else if(i===1){
    g=heart(0xff2d55,.72);
  } else {
    add(g,new THREE.TorusGeometry(.36,.13,12,24),M(0xd9831f),0,0,-.05);
    add(g,new THREE.SphereGeometry(.28,20,20),M(0xffc247),0,0,.05);
    [-1,1].forEach(s=>add(g,new THREE.SphereGeometry(.04,8,8),M(0x222),s*.1,.05,.3));
    add(g,new THREE.SphereGeometry(.07,8,8),M(0x222),0,-.05,.32);
  }
  g.position.set(1.35,4.2,1);
  sc.add(g);
  fx.push({m:g,vx:-.28,vy:-2.3,life:3.2,spin:2,floor:1.25});
}

function gift(i){
  dropGift(i);
  beep('gift');
  const n=["وردة حُمرة 🌹","قلب كبير ❤️","أسد الدعم 🦁"][i];
  giftEl.textContent='هدية اللايف: '+n;
  giftEl.classList.add('show');
  setTimeout(()=>giftEl.classList.remove('show'),2400);
}

function resize(){
  const w=innerWidth,h=innerHeight;
  R.setSize(w,h);
  cam.aspect=w/h;
  cam.position.z=h<580?6.3:(w/h<.75?7.2:5.6);
  cam.updateProjectionMatrix();
}
addEventListener('resize',resize);
resize();

let t0=performance.now(),last=t0,sunY=-1.0;
R.setAnimationLoop(()=>{
  const now=performance.now(),dt=Math.min((now-last)/1000,.05);
  last=now;
  const t=(now-t0)/1000;
  
  if(mood!=='neutral'&&now>moodT){
    setMood('neutral',10000);
  }
  
  faceScaleCur += (faceScaleTarget - faceScaleCur) * 0.14;
  facePlate.scale.set(faceScaleCur, faceScaleCur, 1);

  // حركة طبيعية لطرف الطرحة المنسدل
  hijabTail.rotation.z=Math.sin(t*1.6)*0.035;
  
  if(mood==='smile' || mood==='laugh'){
    girl.position.y=Math.sin(t*2.2)*.03 + Math.abs(Math.sin(t*7.5))*.055;
    headGroup.rotation.z=Math.sin(t*3.2)*.04;
    headGroup.rotation.y=Math.sin(t*2.0)*.05;
    rightArmGroup.rotation.z=Math.sin(t*7)*.14; // تلويح لطيف بالذراع
    leftArmGroup.rotation.z=Math.sin(t*2)*.03;
    facePlate.material.color.setRGB(1.0, 0.99, 0.99);
  } else if(mood==='angry'){
    girl.position.y=Math.sin(t*2)*.025;
    headGroup.rotation.z=Math.sin(t*32)*.045;
    headGroup.rotation.y=Math.sin(t*18)*.04;
    rightArmGroup.rotation.z=-0.12 + Math.sin(t*24)*.05;
    facePlate.material.color.setRGB(1.0, 0.87, 0.87);
  } else if(mood==='shy'){
    girl.position.y=Math.sin(t*1.8)*.03;
    headGroup.rotation.z=0.06 + Math.sin(t*1.4)*.02;
    headGroup.rotation.y=-0.06;
    rightArmGroup.rotation.z=Math.sin(t*1.6)*.03;
    facePlate.material.color.setRGB(1.0, 0.96, 0.97);
  } else {
    // neutral
    girl.position.y=Math.sin(t*1.9)*.03;
    headGroup.rotation.z=Math.sin(t*1.1)*.025;
    headGroup.rotation.y=Math.sin(t*0.7)*.035;
    rightArmGroup.rotation.z=Math.sin(t*1.6)*.04;
    leftArmGroup.rotation.z=Math.sin(t*1.5)*.02;
    facePlate.material.color.setRGB(1.0, 1.0, 1.0);
  }
  
  sunY=Math.min(1.7,sunY+dt*.03);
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

/* ===== منطق القصة واللعب (بإيقاع مريح وتحت تحكم اللاعب) ===== */
let hearts=0,spawnId=0,stage=0;
const SKY=[
  'linear-gradient(180deg,#5b3b8c 0%,#d95b8c 42%,#ff9f7a 75%,#ffe6b0 100%)',
  'linear-gradient(180deg,#3d92eb 0%,#89cdfc 52%,#ffe79e 100%)',
  'linear-gradient(180deg,#d85d87 0%,#ff9468 55%,#ffd078 100%)',
  'linear-gradient(180deg,#0f0a2c 0%,#281758 58%,#593585 100%)'
];

function setSky(i){
  const e=$('#sky');
  e.style.opacity=0;
  setTimeout(()=>{
    e.style.background=SKY[Math.min(i,3)];
    e.style.opacity=1;
    sun.visible=i<3;
  },450);
}

let laneToggle=0;
function spawn(){
  if(stage!==1) return;
  const bad=Math.random()<.36, d=document.createElement('div');
  d.className='cm'+(bad?' bad':'');
  d.textContent=rnd(bad?TXT.bad:TXT.sweet);
  // توزيع التعليقات على اليمين واليسار داخل الشاشة بدون تغطية الوجه أو قص الأطراف
  laneToggle=(laneToggle+1)%2;
  if(laneToggle===0){
    d.style.left=(12 + Math.floor(Math.random()*28))+'px';
  }else{
    d.style.right=(12 + Math.floor(Math.random()*28))+'px';
  }
  
  const hit=(ev)=>{
    ev.stopPropagation();
    if(d.dataset.done)return;
    d.dataset.done=1;
    const r=d.getBoundingClientRect();
    d.style.top=r.top+'px';
    d.style.bottom='auto';
    d.style.transform='none';
    if(bad){
      d.classList.add('shatter');
      beep('bad');
      setMood('angry',2400);
      steam();
      say(rnd(TXT.badSay));
    } else {
      d.classList.add('pop');
      beep('sweet');
      setMood(hearts%2===0?'smile':'laugh',2400);
      burst(6);
      hearts++;
      goalTxt.textContent=`${Math.min(hearts,TXT.need)}/${TXT.need}`;
      bar.style.width=Math.min(100,hearts/TXT.need*100)+'%';
      if(hearts>=TXT.need){
        clearInterval(spawnId);
        stage=1.5;
        setTimeout(()=>{layer.innerHTML='';},600);
        say(TXT.toQuiz,{
          btnText:'شوف أسئلة المتابعين ◀',
          onNext:()=>questions(0)
        });
      }else{
        say(rnd(TXT.sweetSay));
      }
    }
    setTimeout(()=>d.remove(),380);
  };
  
  d.addEventListener('pointerdown',hit);
  layer.appendChild(d);
  setTimeout(()=>d.remove(),10600);
}

function show(html){
  box.innerHTML=html;
  card.classList.add('on');
}

function questions(i){
  stage=2;
  layer.innerHTML='';
  goalTxt.textContent=`${TXT.need}/${TXT.need}`;
  bar.style.width='100%';
  if(i>=TXT.qs.length){
    setSky(3);
    setMood('shy',5000);
    say(TXT.toFinal,{
      btnText:'اقرأ التعليق المميز 🌟',
      onNext:()=>final()
    });
    return;
  }
  const q=TXT.qs[i];
  setSky(i);
  setMood('shy',4000);
  say("سؤال جديد من المتابعين… اختار لها الإجابة الصح!");
  show(`<h2>${q.q}</h2><p>${q.hint}</p>`+q.o.map((o,k)=>`<button class="opt" data-k="${k}">${o}</button>`).join(''));
  
  box.querySelectorAll('.opt').forEach(b=>{
    b.onclick=(e)=>{
      e.stopPropagation();
      if(+b.dataset.k===q.ok){
        card.classList.remove('on');
        setMood('laugh',4500);
        burst(12);
        gift(i%3);
        say(q.good,{
          btnText: i+1 < TXT.qs.length ? 'السؤال التالي ◀' : 'كمّل القصة ◀',
          onNext:()=>questions(i+1)
        });
      } else {
        beep('bad');
        setMood('angry',1800);
        steam();
        say(q.bad);
        b.style.opacity=.45;
        b.disabled=true;
      }
    };
  });
}

function final(){
  stage=3;
  setSky(3);
  setMood('shy',5000);
  say("اللحظة الحاسمة في اللايف… اقرا التعليق براحتك.");
  show(`<h2>${TXT.finalQ}</h2><div class="opt gold" style="cursor:default">🥭 ${TXT.finalMsg}</div>
  <button class="opt" data-k="y">${TXT.yes}</button><button class="opt" data-k="m">${TXT.maybe}</button>`);
  
  box.querySelectorAll('button').forEach(b=>{
    b.onclick=(e)=>{
      e.stopPropagation();
      const y=b.dataset.k==='y';
      card.classList.remove('on');
      setMood(y?'laugh':'shy',12000);
      burst(y?35:14);
      if(y){
        gift(0);
        setTimeout(()=>gift(1),950);
        setTimeout(()=>gift(2),1900);
      }else{
        beep('sweet');
      }
      say(y?TXT.yesEnd:TXT.maybeEnd,{
        speed:36,
        btnText:'ملخص اللايف ✨',
        onNext:()=>{
          show(`<h2>خلص لايف الصبح 🌅✨</h2>
          <p>شكراً إنك عشت الأجواء الحلوة مع شروق.<br>بعتّ لها <b>${taps}</b> تكبيس قلب ❤️ في اللايف!</p>
          <button class="opt" onclick="location.reload()">إعادة اللايف من البداية 🔄</button>`);
        }
      });
    };
  });
}

$('#go').onclick=(e)=>{
  e.stopPropagation();
  $('#start').remove();
  stage=0.5;
  setMood('neutral',10000);
  say(TXT.intro,{
    btnText:'ابدأ التفاعل 🌸',
    onNext:()=>{
      stage=1;
      setMood('smile',2000);
      say(TXT.startPlay);
      spawn();
      spawnId=setInterval(spawn,1750);
    }
  });
};

// تهيئة أولية
say(TXT.intro);
</script>
</body>
</html>
'''

with open('f:/Shorouk/game/index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)
print('Successfully written f:/Shorouk/game/index.html')

dl_path = r'c:\Users\sh_be\Downloads\live-shorouk.html'
with open(dl_path, 'w', encoding='utf-8') as f:
    f.write(html_template)
print(f'Successfully updated {dl_path}')
