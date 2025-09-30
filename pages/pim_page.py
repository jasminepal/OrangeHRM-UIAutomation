
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PIMPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.add_employee_button = (By.XPATH, "//a[text()='Add Employee']")
        self.employee_list_button = (By.XPATH, "//a[text()='Employee List']")

    def go_to_add_employee(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.add_employee_button)
        )
        self.driver.find_element(*self.add_employee_button).click()

    def go_to_employee_list(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.employee_list_button)
        )
        self.driver.find_element(*self.employee_list_button).click()
