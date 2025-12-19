from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    cart_item = (By.CLASS_NAME, "inventory_item_name")

    def get_cart_item_name(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.cart_item)
        ).text

