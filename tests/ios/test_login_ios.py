# tests/ios/test_login_ios.py
import pytest
from config.driver_factory import create_driver
from pages.ios.login_page import LoginPageIOS


@pytest.mark.smoke
@pytest.mark.login
@pytest.mark.ios
def test_login_valido(driver):
    """Login con credenciales correctas"""
    login_page = LoginPageIOS(driver)
    login_page.login("test@test.com", "123456")


@pytest.mark.regression
@pytest.mark.login
@pytest.mark.ios
def test_login_credenciales_incorrectas(driver):
    """Login con credenciales incorrectas"""
    login_page = LoginPageIOS(driver)
    login_page.login("malo@test.com", "wrong")


@pytest.mark.smoke
@pytest.mark.login
@pytest.mark.ios
def test_login_campo_vacio(driver):
    """Login con campos vacíos"""
    login_page = LoginPageIOS(driver)
    login_page.login("", "")
