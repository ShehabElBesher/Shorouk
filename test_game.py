from playwright.sync_api import sync_playwright
import time
import os

os.makedirs('f:/Shorouk/game/previews/v2_screens', exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    # 1. Verify short responsive viewport from user screenshot (571x494)
    p_short = browser.new_page(viewport={'width': 571, 'height': 494})
    p_short.goto('file:///f:/Shorouk/game/index.html')
    time.sleep(0.9)
    p_short.screenshot(path='f:/Shorouk/game/previews/v2_screens/00_short_571x494.png')
    p_short.evaluate("document.querySelector('#go').click()")
    time.sleep(0.5)
    p_short.evaluate("document.querySelector('#nar').click()")
    time.sleep(0.3)
    p_short.screenshot(path='f:/Shorouk/game/previews/v2_screens/00b_short_3d.png')
    p_short.close()

    # 2. Verify standard portrait viewport (420x840)
    page = browser.new_page(viewport={'width': 420, 'height': 840})

    logs = []
    page.on('console', lambda msg: logs.append(f'[{msg.type}] {msg.text}'))
    page.on('pageerror', lambda err: logs.append(f'[ERROR] {err}'))

    file_url = 'file:///f:/Shorouk/game/index.html'
    page.goto(file_url)
    time.sleep(1.0)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/01_start.png')

    # Click start button
    page.evaluate("document.querySelector('#go').click()")
    time.sleep(0.6)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/02_intro_typing.png')

    # Click narration box to finish typing and show button
    page.evaluate("document.querySelector('#nar').click()")
    time.sleep(0.3)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/02b_intro_ready.png')

    # Click Next button ("ابدأ التفاعل")
    page.evaluate("document.querySelector('#next-btn').click()")
    time.sleep(2.4)

    # Simulate 10 TikTok Tap-Taps at multiple coordinates!
    for x, y in [(90, 320), (320, 290), (140, 250), (290, 380), (100, 410), (310, 230), (85, 280), (330, 360), (120, 440), (305, 310)]:
        page.mouse.click(x, y)
        time.sleep(0.08)

    time.sleep(0.25)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/03_taptap_smile.png')

    # Click a floating comment if present
    cm_count = page.locator('.cm').count()
    print('Visible floating comments:', cm_count)
    if cm_count > 0:
        page.locator('.cm').first.click(force=True)
        time.sleep(0.4)

    # Test angry expression
    page.evaluate("setMood('angry', 10000)")
    time.sleep(0.5)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/04_angry.png')

    # Test shy expression
    page.evaluate("setMood('shy', 10000)")
    time.sleep(0.5)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/05_shy.png')

    # Test quiz stage & laugh + gift + manual next button!
    page.evaluate("clearInterval(spawnId); questions(0);")
    time.sleep(0.4)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/06_quiz.png')
    # Answer question 0 correctly (option index 1)
    page.locator('#box .opt').nth(1).click()
    time.sleep(0.8)
    page.evaluate("document.querySelector('#nar').click()")
    time.sleep(0.3)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/07_laugh_gift_next.png')

    # Test final card text
    page.evaluate("final();")
    time.sleep(0.4)
    page.screenshot(path='f:/Shorouk/game/previews/v2_screens/08_final_card.png')

    tap_text = page.locator('#tap-count').text_content()
    print('Tap counter text:', tap_text)

    browser.close()

    print('Playwright v2 verification completed!')
    for l in logs:
        if '[ERROR]' in l:
            print('ERROR FOUND:', l)
    print(f'Total console messages: {len(logs)}')
