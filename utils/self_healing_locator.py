from selenium.common.exceptions import NoSuchElementException

class SelfHealingLocator:

    @staticmethod
    def find_element(driver, primary_locator, fallback_locator=None):

        try:
            return driver.find_element(*primary_locator)

        except NoSuchElementException:

            if fallback_locator:
                return driver.find_element(*fallback_locator)

            raise Exception("Element not found")
