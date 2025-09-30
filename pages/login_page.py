from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.username_xpath = (By.XPATH, "//input[@name='username']")
        self.password_xpath = (By.XPATH, "//input[@name='password']")
        self.login_btn = (By.XPATH, "//button[text() = ' Login ']")
    
    def login(self, username, password):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((self.username_xpath))
        )
        self.driver.find_element(*self.username_xpath).send_keys(username)
        self.driver.find_element(*self.password_xpath).send_keys(password)
        self.driver.find_element(*self.login_btn).click()
