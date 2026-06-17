import pytest

from pages.login_page import LoginPage


class TestLogin:

    URL = "https://www.zenclass.in/"

    def test_validate_username_field(self, page):

        login_page = LoginPage(page)

        login_page.navigate(self.URL)

        assert login_page.username_field_visible()
        page.screenshot(path="screenshots/validate_username.png")

    def test_validate_password_field(self, page):

        login_page = LoginPage(page)

        login_page.navigate(self.URL)

        assert login_page.password_field_visible()
        page.screenshot(path="screenshots/validate_password.png")

    def test_validate_submit_button(self, page):

        login_page = LoginPage(page)

        login_page.navigate(self.URL)

        assert login_page.login_button_visible()
        page.screenshot(path="screenshots/validate_submit_button.png")

    def test_successful_login(self, page):

        login_page = LoginPage(page)

        login_page.navigate(self.URL)

        login_page.login(
            "shivanisaboji1530@gmail.com",
            "ShivaniSaboji@66"
        )

        assert "zenclass" in page.url.lower()
        page.screenshot(path="screenshots/sucessful_login.png")

    def test_unsuccessful_login(self, page):

        login_page = LoginPage(page)

        login_page.navigate(self.URL)

        login_page.login(
            "shivanisaboi222@gmail.com",
            "fgdfgdfg"
        )

        assert "Invalid" in login_page.get_error_message()
        page.screenshot(path="screenshots/unsucessful_login.png")