import random
import time
import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.common import AppiumOptions
import os
from datetime import datetime, timedelta
from utils.setup import driver


def test_checkin_and_leave_application(driver):

    driver.find_element(AppiumBy.ID, "com.android.permissioncontroller:id/permission_deny_button").click()
    driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@text='Enter Email']").send_keys("azmin@excelbd.com")
    driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@text='Enter Password']").send_keys("D!m77(2SJ,5j")
    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Login']").click()
    driver.find_element(AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_one_time_button").click()
    driver.back()
    time.sleep(5)
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "HR").click()
    time.sleep(5)
    driver.find_element(AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Check-IN']").click()
    time.sleep(3)
    driver.find_element(AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_one_time_button").click()

    driver.find_element(AppiumBy.XPATH, "//android.view.ViewGroup[@resource-id='com.sec.android.app.camera:id/bottom_area']").click()
    time.sleep(2)
    driver.find_element(AppiumBy.XPATH, "//android.widget.Button[@content-desc='OK']").click()
    time.sleep(5)
    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Check-IN']").click()
    driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().text(\"OK\")").click()
    time.sleep(2)

    driver.back()
    time.sleep(2)
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "HR").click()
    time.sleep(3)

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Leave Application']").click()
    driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.view.ViewGroup").instance(39)').click()
    time.sleep(2)
    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Application']").click()

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Leave Type*']").click()
    driver.find_element(AppiumBy.XPATH, "	//android.widget.TextView[@text='Leave Without Pay']").click()

    start_date = datetime.today()
    from_date = start_date + timedelta(days=random.randint(0, 7))
    to_date = from_date + timedelta(days=random.randint(1, 7))

    from_date_str = from_date.strftime('%d %B %Y')
    to_date_str = to_date.strftime('%d %B %Y')

    print("📅 From Date:", from_date_str)
    print("📅 To Date:", to_date_str)

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='From Date*']").click()
    driver.find_element(AppiumBy.XPATH, f"//android.view.View[@content-desc='{from_date_str}']").click()
    driver.find_element(AppiumBy.ID, "android:id/button1").click()
    time.sleep(1)

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'To Date')]").click()
    driver.find_element(AppiumBy.XPATH, f"//android.view.View[@content-desc='{to_date_str}']").click()
    driver.find_element(AppiumBy.ID, "android:id/button1").click()
    time.sleep(1)

    driver.find_element(AppiumBy.XPATH, "		//android.widget.ScrollView/android.view.ViewGroup/android.widget.EditText[3]").send_keys("I am sick")

    driver.find_element(AppiumBy.XPATH, "	//android.widget.TextView[@text='Apply']").click()
    time.sleep(2)

    try:
        driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='OK']").click()
    except:
        pass


    screenshot_dir = "screenshots"
    os.makedirs(screenshot_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = os.path.abspath(os.path.join(screenshot_dir, f"Application_Leave_{timestamp}.png"))
    driver.save_screenshot(screenshot_path)
    print(f"✅ Screenshot saved to: {screenshot_path}")
