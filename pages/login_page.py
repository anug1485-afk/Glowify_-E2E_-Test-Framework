from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    login_btn = (By.XPATH, "//a[contains(@href,'login')]")
    email = (By.XPATH, "//input[@type='email']")
    password = (By.XPATH, "//input[@type='password']")
    submit = (By.XPATH, "//button[contains(text(),'Login')]")

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()

    def enter_email(self, mail):
        self.wait.until(EC.visibility_of_element_located(self.email)).send_keys(mail)

    def enter_password(self, pwd):
        self.driver.find_element(*self.password).send_keys(pwd)

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.submit)).click()
