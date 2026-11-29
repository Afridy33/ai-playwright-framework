import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PASSWORD = "secret_sauce"  # public demo password shown on the Sauce Demo login page


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    """Log in as a standard user and return the products page, ready to use."""
    LoginPage(page).open().login("standard_user", PASSWORD)

    inventory = InventoryPage(page)
    expect(inventory.title).to_have_text("Products")
    return inventory