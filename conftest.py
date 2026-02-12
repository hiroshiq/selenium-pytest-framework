import logging
import pytest
from selenium import webdriver

from config.browser_type import Browser
from config.web_settings import BROWSER, BASE_URL, IMPLICIT_WAIT

LOGGER = logging.getLogger(__name__)


@pytest.fixture
def driver():
    #Setup : create a browser instance
    LOGGER.info('starting test')
    LOGGER.info(f'browser used: {BROWSER}')

    match BROWSER:
        case Browser.CHROME:
            driver = webdriver.Chrome()
        case Browser.FIREFOX:
            driver = webdriver.Firefox()
        case Browser.EDGE:
            driver = webdriver.Edge()
        case _:
            raise ValueError("Unsupported browser")

    LOGGER.info(f'base url: {BASE_URL}')
    driver.maximize_window()
    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.get(BASE_URL)

    yield driver

    LOGGER.info('ending test')
    driver.quit()
