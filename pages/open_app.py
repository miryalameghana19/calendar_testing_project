from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.interaction import Interaction
from selenium.webdriver.common.actions.pointer_input import PointerInput
class calendarpage():
    def __init__(self,driver):
        self.driver=driver
    def scroll_up(self):
        size=self.driver.get_window_size()
        start_x=size["width"]//2
        start_y=size["height"]*0.2
        end_y=size["height"]*0.8
        finger=PointerInput("touch","finger")
        action=ActionBuilder(self.driver,mouse=finger)
        action.pointer_action.move_to_location(int(start_x),int(end_y))
        action.pointer_action.pointer_down()
        action.pointer_action.move_to_location(int(start_x),int(start_y))
        action.pointer_action.pointer_up()
        action.perform()
    def open_calendar(self):
        calendar=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Calendar")')
        calendar.click()
        