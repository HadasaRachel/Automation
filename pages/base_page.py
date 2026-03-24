from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator):
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        WebDriverWait(self.driver, 10).until(
            lambda d: element.is_displayed() and element.is_enabled()
        )
        return element

    def wait_for_url(self, expected_url):
        WebDriverWait(self.driver, 10).until(
            lambda d: expected_url in d.current_url
        )
        assert expected_url in self.driver.current_url

    def scroll_and_click(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        try:
            element.click()
        except:
            self.driver.execute_script("arguments[0].click();", element)