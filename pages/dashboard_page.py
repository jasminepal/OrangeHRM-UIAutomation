
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.pim_menu = (By.XPATH, "//span[text()='PIM']")
        self.user_dropdown = (By.XPATH, "//p[@class='oxd-userdropdown-name']")
        self.logout_link = (By.XPATH, "//a[text()='Logout']")

    def navigate_to_pim(self):
        action = ActionChains(self.driver)
        pim_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.pim_menu)
        )
        action.move_to_element(pim_element).click().perform()

    def logout(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.user_dropdown)
        )
        self.driver.find_element(*self.user_dropdown).click()
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.logout_link)
        )
        self.driver.find_element(*self.logout_link).click()
