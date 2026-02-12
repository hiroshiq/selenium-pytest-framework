import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

LOGGER = logging.getLogger(__name__)

class InventoryPage(BasePage):

    ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def add_backpack_to_cart(self):
        LOGGER.info('adding backpack to cart')
        self.click(self.ADD_BACKPACK_BTN)

    def go_to_cart(self):
        LOGGER.info('navigating to cart page')
        self.click(self.CART_ICON)
