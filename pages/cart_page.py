from pages.base_page import BasePage


class CartPage(BasePage):
    """Page object for the shopping cart page."""

    CART_ITEM = ".cart_item"
    CHECKOUT_BUTTON = "#checkout"
    CONTINUE_SHOPPING_BUTTON = "#continue-shopping"

    def get_item_count(self) -> int:
        return self.page.locator(self.CART_ITEM).count()

    def start_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
