import pytest
from time import sleep

from Datas import data
from Locators import locator

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException

# Wait
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class Test_loginPage:


    @pytest.fixture
    def boot(self):

        chrome_options = Options()
        chrome_options.add_argument("--incognito")
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=chrome_options)
        # self.driver = webdriver.Chrome(service=Service,options=chrome_options)
        self.driver.get(data.WebData().url)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        yield
        self.driver.quit()
    def enterText(self, locator, textvalue):
        self.wait = WebDriverWait(self.driver, 10)
        element = self.wait.until(ec.presence_of_element_located((By.XPATH, locator)))
        element.clear()
        element.send_keys(textvalue)

    def clickButton(self, locator):
        self.wait = WebDriverWait(self.driver, 10)
        return self.wait.until(ec.presence_of_element_located((By.XPATH, locator)))

    def findElementByXpath(self, locator):
        self.driver.find_element(by=By.XPATH, value=locator)

    def quit(self):
        self.driver.quit()

    def test_login(self,boot):
    #def login(self):
        try:
            for row in range(2, data.WebData().rowCount() + 1):
                Data = data.WebData().readData(row, 2)
                password = data.WebData().readData(row, 3)
                self.enterText(locator.WebLocator().usernamelocator, Data)
                self.enterText(locator.WebLocator().passwordlocator, password)
                self.clickButton(locator.WebLocator().loginbuttonlocator).click()
                sleep(5)
                if self.driver.current_url == data.WebData().dashboardURL:
                    print("Logged in Successfully")
                    try:
                        menu_button = WebDriverWait(self.driver, 15).until(
                            ec.element_to_be_clickable((By.ID, locator.WebLocator().menubarlocator))
                        )
                        menu_button.click()
                        sleep(1)

                        # Wait for logout link to appear, then click
                        logout_link = WebDriverWait(self.driver, 10).until(
                            ec.element_to_be_clickable((By.ID, locator.WebLocator().logoutlocator))
                        )
                        logout_link.click()
                        sleep(1)

                        print("Logged out successfully")
                    except Exception:
                        print(" Logout not found, continuing...")
                else:
                    # print(" Login Unsuccessful")
                    data.WebData().writeData(row, 4, "Invalid Credentials")
        except NoSuchElementException as e:
            print(e)








