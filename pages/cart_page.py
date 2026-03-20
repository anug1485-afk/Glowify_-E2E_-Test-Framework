    def add_to_cart(self):

        print("➡️ Adding to cart")

        add_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add to Cart')]"))
        )
        add_btn.click()

        print("✅ Added to cart")