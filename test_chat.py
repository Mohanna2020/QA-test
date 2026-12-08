# # from playwright.sync_api import expect
# #
# # def test_one(page):
# #     page.goto("https://demo.playwright.dev/todomvc/")
# #     todo_place=page.get_by_placeholder("What needs to be done?")
# #     todo_place.fill("test click action")
# #     todo_place.press("Enter")
# #     todo_item=page.get_by_text("Test click action")
# #
# #     expect(todo_item).to_be_visible()
# #     todo_item.click()
# #
# #     expect(todo_item).to_have_class("completed")
# # -------------------------------------------------------------------------------------------------------------
# # from playwright.sync_api import  expect
# #
# # def test_chat(page):
# #     page.goto("https://www.saucedemo.com/")
# #     page.get_by_placeholder("Username").fill("standard_user")
# #     page.locator("#password").fill("secret_sauce")
# #
# #     page.locator("#login-button").click()
# #
# #     expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
# #     ---------------------------------------------------
#
# # from playwright.sync_api import expect
# # def test_login(page):
# #     page.goto("https://www.saucedemo.com/")
# #
# #     page.locator("#user-name").fill("standard_user")
# #     page.locator("#password").fill("secret_sauce")
# #     page.get_by_role("button",name="Login").click()
# #     expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
# #     expect(page.locator(".title")).to_have_text("Products")
# #     page.get_by_role("button",name="Open Menu").click()
# #     page.locator("#logout_sidebar_link").click()
# #     expect(page).to_have_url("https://www.saucedemo.com/")
# #     page.locator("#user-name").fill("standard_user")
# #     page.locator("#password").fill("secretsauce")
# #     page.get_by_role("button",name="Login").click()
# #     error=page.locator("[data-test='error']")
# #     expect(error).to_contain_text("Username and password")
#     # err= page.locator("[data-test='error']")
#     # expect(err).to_be_visible()
#     # expect(err).to_contain_text("Username and password do not")
# # --------------------------------------------------------------------------------------------------------------------------------------------------
# # import pytest
# # from playwright.sync_api import expect
# #
# # @pytest.mark.only_browser("chromium")
# # def test_ch(page):
# #     page.goto("https://google.com")
# #     expect(page).to_have_title("google.com")
# #
# # @pytest.mark.skip_browser("firefox")
# # def test_f(page):
# #     page.goto("https://google.com")
# #     expect(page).to_have_title("google.com")
#
# # ---------------------------------------------------------------------------------------------
# # import pytest
# # from playwright.sync_api import expect
# #
# # @pytest.fixture
# # def open_login(page):
# #     page.goto("https://www.saucedemo.com/inventory.html")
# #     yield page
# #
# # def test_login_page(open_login):
# #     expect(open_login).to_have_title("Swag Labs")
# #
# # import pytest
# # from playwright.sync_api import expect
# #
# # @pytest.fixture
# # def open_homepage(page):
# #     page.goto("https://www.saucedemo.com")
# #     yield  page
# #     print("test completed")
# #
# # def test_homepage_title(open_homepage):
# #     expect(open_homepage).to_have_title("Swag Labs")
# #
# # def test_username_visible(open_homepage):
# #     expect(open_homepage.locator("#user-name")).to_be_visible()
# #
# # def test_password_visible(open_homepage):
# #     expect(open_homepage.locator("#password")).to_be_visible()
# #
# # def test_login_button(open_homepage):
# #     expect(open_homepage.get_by_role("button",name="Login")).to_be_visible()
# # -------------------------------------------------------------------
# import pytest
# from playwright.sync_api import expect
#
# @pytest.fixture(scope="function")
# def loggedin(page):
#     page.goto("https://www.saucedemo.com")
#     page.locator("#user-name").fill("standard_user")
#     page.locator("#password").fill("secret_sauce")
#     page.get_by_role("button",name="Login").click()
#
#     yield page
#
# def test_successful_login(loggedin):
#     expect(loggedin.locator(".title")).to_have_text("Products")
#
# def test_inventory_title(loggedin):
#     expect(loggedin).to_have_title("Swag Labs")
# --------------------------------------------------------------------------------------

import pytest
from playwright.sync_api import expect

@pytest.fixture(scope="function")
def one(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()

    yield page

def test_zero(one):
    shop=one.locator(".inventory_item").first
    shop.get_by_role("button",name="Add to cart").click()
    expect(one.locator(".shopping_cart_badge")).to_have_text("1")

    one.locator(".shopping_cart_link").click()
    expect(one).to_have_url("https://www.saucedemo.com/cart.html")

    one.get_by_role("button",name="Remove").click()
    expect(one.locator(".cart_item")).to_have_count(0)
    expect(one.locator(".shopping_cart_badge")).to_have_count(0)