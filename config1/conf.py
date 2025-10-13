from datetime import datetime
import pytest
from playwright.sync_api import Page, sync_playwright
from pytest_playwright.pytest_playwright import browser
from datetime import datetime
import os

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(15000)
        yield page
        browser.close()

'''@pytest.fixture(scope="function")
def page(context):
    context.tracing.start(screenshots=True, sources=True)
    page = context.new_page()
    yield page
    test_name = os.environ.get('PYTEST_CURRENT_TEST').split(':')[-1].split(' ')[0]
    context.tracing.stop(path=f"traces/{test_name}.zip")'''