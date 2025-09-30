import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from pages.add_employee_page import AddEmployeePage
from pages.employee_list_page import EmployeeListPage
import random
import time

@pytest.mark.usefixtures("setup")
class TestOrangeHRM:
    @pytest.mark.sanity
    def test_orangehrm_flow(self):
        login_page = LoginPage(self.driver)
        dashboard_page = DashboardPage(self.driver)
        pim_page = PIMPage(self.driver)
        add_employee_page = AddEmployeePage(self.driver)
        employee_list_page = EmployeeListPage(self.driver)

        # Step 1: Login
        login_page.login("Admin", "admin123")

        # Step 2: Navigate to PIM
        dashboard_page.navigate_to_pim()

        # Step 3: Add employees
        employees = [("John", "Doe"), ("Alice", "Smith"), ("Bob", "Brown"), ("Charlie", "Davis")]
        for first, last in employees:
            print(f"Adding employee: {first} {last}")
            pim_page.go_to_add_employee()
            add_employee_page.add_employee(first, last)
            time.sleep(4)

        # Step 4: Verify each employee in the Employee List (sorted alphabetically)
        pim_page.go_to_employee_list()
        employees_sorted = sorted(employees, key=lambda x: (x[0].lower(), x[1].lower()))
        for first, last in employees_sorted:
            print(f"Searching for: {first} {last}")
            found = employee_list_page.verify_employee(first, last)
            assert found, f"{first} {last} not found!"
            if found:
                print(f"Name Verified: {first} {last}")

        dashboard_page.logout()
        print("Test Completed Successfully")