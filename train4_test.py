import pytest
from playwright.sync_api import Page, expect

@pytest.fixture
def login_credentials():
    return {
        "username":"mohann.shirnegar@gmail.com",
        "password":"09215359918",
    }
@pytest.fixture(scope="session")
def base_url():
    return "https://www.google.com"

def test_page(
        page:Page,
        base_url:str,
        login_credentials:dict[str,str]
    ):
    page.goto(base_url)
    page.get_by_role("link", name="Sign in").click()
    iu=page.locator("#identifierId")
    expect(iu).to_be_visible()
    iu.type(login_credentials["username"])
    page.get_by_role("button",name="Next").click()

    expect(page.locator("span", has_text="Couldn’t sign you in")).to_be_visible()

