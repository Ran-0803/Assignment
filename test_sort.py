import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def setup(request):
    """Fixture to set up and tear down WebDriver"""
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    driver = webdriver.Chrome(service=Service(), options=chrome_options)
    driver.get("https://www.saucedemo.com/")

    # Login (specific to SauceDemo demo site)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Attach driver to class instance so test methods can access it
    request.cls.driver = driver
    yield
    driver.quit()


@pytest.mark.usefixtures("setup")
class TestSortAndCart:

    @pytest.mark.parametrize("sort_option", [
        "Price (low to high)",
        "Price (high to low)",
        "Name (A to Z)"
    ])
    def test_sort_and_add_to_cart(self, sort_option):
        driver = self.driver

        # Wait for products to load
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item"))
        )

        #  Select sort option
        sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort_dropdown.select_by_visible_text(sort_option)

        #Get first product details
        first_product = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]
        product_name = first_product.find_element(By.CLASS_NAME, "inventory_item_name").text
        product_price = first_product.find_element(By.CLASS_NAME, "inventory_item_price").text

        # Add product to cart
        first_product.find_element(By.TAG_NAME, "button").click()

        # Go to cart
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        #  Verify details
        cart_item = driver.find_element(By.CLASS_NAME, "cart_item")
        cart_name = cart_item.find_element(By.CLASS_NAME, "inventory_item_name").text
        cart_price = cart_item.find_element(By.CLASS_NAME, "inventory_item_price").text
        quantity = cart_item.find_element(By.CLASS_NAME, "cart_quantity").text

        assert cart_name == product_name, f"Name mismatch! Expected {product_name}, got {cart_name}"
        assert cart_price == product_price, f"Price mismatch! Expected {product_price}, got {cart_price}"
        assert quantity == "1", f"Quantity mismatch! Expected 1, got {quantity}"

        # 6️⃣ Continue shopping
        driver.find_element(By.ID, "continue-shopping").click()
