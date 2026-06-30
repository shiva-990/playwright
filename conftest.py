import pytest
from playwright.sync_api import sync_playwright
from config import API_URL, HEADLESS, SLOW_MO
from playwright.sync_api import APIRequestContext



@pytest.fixture(scope="session")
def playwright_instance():

    with sync_playwright() as playwright:

        yield playwright



@pytest.fixture(scope="session")
def browser(playwright_instance):

    browser = playwright_instance.chromium.launch(
        headless=HEADLESS,
        slow_mo=SLOW_MO
    )

    yield browser

    browser.close()



@pytest.fixture(scope="function")
def context(browser):

    context = browser.new_context(
        viewport={
            "width": 1920,
            "height": 1080
        }
    )

    yield context

    context.close()



@pytest.fixture(scope="function")
def page(context):

    page = context.new_page()

    yield page

@pytest.fixture(scope="session")
def api_request(playwright_instance):

    request = playwright_instance.request.new_context()

    yield request

    request.dispose()