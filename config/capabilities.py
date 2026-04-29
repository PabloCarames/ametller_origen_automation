# config/capabilities.py
import os
from dotenv import load_dotenv

load_dotenv()

BS_USERNAME = os.getenv("BROWSERSTACK_USERNAME")
BS_ACCESS_KEY = os.getenv("BROWSERSTACK_ACCESS_KEY")
BS_APP_ID_ANDROID = os.getenv("BROWSERSTACK_APP_ID_ANDROID")
BS_APP_ID_IOS = os.getenv("BROWSERSTACK_APP_ID_IOS")

BROWSERSTACK_URL = f"https://{BS_USERNAME}:{BS_ACCESS_KEY}@hub.browserstack.com/wd/hub"
LOCAL_APPIUM_URL = "http://localhost:4723"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_android_caps(use_browserstack=False):
    if use_browserstack:
        return {
            "platformName": "android",
            "appium:deviceName": "Samsung Galaxy S23",
            "appium:platformVersion": "13.0",
            "appium:automationName": "UiAutomator2",
            "appium:app": BS_APP_ID_ANDROID,  # ← ID del APK subido
            "bstack:options": {
                "projectName": "Ametller Origen",
                "buildName": "Android Build",
                "sessionName": "Android Test",
                "networkLogs": True,
                "debug": True,
                "video": True,
                "appiumVersion": "2.0.0",
            },
        }
    else:
        return {
            "platformName": "Android",
            "appium:deviceName": "Pixel_7",
            "appium:platformVersion": "14.0",
            "appium:app": os.path.join(BASE_DIR, "apps", "AmetllerOrigen_26_03_19.apk"),
            "appium:appPackage": "com.ametller.origen",
            "appium:appActivity": ".MainActivity",
            "appium:automationName": "UiAutomator2",
        }


def get_ios_caps(use_browserstack=False):
    if use_browserstack:
        return {
            "platformName": "ios",
            "appium:deviceName": "iPhone 15",
            "appium:platformVersion": "17",
            "appium:automationName": "XCUITest",
            "appium:app": BS_APP_ID_IOS,
            "bstack:options": {
                "projectName": "Ametller Origen",
                "buildName": "iOS Build",
                "sessionName": "iOS Test",
                "networkLogs": True,
                "debug": True,
                "video": True,
                "appiumVersion": "2.4.1",
            },
        }
    else:
        return {
            "platformName": "iOS",
            "appium:deviceName": "iPhone 15",
            "appium:platformVersion": "17.0",
            "appium:app": os.path.join(BASE_DIR, "apps", "AmetllerOrigen_26_03_19.ipa"),
            "appium:bundleId": "com.ametller.origen",
            "appium:automationName": "XCUITest",
        }
