from pages.base_page import BasePage


class DashboardPage(BasePage):

    profile_icon = "//img[@id='profile-click-icon']"
    logout_button = "//div[contains(text(), 'Log out')]"
    authentications_popup =  "//*[text()='✕']"

    def authentication(self):
        self.click(self.authentications_popup)

    def profile_ico(self):
        self.click(self.profile_icon)

    def logout(self):
        self.click(self.logout_button)
