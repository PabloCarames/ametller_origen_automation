from pages.base_page import BasePage
from locators.ios.login_locators import LoginLocatorsIOS


class LoginPageIOS(BasePage):

    def login(self, email, password):
        self.type(LoginLocatorsIOS.EMAIL_INPUT, email)
        self.type(LoginLocatorsIOS.PASSWORD_INPUT, password)
        self.click(LoginLocatorsIOS.LOGIN_BUTTON)
