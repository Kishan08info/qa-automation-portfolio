import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.smoke
def test_end_to_end_checkout_completes_successfully(logged_in_page):
    """Full happy-path flow: add item -> cart -> checkout -> confirmation.
    This is the kind of critical-path test that would run on every build
    in a CI pipeline, since it touches nearly every part of the app.
    """
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    assert cart_page.get_item_count() == 1
    cart_page.start_checkout()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_customer_info("Sai", "Kishan", "92108")
    checkout_page.finish_order()

    assert checkout_page.get_confirmation_message() == "Thank you for your order!"


@pytest.mark.regression
def test_checkout_requires_first_name(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    cart_page.start_checkout()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_customer_info("", "Kishan", "92108")

    assert checkout_page.has_error()
