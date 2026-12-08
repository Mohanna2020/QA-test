# from playwright.sync_api import *
# from pytest_playwright.pytest_playwright import new_context
#
# def test_jscript(browser):
#     context=browser.new_context(
#         java_script_enabled=False
#     )
#     page=context.new_page()
#     page.goto("https://www.saucedemo.com")
#     expect(page.locator(".login_logo")).to_be_visible()
#     context.close()
