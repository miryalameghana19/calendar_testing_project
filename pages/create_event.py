from appium.webdriver.common.appiumby import AppiumBy
class eventpage():
    def __init__(self,driver):
        self.driver=driver
    def add_event(self):
        addevent=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Creation menu")')
        addevent.click()
    def event_button(self):
        event_btn=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Event")')
        event_btn.click()
    def title(self):
        titleinput=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("com.google.android.calendar:id/title")')
        titleinput.send_keys("Team Meeting")
    