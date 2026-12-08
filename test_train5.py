from playwright.sync_api import Page,expect
import pytest

@pytest.fixture
def test_url():
    return "https://www.google.com"

@pytest.fixture
def test_elements():
    return {
        "search":"www.digikala.com"
    }

def test_search_digikala(
        page:Page,
        test_url:str,
        test_elements:dict[str]
     ):
    page.goto(test_url)
    m=page.locator("#ti6dpd")
    m.type(test_elements["search"])
    m.press("Enter")

    robot=page.locator("#captcha-form")
    robot.click(button="left")


    expect(page.get_by_text("Why did this happen?"))
