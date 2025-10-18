import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
 
class TestRegister:
 
    @pytest.fixture(autouse=True)
    def setup_and_teardown(self):
        print("Launching Chrome browser and opening Hyr Tutorials page...")
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://www.hyrtutorials.com/p/add-padding-to-containers.html")
        time.sleep(3)
        print("Page loaded successfully.")
        yield
        print("Closing the browser...")
        time.sleep(2)
        self.driver.quit()
        print("Browser closed successfully.")
 
    def test_click_register_button_using_descendant(self):
        print("Locating Register button using descendant axis...")
        # XPath using descendant axis
        register_btn = self.driver.find_element(By.XPATH, "//div[@class='buttons']/descendant::button[text()='Register']")
        register_btn.click()
        print("Register button clicked successfully.")
        time.sleep(3)