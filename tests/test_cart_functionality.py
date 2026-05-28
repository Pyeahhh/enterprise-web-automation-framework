from pages.login_page import LoginPage
from selenium.webdriver.common.by import By


def test_add_product_to_cart(driver):

    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)

    login.login(
        "standard_user",
        "secret_sauce"
    )

    add_to_cart = driver.find_element(
        By.ID,
        "add-to-cart-sauce-labs-backpack"
    )

    add_to_cart.click()

    cart_badge = driver.find_element(
        By.CLASS_NAME,
        "shopping_cart_badge"
    )

    assert cart_badge.text == "1"