def test_login_page_title(driver):

    driver.get("https://www.saucedemo.com/")

    assert driver.title == "Swag Labs"