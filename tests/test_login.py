import re

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage

PASSWORD = "secret_sauce"  # public demo password shown on the Sauce Demo login page


def test_valid_user_can_log_in(page: Page):
    login_page = LoginPage(page).open()

    login_page.login("standard_user", PASSWORD)

    expect(page).to_have_url(re.compile(r"/inventory\.html"))


def test_locked_out_user_sees_error(page: Page):
    login_page = LoginPage(page).open()

    login_page.login("locked_out_user", PASSWORD)

    expect(login_page.error_message).to_contain_text("locked out")
    expect(page).not_to_have_url(re.compile(r"/inventory\.html"))