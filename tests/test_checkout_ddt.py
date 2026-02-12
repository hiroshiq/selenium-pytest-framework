import logging
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.reader import get_csv_data


LOGGER = logging.getLogger(__name__)


@pytest.mark.saucetest
@pytest.mark.parametrize(
    "test_data",
    get_csv_data("data/csv/checkout_data.csv")
)
def test_add_to_cart_and_checkout(driver, test_data):

    LOGGER.info(f"Starting Test Case: {test_data['test_case_id']}")

    login = LoginPage(driver)

    login.login(
        test_data["username"],
        test_data["password"]
    )

    actual_login = login.is_login_successful()
    expected_login = test_data["expected_success"] == "True"

    LOGGER.info(f"Login expected: {expected_login}, actual: {actual_login}")

    assert actual_login == expected_login

    # Hanya lanjut checkout jika login sukses
    if expected_login:

        LOGGER.info("Adding backpack to cart and navigating to cart page")

        inventory = InventoryPage(driver)
        inventory.add_backpack_to_cart()
        inventory.go_to_cart()

        cart = CartPage(driver)

        assert cart.is_item_in_cart()
        LOGGER.info("Item is present in the cart")
