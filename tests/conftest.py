# tests/conftest.py
import pytest
import allure
from config.driver_factory import create_driver


def pytest_addoption(parser):
    """Registra los argumentos custom de línea de comandos"""
    parser.addoption(
        "--platform", action="store", default="android", choices=["android", "ios"], help="Plataforma: android | ios"
    )
    parser.addoption(
        "--browserstack", action="store_true", default=False, help="Ejecutar en BrowserStack en lugar de local"
    )


@pytest.fixture(scope="session")
def platform(request):
    return request.config.getoption("--platform")


@pytest.fixture(scope="session")
def use_browserstack(request):
    return request.config.getoption("--browserstack")


@pytest.fixture(scope="function")
def driver(platform, use_browserstack):
    """Crea y destruye el driver en cada test"""
    d = create_driver(platform, use_browserstack)
    yield d
    if d:
        d.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Necesario para detectar fallos en fixture screenshot"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(autouse=True)
def screenshot_on_failure(driver, request):
    """Captura screenshot automático si el test falla"""
    yield
    try:
        if request.node.rep_call.failed:
            screenshot = driver.get_screenshot_as_png()
            allure.attach(screenshot, name=f"FAILURE - {request.node.name}", attachment_type=allure.attachment_type.PNG)
    except Exception:
        pass
