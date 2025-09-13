import pytest
from selenium import webdriver
from pageObjects.LoginPage import LoginPage
import time
from datetime import datetime
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
from utilities.Logger_config import setup_logger
from utilities import XLUtils

class Test_002_DDT_Login:

    cur_dt = datetime.now().strftime("%Y%m%d_%H%M%S")

    baseURL = ReadConfig.getApplicationURL()
    path = ".//TestData/LoginData.xlsx"

    # Setup the logger for this application
    app_logger = setup_logger('no commerce app', '.\\Logs\\automation.log')

    #logger = LogGen.loggen()
    #logger.debug("Class msg")

    def test_login_ddt(self, setup):
        self.app_logger.info("******* Starting Test_002_DDT_Login Test **********")
        self.app_logger.info("******* Starting Login DDT Test **********")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.lp = LoginPage(self.driver)

        self.rows = XLUtils.getRowCount(self.path, 'Sheet1')
        print('Number of rows...', self.rows)
        lst_status = []

        for r in range(2, self.rows + 1):
            self.user = XLUtils.readData(self.path, 'Sheet1', r, 1)
            self.password = XLUtils.readData(self.path, 'Sheet1', r, 2)
            self.exp = XLUtils.readData(self.path, 'Sheet1', r, 3)

            self.lp.setUserName(self.user)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(5)

            act_title = self.driver.title
            exp_title = "Dashboard / nopCommerce administration"

            if act_title == exp_title:
                if self.exp == 'Pass':
                    self.app_logger.info("**** passed ****")
                    self.lp.clickLogout();
                    lst_status.append("Pass")
                elif self.exp == 'Fail':
                    self.app_logger.info("**** failed ****")
                    self.lp.clickLogout();
                    lst_status.append("Fail")

            elif act_title != exp_title:
                if self.exp == 'Pass':
                    self.app_logger.info("**** failed ****")
                    lst_status.append("Fail")
                elif self.exp == 'Fail':
                    self.app_logger.info("**** passed ****")
                    lst_status.append("Pass")
            print(lst_status)
        if "Fail" not in lst_status:
            self.app_logger.info("******* DDT Login test passed **********")
            self.driver.close()
            assert True
        else:
            self.app_logger.error("******* DDT Login test failed **********")
            self.driver.close()
            assert False

        self.app_logger.info("******* End of Login DDT Test **********")
        self.app_logger.info("**************** Completed  TC_LoginDDT_002 ************* ");