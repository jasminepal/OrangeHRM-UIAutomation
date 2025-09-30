
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class EmployeeListPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.table_rows = (By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")
        self.next_button = (By.XPATH, "//button[contains(@class, 'oxd-pagination-page-item--previous-next')]/i[contains(@class, 'bi-chevron-right')]")  # Update this XPATH if your next button is different

    def verify_employee(self, first_name, last_name):
        while True:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located(self.table_rows)
            )
            rows = self.driver.find_elements(*self.table_rows)
            found = False
            for row in rows:
                if first_name in row.text and last_name in row.text:
                    print(f"Name Verified: {first_name} {last_name}")
                    return True
            try:
                next_btn = self.driver.find_element(*self.next_button)
                if not next_btn.is_enabled() or 'disabled' in next_btn.get_attribute('class'):
                    break
                next_btn.click()
                WebDriverWait(self.driver, 10).until(EC.staleness_of(rows[0]))
            except Exception:
                break
        return False
