from pages.base_page import BasePage


class LoginPage(BasePage):

    username_input = "//input[@placeholder='Enter your mail']"
    password_input = "//input[@type='password']"
    login_button = "//button[@type='submit']"
    error_message = "//p[contains(text(),'Invalid email!')]"

    def login(self, username, password):
        self.enter_text(self.username_input, username)
        self.enter_text(self.password_input, password)
        self.click(self.login_button)

    def username_field_visible(self):
        return self.is_visible(self.username_input)

    def password_field_visible(self):
        return self.is_visible(self.password_input)

    def login_button_visible(self):
        return self.is_visible(self.login_button)

    def get_error_message(self):
        return self.get_text(self.error_message)