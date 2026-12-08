import pytest
from playwright.sync_api import Page , expect
@pytest.fixture
def test_setareh():
    return {
        "username":"40409844",
        "password":"3242422473",
    }
@pytest.fixture
def test_url():
    return "https://self.shahroodut.ac.ir"

def test_reserve(
        page:Page,
        test_url:str,
        test_setareh:dict[str,str]
    ):
    page.goto(test_url)
    page.locator("#username").fill(test_setareh["username"])
    page.locator("#password").fill(test_setareh["password"])
    page.get_by_role("button",name="ورود").click()
    expect(page.locator("span",has_text="پیشخوان")).to_be_visible()
