from selenium.webdriver.common.by import By
from utils.self_healing_locator import SelfHealingLocator


class LoginPage:

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")

    FALLBACK_LOGIN_BTN = (
        By.XPATH,
        "//input[@type='submit']"
    )

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):

        self.driver.find_element(
            *self.USERNAME
        ).send_keys(username)

        self.driver.find_element(
            *self.PASSWORD
        ).send_keys(password)

        SelfHealingLocator.find_element(
            self.driver,
            self.LOGIN_BTN,
            self.FALLBACK_LOGIN_BTN
        ).click()