from appium.webdriver.common.appiumby import AppiumBy

class search_page():
    def __init__(self,driver):
        self.driver=driver
    def search_event(self):
        search=self.driver.find_element("accessibility id","Search")
        search.click()
        input=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("com.google.android.calendar:id/search_text")')
        input.send_keys("Team Meeting")
        self.driver.press_keycode(66)
        back_btn=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Back")')
        back_btn.click()

