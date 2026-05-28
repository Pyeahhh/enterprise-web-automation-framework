from pages.login_page import LoginPage


def test_empty_login(driver):

    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)

    login.login("", "")

    assert "Epic sadface" in driver.page_source