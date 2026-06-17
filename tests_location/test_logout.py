from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


class TestLogout:

    URL = "https://www.zenclass.in/"

    def test_logout_functionality(self, page):

        login_page = LoginPage(page)

        login_page.navigate(self.URL)

        login_page.login(
            "shivanisaboji1530@gmail.com",
            "ShivaniSaboji@66"
        )

        dashboard_page = DashboardPage(page)

        dashboard_page.authentication()
        dashboard_page.profile_ico()
        dashboard_page.logout()

        assert "dashboard" in page.url.lower()
        page.screenshot(path="screenshots/unsucessful_login.png")