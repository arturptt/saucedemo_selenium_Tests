from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    def add_to_cart(self, item_name):
        item_loc = f"add-to-cart-{item_name}"
        self.driver.find_element(By.ID, item_loc).click()


    def remove_from_cart(self, item_name):
        item_loc = f"remove-{item_name}"
        self.driver.find_element(By.ID, item_loc).click()


    def cart_count(self):
        try:
            return int(self.driver.find_element(By.CSS_SELECTOR, "span.shopping_cart_badge").text)
        except:
            return 0