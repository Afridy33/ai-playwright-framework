from playwright.sync_api import expect

BACKPACK = "sauce-labs-backpack"


def test_adding_item_shows_count_in_cart_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)

    expect(inventory_page.cart_badge).to_have_text("1")


def test_removing_item_clears_cart_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.remove_from_cart(BACKPACK)

    expect(inventory_page.cart_badge).to_be_hidden()