from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddEmployeePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.first_name_field = (By.NAME, "firstName")
        self.last_name_field = (By.NAME, "lastName")
        self.save_button = (By.XPATH, "//button[@type='submit']")

    def add_employee(self, first_name, last_name):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.first_name_field)
        )
        self.driver.find_element(*self.first_name_field).send_keys(first_name)
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.last_name_field)
        )
        self.driver.find_element(*self.last_name_field).send_keys(last_name)
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.save_button)
        )
        self.driver.find_element(*self.save_button).click()
