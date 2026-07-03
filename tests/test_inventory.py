import pytest
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_add_single_item_updates_cart_badge(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)

    inventory_page.add_item_to_cart("sauce-labs-backpack")

    assert inventory_page.get_cart_count() == 1


@pytest.mark.regression
def test_add_multiple_items_updates_cart_badge(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)

    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.add_item_to_cart("sauce-labs-bike-light")
    inventory_page.add_item_to_cart("sauce-labs-bolt-t-shirt")

    assert inventory_page.get_cart_count() == 3


@pytest.mark.regression
def test_removing_item_decrements_cart_badge(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.add_item_to_cart("sauce-labs-bike-light")

    inventory_page.remove_item_from_cart("sauce-labs-backpack")

    assert inventory_page.get_cart_count() == 1


@pytest.mark.regression
def test_sort_products_price_low_to_high(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)

    inventory_page.sort_by("lohi")
    prices = inventory_page.get_all_prices()

    assert prices == sorted(prices)


@pytest.mark.regression
def test_sort_products_price_high_to_low(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)

    inventory_page.sort_by("hilo")
    prices = inventory_page.get_all_prices()

    assert prices == sorted(prices, reverse=True)
