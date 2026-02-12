import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

LOGGER = logging.getLogger(__name__)

class LoginPage(BasePage):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")

    def login(self, username, password):
        LOGGER.info(f'setting username: {username} to the username field')
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def is_login_successful(self):
        LOGGER.info('checking if login was successful by verifying URL contains "inventory"')
        return "inventory" in self.driver.current_url
