from pages.base_page import BasePage
from locators.android.login_locators import LoginLocatorsAndroid


class LoginPageAndroid(BasePage):

    def login(self, email, password):
        self.type(LoginLocatorsAndroid.EMAIL_INPUT, email)
        self.type(LoginLocatorsAndroid.PASSWORD_INPUT, password)
        self.click(LoginLocatorsAndroid.LOGIN_BUTTON)
