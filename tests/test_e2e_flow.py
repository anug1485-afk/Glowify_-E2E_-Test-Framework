# tests/test_e2e_flow.py

import os
import time
import pandas as pd
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.driver_setup import get_driver


# -------- Helper Function: Take Screenshot --------
def take_screenshot(driver, name="screenshot"):
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    path = f"screenshots/{name}_{timestamp}.png"
    driver.save_screenshot(path)
    return path


# -------- Glowify Flow Class --------
class GlowifyFlow:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # LOGIN
    def login(self, email, password):
        login_icon = (By.XPATH, "//a[contains(@href,'/login')]")
        self.wait.until(EC.element_to_be_clickable(login_icon)).click()

        email_field = (By.NAME, "email")
        password_field = (By.NAME, "password")
        login_button = (By.XPATH, "//button[text()='Login']")

        self.wait.until(EC.visibility_of_element_located(email_field)).send_keys(email)
        self.driver.find_element(*password_field).send_keys(password)
        self.driver.find_element(*login_button).click()

        # Wait until login success
        self.wait.until(lambda d: "/login" not in d.current_url)
        print("✅ Login successful!")

    # Navigate to Lipsticks
    def open_shop_lipsticks(self):
        shop_menu = (By.XPATH, "//a[text()='Shop']")
        lipsticks_link = (By.XPATH, "//a[text()='Lipsticks']")
        self.wait.until(EC.element_to_be_clickable(shop_menu)).click()
        self.wait.until(EC.element_to_be_clickable(lipsticks_link)).click()
        print("✅ Navigated to Lipsticks page")

    # Add first product to cart
    def add_first_product_to_cart(self):
        add_buttons = (By.CLASS_NAME, "add-cart")
        first_button = self.wait.until(EC.element_to_be_clickable(add_buttons))
        first_button.click()
        print("✅ First product added to cart")

    # Go to checkout
    def go_to_checkout(self):
        cart_icon = (By.XPATH, "//a[contains(@href,'/cart')]")
        checkout_button = (By.XPATH, "//a[contains(@href,'/checkout')]")
        self.wait.until(EC.element_to_be_clickable(cart_icon)).click()
        self.wait.until(EC.element_to_be_clickable(checkout_button)).click()
        print("✅ Navigated to Checkout page")


# -------- TEST CASE WITH SCREENSHOT & EXCEL REPORT --------
def test_full_e2e_flow():
    driver = get_driver()
    driver.get("https://glowify-cosmetics-site.onrender.com/")

    flow = GlowifyFlow(driver)

    # List to store results
    test_results = []

    try:
        # LOGIN
        try:
            flow.login("gomathitesting@vtsdesigns.com", "Goma@vts123")
            test_results.append({"Test Case": "Login", "Status": "Pass", "Screenshot": ""})
        except Exception:
            screenshot = take_screenshot(driver, "login_fail")
            test_results.append({"Test Case": "Login", "Status": "Fail", "Screenshot": screenshot})
            raise

        # SHOP -> LIPSTICKS
        try:
            flow.open_shop_lipsticks()
            test_results.append({"Test Case": "Open Lipsticks", "Status": "Pass", "Screenshot": ""})
        except Exception:
            screenshot = take_screenshot(driver, "lipsticks_fail")
            test_results.append({"Test Case": "Open Lipsticks", "Status": "Fail", "Screenshot": screenshot})
            raise

        # ADD TO CART
        try:
            flow.add_first_product_to_cart()
            test_results.append({"Test Case": "Add to Cart", "Status": "Pass", "Screenshot": ""})
        except Exception:
            screenshot = take_screenshot(driver, "add_to_cart_fail")
            test_results.append({"Test Case": "Add to Cart", "Status": "Fail", "Screenshot": screenshot})
            raise

        # CHECKOUT
        try:
            flow.go_to_checkout()
            assert "checkout" in driver.current_url.lower()
            test_results.append({"Test Case": "Checkout", "Status": "Pass", "Screenshot": ""})
        except Exception:
            screenshot = take_screenshot(driver, "checkout_fail")
            test_results.append({"Test Case": "Checkout", "Status": "Fail", "Screenshot": screenshot})
            raise

        print("✅ Full E2E flow completed successfully!")

    finally:
        driver.quit()
        # Export Excel report
        if not os.path.exists("reports"):
            os.makedirs("reports")
        df = pd.DataFrame(test_results)
        df.to_excel("reports/test_report.xlsx", index=False)
        print("📊 Excel report generated: reports/test_report.xlsx")