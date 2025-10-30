import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep


@pytest.fixture(scope="module")
def setup_driver():
    """Setup Chrome driver"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


def test_extract_sorted_products(setup_driver):
    driver = setup_driver

    # --- Login Details ---
    URL = "https://www.saucedemo.com/"
    USERNAME = "standard_user"
    PASSWORD = "secret_sauce"

    # --- Step 1: Open login page ---
    driver.get(URL)

    # --- Step 2: Login ---
    driver.find_element(By.ID, "user-name").send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    # --- Step 3: Wait for product page ---
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
    )

    # --- Step 4: Sort dropdown select "Name (Z to A)" ---
    sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_dropdown.select_by_visible_text("Name (Z to A)")
    sleep(2)  # wait for sorting

    # --- Step 5: Extract product names and prices ---
    product_names = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    product_prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")

    products = [(name.text, price.text) for name, price in zip(product_names, product_prices)]

    # --- Step 6: Print top 3 ---
    print("\nTop 3 Products After Sorting (Z → A):")
    for title, price in products[:3]:
        print(f"• {title} — {price}")

    # --- Step 7: Assert at least 3 products exist ---
    assert len(products) >= 3, "Less than 3 products found!"