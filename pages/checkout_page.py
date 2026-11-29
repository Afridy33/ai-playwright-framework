import re
from decimal import Decimal

from playwright.sync_api import Page


def to_money(text: str) -> Decimal:
    """Turn text like 'Item total: $39.98' into Decimal('39.98')."""
    return Decimal(re.search(r"\d+\.\d{2}", text).group())


class CheckoutPage:
    """Sauce Demo checkout: your details, then the order overview."""

    def __init__(self, page: Page):
        self.page = page
        # Step 1: your information
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        # Step 2: overview
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.subtotal_label = page.locator('[data-test="subtotal-label"]')
        self.tax_label = page.locator('[data-test="tax-label"]')
        self.total_label = page.locator('[data-test="total-label"]')

    def fill_details(self, first: str, last: str, postcode: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postcode)
        self.continue_button.click()

    def sum_of_item_prices(self) -> Decimal:
        self.total_label.wait_for()  # make sure the overview has loaded
        return sum(to_money(p) for p in self.item_prices.all_inner_texts())

    def subtotal(self) -> Decimal:
        return to_money(self.subtotal_label.inner_text())

    def tax(self) -> Decimal:
        return to_money(self.tax_label.inner_text())

    def total(self) -> Decimal:
        return to_money(self.total_label.inner_text())