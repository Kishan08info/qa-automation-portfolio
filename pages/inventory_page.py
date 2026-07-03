from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page object for the product listing page shown after login."""

    PAGE_TITLE = ".title"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    ITEM_PRICES = ".inventory_item_price"

    def add_item_to_cart(self, item_slug: str):
        """item_slug example: 'sauce-labs-backpack' """
        self.click(f"[data-test='add-to-cart-{item_slug}']")

    def remove_item_from_cart(self, item_slug: str):
        self.click(f"[data-test='remove-{item_slug}']")

    def get_cart_count(self) -> int:
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.get_text(self.CART_BADGE))

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def sort_by(self, option_value: str):
        """option_value examples: 'lohi' (price low->high), 'hilo', 'az', 'za'"""
        self.page.locator(self.SORT_DROPDOWN).select_option(option_value)

    def get_all_prices(self) -> list[float]:
        raw_prices = self.page.locator(self.ITEM_PRICES).all_inner_texts()
        return [float(p.replace("$", "")) for p in raw_prices]
