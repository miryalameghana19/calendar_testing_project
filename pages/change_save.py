from appium.webdriver.common.appiumby import AppiumBy
class savepage():
    def __init__(self,driver):
        self.driver=driver
    def change_date(self):
        date=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Start date: Fri, Sep 12, 2025")')
        date.click()
        number=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("10")')
        number.click()
        ok=self.driver.find_element(AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.google.android.calendar:id/confirm_button"]')
        ok.click()
        self.driver.hide_keyboard()
    def save_event(self):
        save_event=self.driver.find_element(AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.google.android.calendar:id/save"]')
        save_event.click()