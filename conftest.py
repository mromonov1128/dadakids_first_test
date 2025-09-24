# import pytest
# from playwright.sync_api import sync_playwright
#
#
# @pytest.fixture(scope='session')
# def browser():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         yield browser
#         browser.close()
#
#
# @pytest.fixture()
# def context(browser):
#     context = browser.new_context(
#         viewport={'width': 1920, 'height': 1080},
#         record_video_dir='videos/',
#         record_video_size={'width': 1920, 'height': 1080}
#     )
#     context.tracing.start(
#         screenshots=True,
#         snapshots=True,
#         sources=True
#     )
#     yield context
#     context.tracing.stop(path='traces/trace.zip')
#     context.close()
#
#
# @pytest.fixture()
# def page(context):
#     page = context.new_page()
#     yield page
#     page.close()

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope='session')
def browser():
    with sync_playwright() as p:
        # Persistent context -> cache va cookie saqlanadi
        context = p.chromium.launch_persistent_context(
            user_data_dir="userdata",
            headless=False,
            viewport={'width': 1920, 'height': 1080}
        )
        yield context
        context.close()


@pytest.fixture()
def page(browser):
    page = browser.new_page()
    browser.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )
    yield page
    browser.tracing.stop(path='traces/trace.zip')
    page.close()
