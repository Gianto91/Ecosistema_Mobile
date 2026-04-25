from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from appium.webdriver.common.appiumby import AppiumBy

class BasePage:
    def __init__(self, driver, platform):
        self.driver = driver
        self.platform = platform.lower()
        self.wait = WebDriverWait(self.driver, 15)

    def find_element_custom(self, locator_dict, timeout=15):
        # Extrae el método y valor según la plataforma ('android' o 'ios')
        method, value = locator_dict[self.platform]
        
        # Mapeo de strings a constantes de AppiumBy
        by_map = {
            "id": AppiumBy.ID,
            "xpath": AppiumBy.XPATH,
            "accessibility id": AppiumBy.ACCESSIBILITY_ID,
            "class name": AppiumBy.CLASS_NAME,
            "android uiautomator": AppiumBy.ANDROID_UIAUTOMATOR
        }
        
        strategy = by_map.get(method.lower(), AppiumBy.XPATH)
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((strategy, value))
        )

    def click(self, locator_dict):
        self.find_element_custom(locator_dict).click()

    def type_text(self, locator_dict, text):
        el = self.find_element_custom(locator_dict)
        el.clear()
        el.send_keys(text)

    def wait_for_element(self, locator_dict):
        return self.find_element_custom(locator_dict)

    def get_text(self, locator_dict):
        return self.find_element_custom(locator_dict).text

    def is_element_present(self, locator_dict, timeout=3):
        try:
            self.find_element_custom(locator_dict, timeout=timeout)
            return True
        except (TimeoutException, KeyError):
            return False