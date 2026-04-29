# pages/base_page.py
import allure
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class BasePage:

    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    # ── Esperas ────────────────────────────────────────────
    def wait_for_element(self, locator, timeout=None):
        t = timeout or self.DEFAULT_TIMEOUT
        try:
            return WebDriverWait(self.driver, t).until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Element {locator} not found after {t}s")

    def wait_for_element_visible(self, locator, timeout=None):
        t = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, t).until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator, timeout=None):
        t = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, t).until(EC.element_to_be_clickable(locator))

    # ── Acciones básicas ───────────────────────────────────
    def click(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()

    def type_text(self, locator, text, clear_first=True):
        element = self.wait_for_element_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.wait_for_element_visible(locator).text

    def is_displayed(self, locator, timeout=5) -> bool:
        try:
            self.wait_for_element_visible(locator, timeout=timeout)
            return True
        except TimeoutException:
            return False

    # ── Scroll ─────────────────────────────────────────────
    def scroll_down(self):
        size = self.driver.get_window_size()
        start_x = size["width"] // 2
        start_y = int(size["height"] * 0.8)
        end_y = int(size["height"] * 0.2)
        self.driver.swipe(start_x, start_y, start_x, end_y, 800)

    def scroll_to_element(self, text):
        """Scroll hasta encontrar elemento por texto (Android)"""
        locator = (
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("{text}"))',
        )
        return self.driver.find_element(*locator)

    # ── Screenshots ────────────────────────────────────────
    def take_screenshot(self, name="screenshot"):
        screenshot = self.driver.get_screenshot_as_png()
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)

    # ── App control ────────────────────────────────────────
    def reset_app(self):
        self.driver.reset()

    def background_app(self, seconds=3):
        self.driver.background_app(seconds)
