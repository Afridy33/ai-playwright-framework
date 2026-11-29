from playwright.sync_api import Page


class InventoryPage:
    """Sauce Demo products page: add and remove items, check the cart badge."""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')

    def add_to_cart(self, product: str):
        self.page.locator(f'[data-test="add-to-cart-{product}"]').click()

    def remove_from_cart(self, product: str):
        self.page.locator(f'[data-test="remove-{product}"]').click()

    def open_cart(self):
        self.cart_link.click()