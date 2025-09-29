from utils.driver_setup import start_driver
from pages.open_app import calendarpage
from pages.search_event import search_page
from pages.change_save import savepage
from pages.create_event import eventpage
from pages.find_element import element_pages
from pages.find_event import event_pages
from pages.delete import delete_pages
import pytest
import logging 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
@pytest.fixture(scope="module")
def driver():
    driver = start_driver()
    driver.press_keycode(4)  
    yield driver
    driver.quit()

def test_open_app(driver):
    open_app=calendarpage(driver)
    open_app.scroll_up()
    open_app.open_calendar()
    logging.info("open app test passed")
def test_create_event(driver):
    create=eventpage(driver)
    create.add_event()
    create.event_button()
    create.title()
    logging.info("create event test passed")
def test_change_save(driver):
    changing=savepage(driver)
    changing.change_date()
    changing.save_event()
    logging.info("changing test passed")
def test_search_event(driver):
    searching=search_page(driver)
    searching.search_event()
    logging.info("search test passed")
def test_find_element(driver):
    finding_element=element_pages(driver)
    finding_element.find_element()
    logging.info("finding element test passed")
def test_find_event(driver):
    finding_event=event_pages(driver)
    finding_event.find_event()
    logging.info("finding event test passed")
def test_delete(driver):
    deleting=delete_pages(driver)
    deleting.delete()
    logging.info("delete test passed")