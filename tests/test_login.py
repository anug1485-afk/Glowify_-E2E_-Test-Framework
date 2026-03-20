from utils.driver_setup import get_driver
from pages.login_page import LoginPage
import time

def test_login():
    driver = get_driver()
    driver.get("https://glowify-cosmetics-site.onrender.com/")

    login = LoginPage(driver)

    login.click_login()
    login.enter_email("gomathitesting@vtsdesigns.com")
    login.enter_password("Goma@vts123")
    login.click_submit()

       # Screenshot save
    driver.save_screenshot("screenshots/login_success.png")

    time.sleep(5)
    driver.quit()
