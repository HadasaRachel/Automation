from selenium.webdriver.common.by import By
import time

from pages.base_page import BasePage


class ForgotPasswodPage(BasePage):
    def __init__(self, driver):
        self.driver = driver
        self.forgot_password_link = (By.LINK_TEXT, "Forgot Password Form")
        self.email_input = (By.ID, "email")
        self.submit_btn = (By.CSS_SELECTOR, ".btn.btn-bg.btn-primary.d-block.w-100")

    @property
    def forgot_password_link_element(self):
        return self.wait_for_clickable(self.forgot_password_link)

    @property
    def email_input_element(self):
        return self.wait_for_visible(self.email_input)

    @property
    def submit_btn_element(self):
        return self.wait_for_clickable(self.submit_btn)

    def put_email(self):
        self.scroll_and_click(self.forgot_password_link_element)
        assert self.driver.title == "Forgot Password form page for Automation Testing Practice"
        self.email_input_element.clear()
        self.email_input_element.send_keys("ydbyd0573@gmail.com")
        self.scroll_and_click(self.submit_btn_element)
        time.sleep(10)
