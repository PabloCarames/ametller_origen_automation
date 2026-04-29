from selenium.webdriver.common.by import By


class LoginLocatorsAndroid:
    EMAIL_INPUT = (By.ACCESSIBILITY_ID, "email_input")
    PASSWORD_INPUT = (By.ACCESSIBILITY_ID, "password_input")
    LOGIN_BUTTON = (By.ACCESSIBILITY_ID, "login_button")
