from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.interaction import Interaction
class event_pages():
    def __init__(self,driver):
        self.driver=driver
    def find_event(self):
        event = self.driver.find_element(AppiumBy.XPATH, '//android.view.View[@content-desc="Team Meeting, 11:30 AM – 12:30 PM, d36159463@gmail.com"]')
        rect = event.rect
        x = rect['x'] + rect['width'] // 2
        y = rect['y'] + rect['height'] // 2
        finger = PointerInput("touch", "finger")
        action = ActionBuilder(self.driver, mouse=finger)
        action.pointer_action.move_to_location(int(x), int(y))
        action.pointer_action.pointer_down()
        action.pointer_action.pointer_up()
        action.perform()