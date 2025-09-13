import time

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#from selenium.webdriver.common.by import By

class LoginPage:
    #alway add comment everywhere in you code
    # Login Page
    textbox_username_id = "Email"
    textbox_password_id = "Password"
    button_login_xpath = "//button[@type='submit']"
    link_logout_linktext = "Logout"

    def __init__(self,driver):
        self.driver=driver

    def setUserName(self, username):
        #Below is the Selenium 3 code and need to be replaced.
        #self.driver.find_element_by_id(self.textbox_username_id).clear()
        #self.driver.find_element_by_id(self.textbox_username_id).send_keys(username)

        #This is Selenium 4 code which is latest ver is being used by this Framework
        self.driver.find_element(By.ID,self.textbox_username_id).clear()
        self.driver.find_element(By.ID,self.textbox_username_id).send_keys(username)


    def setPassword(self, password):
        self.driver.find_element(By.ID,self.textbox_password_id).clear()
        self.driver.find_element(By.ID,self.textbox_password_id).send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.button_login_xpath).click()

    def clickLogout(self):
        self.driver.find_element_by_link_text(self.link_logout_linktext).click()
