from playwright.sync_api import sync_playwright
with sync_playwright() as playwright:
    browser=playwright.chromium.launch(headless=False, slow_mo=300)
    context=browser.new_context(
        record_video_dir="video/",
    )
    page=context.new_page()
    page.goto("https://google.com")
    page.fill("textarea[name='q']", "playwright python")
    page.press("textarea[name='q']","Enter")
    context.close()
    browser.close()