from playwright.sync_api import sync_playwright
import time
import os

os.makedirs('f:/Shorouk/game/previews/game_screens', exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 420, 'height': 800})
    
    logs = []
    page.on('console', lambda msg: logs.append(f'[{msg.type}] {msg.text}'))
    page.on('pageerror', lambda err: logs.append(f'[ERROR] {err}'))
    
    file_url = 'file:///f:/Shorouk/game/index.html'
    page.goto(file_url)
    time.sleep(1.0)
    page.screenshot(path='f:/Shorouk/game/previews/game_screens/01_start.png')
    
    # Click start button directly via JS
    page.evaluate("document.querySelector('#go').click()")
    time.sleep(1.5)
    page.screenshot(path='f:/Shorouk/game/previews/game_screens/02_neutral.png')
    
    # Switch to smile
    page.evaluate("setMood('smile', 10000)")
    time.sleep(1.0)
    page.screenshot(path='f:/Shorouk/game/previews/game_screens/03_smile.png')
    
    # Switch to angry
    page.evaluate("setMood('angry', 10000)")
    time.sleep(1.0)
    page.screenshot(path='f:/Shorouk/game/previews/game_screens/04_angry.png')
    
    # Switch to laugh
    page.evaluate("setMood('laugh', 10000)")
    time.sleep(1.0)
    page.screenshot(path='f:/Shorouk/game/previews/game_screens/05_laugh.png')
    
    browser.close()
    
    print('Playwright test completed successfully!')
    print(f'Captured all 5 screenshots!')
    print(f'Total console logs: {len(logs)}')
    for l in logs:
        print('  ', l)
