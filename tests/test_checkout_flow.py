from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_checkout_flow(driver):

    wait = WebDriverWait(driver, 10)

    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)

    login.login(
        "standard_user",
        "secret_sauce"
    )

    add_to_cart = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    )

    add_to_cart.click()

    cart = wait.until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "shopping_cart_link")
        )
    )

    cart.click()

    checkout = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "checkout")
        )
    )

    checkout.click()

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "first-name")
        )
    ).send_keys("Priya")

    driver.find_element(
        By.ID,
        "last-name"
    ).send_keys("QA")

    driver.find_element(
        By.ID,
        "postal-code"
    ).send_keys("560001")

    driver.find_element(
        By.ID,
        "continue"
    ).click()

    assert "checkout-step-two" in driver.current_url