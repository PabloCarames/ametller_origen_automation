# config/driver_factory.py
import os
from appium import webdriver
from appium.options.ios import XCUITestOptions
from appium.options.android import UiAutomator2Options
from config.capabilities import get_android_caps, get_ios_caps, BROWSERSTACK_URL, LOCAL_APPIUM_URL


def create_driver(platform: str, use_browserstack: bool = False):
    platform = platform.lower()

    try:
        if platform == "android":
            caps = get_android_caps(use_browserstack)
            options = UiAutomator2Options().load_capabilities(caps)

        elif platform == "ios":
            caps = get_ios_caps(use_browserstack)
            options = XCUITestOptions().load_capabilities(caps)

        else:
            raise ValueError(f"Platform '{platform}' not supported")

        # Selecciona servidor según modo
        server_url = BROWSERSTACK_URL if use_browserstack else LOCAL_APPIUM_URL

        driver = webdriver.Remote(server_url, options=options)
        driver.implicitly_wait(10)

        print(f"\n{'='*50}")
        print(f"✅ Driver creado: {platform.upper()}")
        print(f"🌐 Servidor: {'BrowserStack' if use_browserstack else 'Local'}")
        print(f"{'='*50}\n")

        return driver

    except Exception as e:
        raise RuntimeError(f"❌ Error creando driver [{platform}]: {e}")
