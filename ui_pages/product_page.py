from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    first_product = (By.CLASS_NAME, "inventory_item_name")
    add_to_cart = (By.CLASS_NAME, "btn_inventory")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    def get_product_name(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.first_product)
        ).text

    def add_product_to_cart(self):
        self.driver.find_element(*self.add_to_cart).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_icon).click()
