from pages.login_page import LoginPage


def test_locked_user_login(driver):

    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)

    login.login(
        "locked_out_user",
        "secret_sauce"
    )

    assert "locked out" in driver.page_source