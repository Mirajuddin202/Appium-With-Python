import pytest
from appium import webdriver
from appium.options.common import AppiumOptions


@pytest.fixture(scope="module")
def driver():
    desired_caps = {
        "platformName": "android",
        "appium:platformVersion": "14",
        "appium:appPackage": "com.arcone.arcone",
        "appium:appActivity": "com.arcone.arcone.MainActivity",
        "appium:app": "D:\\Apk\\mobile.apk",
        "appium:automationName": "UiAutomator2"
    }

    url = 'http://127.0.0.1:4723'
    driver = webdriver.Remote(url, options=AppiumOptions().load_capabilities(desired_caps))
    driver.implicitly_wait(30)
    yield driver

    try:
        driver.quit()
    except Exception as e:
        print(f"⚠️ Warning during driver.quit(): {e}")