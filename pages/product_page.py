from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def go_to_lipsticks(self):

        print("➡️ Clicking Shop menu")

        shop_menu = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Shop')]"))
        )
        shop_menu.click()

        print("➡️ Clicking Lipsticks")

        lipstick = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Lipsticks')]"))
        )
        lipstick.click()

        print("✅ Lipsticks page opened")

    def add_product_to_cart(self):

        print("➡️ Adding product to cart")

        add_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "(//button[contains(text(),'Add to cart')])[1]"))
        )
        add_btn.click()

        print("✅ Product added to cart")

    def go_to_checkout(self):

        print("➡️ Going to cart / checkout")

        cart_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'cart')]"))
        )
        cart_btn.click()

        checkout_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Checkout')]"))
        )
        checkout_btn.click()

        print("✅ Checkout page opened")