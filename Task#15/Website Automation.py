import time
import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager



class SauceDemoAutomation(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")
        self.wait = WebDriverWait(self.driver, 10)

    def tearDown(self):
        self.driver.quit()


# Test1
    def test_01_locked_out_user(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        error_msg = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
        self.assertTrue(error_msg.is_displayed())

        import time
        time.sleep(5)

# Test2
    def test_02_performance_glitch_user(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("performance_glitch_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        self.wait.until(EC.url_contains("/inventory.html"))

        menu_btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
        )
        menu_btn.click()

        logout_btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
        )
        logout_btn.click()

        self.wait.until(EC.staleness_of(logout_btn))

        login_button = self.wait.until(
            EC.visibility_of_element_located((By.ID, "login-button"))
        )

        self.assertTrue(login_button.is_displayed())

# Test3
    def test_03_problem_user(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("problem_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        self.wait.until(EC.url_contains("/inventory.html"))

        backpack_add = self.wait.until(
            EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
        )
        backpack_add.click()
        time.sleep(1)

        driver.get("https://www.saucedemo.com/cart.html")
        self.wait.until(EC.url_contains("/cart.html"))
        time.sleep(1)

        backpack_remove = self.wait.until(
            EC.element_to_be_clickable((By.ID, "remove-sauce-labs-backpack"))
        )
        backpack_remove.click()
        time.sleep(1)

# Task4
    def test_04_standard_user(self):
        driver = self.driver

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        self.wait.until(EC.url_contains("/inventory.html"))

        add_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn_inventory")
        add_buttons[0].click()
        add_buttons[1].click()

        cart_icon = self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        cart_icon.click()
        self.wait.until(EC.url_contains("/cart.html"))

        time.sleep(5)
        remove_buttons = self.wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".cart_button"))
        )
        remove_buttons[0].click()

        item_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
            )
        )
        item_link.click()
        self.wait.until(EC.url_contains("/inventory-item.html"))
        time.sleep(5)

        driver.back()
        time.sleep(1)
        driver.back()
        self.wait.until(EC.url_contains("/inventory.html"))

        sort_dropdown = self.wait.until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "product_sort_container")
            )
        )
        select = Select(sort_dropdown)
        select.select_by_value("hilo")
        time.sleep(1)

        main_window = driver.current_window_handle

        facebook_icon = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".social_facebook a"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView(true);", facebook_icon
        )
        time.sleep(0.5)
        driver.execute_script("arguments[0].click();", facebook_icon)

        self.wait.until(lambda d: len(driver.window_handles) > 1)
        for window_handle in driver.window_handles:
            if window_handle != main_window:
                driver.switch_to.window(window_handle)
                break

        driver.close()
        driver.switch_to.window(main_window)
        time.sleep(1)

        linkedin_icon = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".social_linkedin a"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView(true);", linkedin_icon
        )
        time.sleep(0.5)
        driver.execute_script("arguments[0].click();", linkedin_icon)

        self.wait.until(lambda d: len(driver.window_handles) > 1)
        for window_handle in driver.window_handles:
            if window_handle != main_window:
                driver.switch_to.window(window_handle)
                break

        driver.close()
        driver.switch_to.window(main_window)
        time.sleep(1)

        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.5)

        menu_btn = self.wait.until(
            EC.presence_of_element_located((By.ID, "react-burger-menu-btn"))
        )
        driver.execute_script("arguments[0].click();", menu_btn)
        time.sleep(1)

        logout_btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
        )
        driver.execute_script("arguments[0].click();", logout_btn)

        self.wait.until(EC.url_to_be("https://www.saucedemo.com/"))
        time.sleep(2)