import pytest
from selenium import webdriver
from pageObjects.LoginPage import LoginPage
import time
from datetime import datetime
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
from utilities.Logger_config import setup_logger


class Test_001_Login:
    #baseURL = "https://admin-demo.nopcommerce.com/login"
    #username = "admin@yourstore.com"
    #password = "admin"
    cur_dt = datetime.now().strftime("%Y%m%d_%H%M%S")

    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUseremail()
    password = ReadConfig.getPassword()

    # Setup the logger for this application
    app_logger = setup_logger('no commerce app', '.\\Logs\\automation.log')

    #logger = LogGen.loggen()
    #logger.debug("Class msg")


    def test_homePageTitle(self,setup):
        self.app_logger.info("*************** Test_001_Login *****************")
        self.app_logger.info("****Started Home page title test ****")
        self.driver = setup
        self.app_logger.info("****Opening URL****")
        self.driver.get(self.baseURL)
        act_title = self.driver.title

        time.sleep(2)

        #datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        #cur_dt = datetime.now().strftime("%Y%m%d_%H%M%S")
        #print(cur_dt)

        if act_title=="nopCommerce demo store. Login":
            self.app_logger.info("**** Home page title test passed ****")
            self.driver.close()
            assert True
        else:
            self.app_logger.error("**** Home page title test failed****")
            self.driver.save_screenshot(".\\ScreenShots\\"+"test_homePageTitle"+Test_001_Login.cur_dt+".png")
            self.driver.close()
            assert False

    def test_login(self, setup):

        self.app_logger.info("****Started Login Test****")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.lp=LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        act_title2=self.driver.title

        time.sleep(2)

        if act_title2=="Dashboard / nopCommerce administration":
            self.app_logger.info("****Login test passed ****")
            self.driver.close()
            assert True
        else:
            self.app_logger.info("****Login test failed ****")
            self.driver.save_screenshot(".\\Screenshots\\" + "test_homePageTitle"+Test_001_Login.cur_dt+".png")
            self.driver.close()
            assert False