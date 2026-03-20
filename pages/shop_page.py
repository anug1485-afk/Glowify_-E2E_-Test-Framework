from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ShopPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # ==============================
    # Locators
    # ==============================
    menu_shop = (By.XPATH, "//a[contains(text(),'Shop') or contains(text(),'SHOP')]")
    sub_menu_lipsticks = (By.XPATH, "//a[contains(text(),'Lipsticks')]")

    add_to_cart_buttons = (By.XPATH, "//button[contains(text(),'Add to cart')]")
    cart_icon = (By.XPATH, "//a[contains(@href,'/cart') or contains(@class,'cart')]")
    checkout_button = (By.XPATH, "//button[contains(text(),'Checkout')]")

    # ==============================
    # Actions
    # ==============================
    def open_shop_lipsticks(self):
        """Hover/Click on Shop and then click Lipsticks"""
        # Click Shop menu
        self.wait.until(EC.element_to_be_clickable(self.menu_shop)).click()
        # Click Lipsticks submenu
        self.wait.until(EC.element_to_be_clickable(self.sub_menu_lipsticks)).click()

    def add_first_product_to_cart(self):
        """Click first 'Add to cart' button on product listing"""
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.add_to_cart_buttons))
        if buttons:
            buttons[0].click()
        else:
            raise Exception("No products found to add to cart!")

    def go_to_checkout(self):
        """Click cart icon → checkout"""
        self.wait.until(EC.element_to_be_clickable(self.cart_icon)).click()
        self.wait.until(EC.element_to_be_clickable(self.checkout_button)).click()