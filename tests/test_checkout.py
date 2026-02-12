import logging
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from data.login_data import VALID_USER


LOGGER =logging.getLogger(__name__)


def test_add_to_cart_and_checkout(driver):

    LOGGER.info("Starting test: test_add_to_cart_and_checkout")

    login = LoginPage(driver)

    login.login(
        VALID_USER.username,
        VALID_USER.password
    )

    assert login.is_login_successful()
    LOGGER.info("Login successful")

    LOGGER.info("Adding backpack to cart and navigating to cart page")
    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()
    LOGGER.info("Navigated to cart page")

    cart = CartPage(driver)
    assert cart.is_item_in_cart()
    LOGGER.info("Item is present in the cart")
