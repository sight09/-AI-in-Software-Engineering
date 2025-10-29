# filename: test_login.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import unittest

class LoginTest(unittest.TestCase):
    def setUp(self):
        # Use Chrome; ensure chromedriver is on PATH or provide executable_path
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")  # remove for visible run
        self.driver = webdriver.Chrome(options=options)
        self.base_url = "https://example.com/login"  # replace with actual login page

    def test_valid_login(self):
        driver = self.driver
        driver.get(self.base_url)
        # Replace selectors with page-specific IDs/classes
        driver.find_element(By.ID, "username").send_keys("valid_user")
        driver.find_element(By.ID, "password").send_keys("correct_password")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(1)
        # assert redirect or presence of logout button
        assert "dashboard" in driver.current_url or driver.find_element(By.ID, "logout")

    def test_invalid_login(self):
        driver = self.driver
        driver.get(self.base_url)
        driver.find_element(By.ID, "username").send_keys("invalid_user")
        driver.find_element(By.ID, "password").send_keys("wrong_password")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(0.5)
        # assert error message appears
        err = driver.find_element(By.CLASS_NAME, "login-error")
        assert "invalid" in err.text.lower()

    def tearDown(self):
        # Capture screenshot for report
        timestamp = int(time.time())
        self.driver.save_screenshot(f"screenshot_{timestamp}.png")
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
    
#pip install selenium
# Download chromedriver that matches Chrome version (or geckodriver for Firefox)
#python test_login.py
