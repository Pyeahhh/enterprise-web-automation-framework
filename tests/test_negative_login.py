from pages.login_page import LoginPage

def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("locked_out_user", "wrong_password")

    assert "Epic sadface" in driver.page_source
