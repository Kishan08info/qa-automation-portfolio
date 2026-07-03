class BasePage:
    """Common functionality shared by every page object.

    Using a base class keeps each page object file focused on the
    locators and actions specific to that page, instead of re-declaring
    generic wait/click helpers everywhere.
    """

    def __init__(self, page):
        self.page = page

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    def click(self, selector: str):
        self.page.locator(selector).click()

    def fill(self, selector: str, value: str):
        self.page.locator(selector).fill(value)
