from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy


class LoginLocatorsIOS:
    # Cookies
    BTN_ACCEPT_COOKIES = (AppiumBy.ACCESSIBILITY_ID, "ACCEPTAR TOTES LES COOKIES")
    BTN_REJECT_COOKIES = (AppiumBy.ACCESSIBILITY_ID, "REBUTJAR")
    BTN_CONFIG_COOKIES = (AppiumBy.ACCESSIBILITY_ID, "Configurar cookies")

    # Notifications
    BTN_SEGUIR = (AppiumBy.ACCESSIBILITY_ID, "SEGÜENT")
    BTN_ALLOW = (AppiumBy.ACCESSIBILITY_ID, "Allow")
    BTN_DONT_ALLOW = (AppiumBy.ACCESSIBILITY_ID, "Don’t Allow")

    # Geolocalizacion
    BTN_SEGUIR = (AppiumBy.ACCESSIBILITY_ID, "SEGÜENT")
    BTN_ALLOW_WHILE_USING_APP = (AppiumBy.ACCESSIBILITY_ID, "Allow While Using App")
    BTN_ALLOW_ONCE = (AppiumBy.ACCESSIBILITY_ID, "Allow Once")
    BTN_DONT_ALLOW = (AppiumBy.ACCESSIBILITY_ID, "Don’t Allow")

    # Login fields (puedes verlos ahora en el inspector)
    BTN_INICIAR_SESION = (AppiumBy.ACCESSIBILITY_ID, "INICIAR SESSIÓ")
    BTN_REGISTRO = (AppiumBy.ACCESSIBILITY_ID, "INICIAR SESSIÓ")
    INPUT_EMAIL = (AppiumBy.ACCESSIBILITY_ID, "nombre_del_campo_email_en_inspector")
    INPUT_PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "nombre_del_campo_pass_en_inspector")
    BTN_LOGIN = (AppiumBy.ACCESSIBILITY_ID, "ENTRAR")
