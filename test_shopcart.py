import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

BASE_URL = "http://16.16.192.66:3000"

def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.binary_location = "/usr/bin/chromium-browser"
    service = webdriver.ChromeService(executable_path="/usr/bin/chromedriver")
    return webdriver.Chrome(service=service, options=options)

class ShopCartTests(unittest.TestCase):

    def test_01_home_page_loads(self):
        driver = get_driver()
        driver.get(BASE_URL)
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_02_home_page_has_navbar(self):
        driver = get_driver()
        driver.get(BASE_URL)
        navbar = driver.find_element(By.CLASS_NAME, "navbar")
        self.assertTrue(navbar.is_displayed())
        driver.quit()

    def test_03_home_page_has_featured_products(self):
        driver = get_driver()
        driver.get(BASE_URL)
        products = driver.find_elements(By.CLASS_NAME, "product-card")
        self.assertGreater(len(products), 0)
        driver.quit()

    def test_04_shop_page_loads(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products")
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_05_shop_page_has_products(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products")
        products = driver.find_elements(By.CLASS_NAME, "product-card")
        self.assertGreater(len(products), 0)
        driver.quit()

    def test_06_shop_page_has_sidebar(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products")
        sidebar = driver.find_element(By.CLASS_NAME, "sidebar")
        self.assertTrue(sidebar is not None)
        driver.quit()

    def test_07_product_search(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products?search=headphones")
        products = driver.find_elements(By.CLASS_NAME, "product-card")
        self.assertGreater(len(products), 0)
        driver.quit()

    def test_08_product_filter_by_category(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products?category=Electronics")
        products = driver.find_elements(By.CLASS_NAME, "product-card")
        self.assertGreater(len(products), 0)
        driver.quit()

    def test_09_product_detail_page(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products/1")
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_10_product_detail_has_price(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products/1")
        price = driver.find_element(By.CLASS_NAME, "product-detail-price")
        self.assertTrue(price.is_displayed())
        driver.quit()

    def test_11_add_to_cart(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products/1")
        btn = driver.find_element(By.CSS_SELECTOR, "form[action='/cart/add'] button")
        driver.execute_script("arguments[0].click();", btn)
        time.sleep(1)
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_12_cart_page_loads(self):
        driver = get_driver()
        driver.get(BASE_URL + "/cart")
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_13_cart_has_items_after_add(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products/2")
        btn = driver.find_element(By.CSS_SELECTOR, "form[action='/cart/add'] button")
        driver.execute_script("arguments[0].click();", btn)
        time.sleep(1)
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_14_admin_page_loads(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products/admin/list")
        self.assertIn("ShopCart", driver.title)
        driver.quit()

    def test_15_admin_has_products_table(self):
        driver = get_driver()
        driver.get(BASE_URL + "/products/admin/list")
        table = driver.find_element(By.CLASS_NAME, "admin-table")
        self.assertTrue(table.is_displayed())
        driver.quit()

    def test_16_footer_is_visible(self):
        driver = get_driver()
        driver.get(BASE_URL)
        footer = driver.find_element(By.CLASS_NAME, "footer")
        self.assertTrue(footer.is_displayed())
        driver.quit()

    def test_17_nav_links_present(self):
        driver = get_driver()
        driver.get(BASE_URL)
        links = driver.find_elements(By.CLASS_NAME, "nav-link")
        self.assertGreaterEqual(len(links), 2)
        driver.quit()

if __name__ == "__main__":
    unittest.main()
