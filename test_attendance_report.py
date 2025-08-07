import time
import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.common import AppiumOptions
import os
from utils.setup import driver

def test_attendance_report_search(driver):
    my_button = driver.find_element(AppiumBy.ID, "com.android.permissioncontroller:id/permission_deny_button")
    my_button.click()
    driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@text='Enter Email']").send_keys("azmin@excelbd.com")
    driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@text='Enter Password']").send_keys("D!m77(2SJ,5j")
    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Login']").click()
    my_button = driver.find_element(AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_one_time_button")
    my_button.click()
    driver.back()
    time.sleep(5)

    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "HR").click()
    time.sleep(5)
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "My Attendance").click()
    time.sleep(5)

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='From']").click()
    driver.find_element(AppiumBy.XPATH, "//android.view.View[@content-desc='03 August 2025']").click()
    driver.find_element(AppiumBy.XPATH, "	//android.widget.Button[@resource-id='android:id/button1']").click()
    time.sleep(5)

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='To']").click()
    driver.find_element(AppiumBy.XPATH, "	//android.view.View[@content-desc='06 August 2025']").click()
    driver.find_element(AppiumBy.XPATH, "	//android.widget.Button[@resource-id='android:id/button1']").click()
    time.sleep(5)

    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='All']").click()
    driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='On Leave']").click()
    time.sleep(5)

    print("🔍 Validating if data is present or not...")

    try:
        no_data = driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='No data found']")
        print(" Validation failed: No data found on the screen.")
        assert False, "Search returned no data!"
    except:
        print(" Validation passed: Data found on the screen.")
        time.sleep(5)

    screenshot_dir = "screenshots"
    os.makedirs(screenshot_dir, exist_ok=True)
    screenshot_path = os.path.abspath(os.path.join(screenshot_dir, "attendance_on_leave_results.png"))
    driver.save_screenshot(screenshot_path)
    print(f" Screenshot saved to: {screenshot_path}")

