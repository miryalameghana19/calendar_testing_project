from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.interaction import Interaction
class element_pages():
    def __init__(self,driver):
        self.driver=driver
    def find_element(self):
        element = self.driver.find_element(AppiumBy.XPATH, "//android.view.View[@content-desc='Wednesday 10 September: 1 item']")
        rect = element.rect
        x = rect['x'] + rect['width'] // 2
        y = rect['y'] + rect['height'] // 2
        finger = PointerInput("touch", "finger")
        action = ActionBuilder(self.driver, mouse=finger)
        action.pointer_action.move_to_location(int(x), int(y))
        action.pointer_action.pointer_down()
        action.pointer_action.pointer_up()
        action.perform()    