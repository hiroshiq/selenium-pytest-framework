import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

LOGGER = logging.getLogger(__name__)
\
class CartPage(BasePage):

    CART_ITEM = (By.CLASS_NAME, "inventory_item_name")

    def is_item_in_cart(self):
        LOGGER.info('checking if item is in cart')
        return self.find(self.CART_ITEM).is_displayed()
