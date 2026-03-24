import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, driver):
        self.driver = driver
        self.login_link = (By.LINK_TEXT, "Test Login Page")
        self.username = (By.NAME, "username")
        self.password = (By.NAME, "password")
        self.login_button = (By.ID, "submit-login")
        self.message_login = (By.ID, "flash")
        self.logout_button = (By.XPATH, "//a[@href='/logout']")

    @property
    def login_link_element(self):
        return self.wait_for_clickable(self.login_link)

    @property
    def username_element(self):
        return self.wait_for_visible(self.username)

    @property
    def password_element(self):
        return self.wait_for_visible(self.password)

    @property
    def login_element(self):
        return self.wait_for_clickable(self.login_button)

    @property
    def message_login_element(self):
        return self.wait_for_visible(self.message_login)

    @property
    def logout_button_element(self):
        return self.wait_for_visible(self.logout_button)

    def login(self,username,password):
        self.scroll_and_click(self.login_link_element)
        assert self.driver.title == "Test Login Page for Automation Testing Practice"
        self.username_element.clear()
        self.password_element.clear()
        self.username_element.send_keys(username)
        self.password_element.send_keys(password)
        self.scroll_and_click(self.login_element)
