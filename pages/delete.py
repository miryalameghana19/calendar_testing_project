from appium.webdriver.common.appiumby import AppiumBy
class delete_pages():
    def __init__(self,driver):
        self.driver=driver
    def delete(self):
        more_options=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("More options")')
        more_options.click()

        delete=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Delete")')
        delete.click()
        conform=self.driver.find_element(AppiumBy.XPATH,'//android.widget.Button[@resource-id="android:id/button1"]')
        conform.click()