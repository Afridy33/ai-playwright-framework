from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

PRODUCTS = ["sauce-labs-backpack", "sauce-labs-bike-light"]


def test_checkout_totals_add_up(inventory_page):
    for product in PRODUCTS:
        inventory_page.add_to_cart(product)
    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)
    expect(cart.items).to_have_count(len(PRODUCTS))
    cart.checkout()

    checkout = CheckoutPage(inventory_page.page)
    checkout.fill_details("Test", "User", "D01 F5P2")

    expected_subtotal = checkout.sum_of_item_prices()
    assert checkout.subtotal() == expected_subtotal
    assert checkout.total() == checkout.subtotal() + checkout.tax()