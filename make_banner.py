from playwright.sync_api import sync_playwright
import json

with open('f:/Shorouk/game/assets/textures_b64.json', 'r') as f:
    b64 = json.load(f)

html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{
  width:1200px;height:630px;overflow:hidden;
  font-family:'Cairo',sans-serif;
  background:radial-gradient(circle at 75% 50%,#ff9f7a 0%,#d94e85 45%,#3b1c63 100%);
  display:flex;align-items:center;justify-content:space-between;
  padding:60px 80px;color:#fff;
}}
.text{{max-width:620px}}
.badge{{
  display:inline-flex;align-items:center;gap:8px;
  background:#ff2d55;color:#fff;font-weight:900;
  padding:6px 20px;border-radius:99px;font-size:18px;
  margin-bottom:20px;box-shadow:0 4px 15px #ff2d5566;
}}
h1{{
  font-size:74px;font-weight:900;line-height:1.15;margin-bottom:18px;
  background:linear-gradient(#fff,#ffe8b8);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 4px 12px #0008);
}}
p{{font-size:24px;opacity:.95;line-height:1.6;font-weight:700;text-shadow:0 2px 8px #0008}}
.face{{
  width:440px;height:440px;border-radius:50%;
  box-shadow:0 20px 60px #00000077, 0 0 0 10px #ffffff33;
  overflow:hidden;display:flex;align-items:center;justify-content:center;
  background:#1a1024;
}}
.face img{{width:105%;height:105%;object-fit:cover}}
</style>
</head>
<body>
<div class="text">
  <div class="badge">LIVE 🔴</div>
  <h1>لايف شروق 🌅</h1>
  <p>لعبة تفاعلية ثلاثية الأبعاد ✨<br>عيش أجواء لايف الصبح والتفاعل مع شروق!</p>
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
    page.wait_for_timeout(1000)
    page.screenshot(path='f:/Shorouk/game/assets/og-cover.jpg')
    browser.close()

print('Rendered beautiful og-cover.jpg with embedded face!')
