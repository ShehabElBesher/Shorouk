from playwright.sync_api import sync_playwright
import json

with open('f:/Shorouk/game/assets/textures_b64.json', 'r') as f:
    b64 = json.load(f)

html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@700;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{
  width:1200px;height:630px;overflow:hidden;
  font-family:'Cairo',sans-serif;
  background:radial-gradient(circle at 25% 50%,#ff9f7a 0%,#d94e85 45%,#3b1c63 100%);
  display:flex;align-items:center;justify-content:space-between;
  padding:56px 76px;color:#fff;position:relative;
}}
.glow{{
  position:absolute;width:540px;height:540px;border-radius:50%;
  background:radial-gradient(circle,#ffc83d33,transparent 70%);
  left:40px;top:45px;pointer-events:none;
}}
.text{{max-width:650px;position:relative;z-index:2}}
.badge{{
  display:inline-flex;align-items:center;gap:8px;
  background:#ff2d55;color:#fff;font-weight:900;
  padding:7px 22px;border-radius:99px;font-size:18px;
  margin-bottom:20px;box-shadow:0 6px 18px #ff2d5566;
}}
.badge .dot{{width:10px;height:10px;border-radius:50%;background:#fff;display:inline-block}}
h1{{
  font-size:54px;font-weight:900;line-height:1.25;margin-bottom:18px;
  color:#fff8e8;white-space:nowrap;
  text-shadow:0 4px 18px #00000077;
}}
h1 .grad{{
  background:linear-gradient(180deg,#ffffff 0%,#ffe5a3 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
}}
p{{
  font-size:25px;opacity:.97;line-height:1.65;font-weight:700;
  color:#fff6f0;text-shadow:0 2px 10px #0008;
}}
.face{{
  width:410px;height:410px;border-radius:50%;
  box-shadow:0 22px 65px #00000088, 0 0 0 10px #ffffff38;
  overflow:hidden;display:flex;align-items:center;justify-content:center;
  background:#181322;position:relative;z-index:2;flex-shrink:0;
}}
.face img{{width:112%;height:112%;object-fit:cover}}
</style>
</head>
<body>
<div class="glow"></div>
<div class="text">
  <div class="badge"><span class="dot"></span> LIVE</div>
  <h1><span class="grad">لايف شروق الحياة</span> 🌅</h1>
  <p>لعبة تفكّرك بالأيام الحلوة<br>وبأول مرة شوفتك فيها بكل حب ✨🤍</p>
</div>
<div class="face">
  <img src="{b64['smile']}">
</div>
</body>
</html>'''

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 630})
    page.set_content(html)
    page.wait_for_timeout(1200)
    page.screenshot(path='f:/Shorouk/game/assets/og-cover.jpg')
    browser.close()

print('Rendered updated og-cover.jpg!')
