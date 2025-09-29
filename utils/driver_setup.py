from appium import webdriver
from appium.options.android import UiAutomator2Options
def start_driver():
    options=UiAutomator2Options()
    options.set_capability("platformName","Android")
    options.set_capability("deviceName","Android Emulator")
    options.set_capability("appPackage","com.google.android.apps.nexuslauncher")
    options.set_capability("appActivity",".NexusLauncherActivity")
    options.set_capability("noReset",True)

    driver=webdriver.Remote("http://localhost:4723",options=options)
    driver.implicitly_wait(10)
    return driver