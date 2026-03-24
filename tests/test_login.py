import time
from pages.login_page import LoginPage

def test_success_login(driver):
    page = LoginPage(driver)
    page.login("practice","SuperSecretPassword!")
    page.wait_for_url("/secure")
    assert page.message_login_element.text == "You logged into a secure area!"
    assert "Logout" in page.logout_button_element.text

def test_wrong_user_login(driver):
    page = LoginPage(driver)
    page.login("jjjjjjj", "SuperSecretPassword!")
    assert page.message_login_element.text == "Your username is invalid!"
    page.wait_for_url("/login")
    time.sleep(3)

def test_wrong_password_login(driver):
    page = LoginPage(driver)
    page.login("practice", "wrongPaass!")
    assert page.message_login_element.text == "Your password is invalid!"
    page.wait_for_url("/login")
    time.sleep(3)

