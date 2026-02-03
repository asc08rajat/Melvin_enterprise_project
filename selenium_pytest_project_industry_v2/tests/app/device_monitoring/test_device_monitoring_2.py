
import pytest
from selenium.common.exceptions import WebDriverException
from framework.fake_webdriver import FakeWebDriver, Locator
from framework.page_objects import DashboardPage

class TestDeviceMonitoringModule2:
    @pytest.fixture
    def driver(self):
        d = FakeWebDriver()
        yield d
        d.quit()

    @pytest.mark.parametrize("case_id,mode", [(1, 'pass'), (2, 'pass'), (3, 'pass'), (4, 'pass'), (5, 'pass'), (6, 'pass'), (7, 'disabled'), (8, 'pass'), (9, 'missing'), (10, 'pass'), (11, 'pass'), (12, 'pass'), (13, 'slow'), (14, 'pass'), (15, 'pass'), (16, 'slow'), (17, 'pass'), (18, 'pass'), (19, 'pass'), (20, 'pass'), (21, 'pass'), (22, 'pass'), (23, 'pass'), (24, 'disabled'), (25, 'missing'), (26, 'pass'), (27, 'pass'), (28, 'pass'), (29, 'pass'), (30, 'pass'), (31, 'pass'), (32, 'pass'), (33, 'pass'), (34, 'pass'), (35, 'pass'), (36, 'pass'), (37, 'pass'), (38, 'pass'), (39, 'pass'), (40, 'pass'), (41, 'webdriver'), (42, 'pass'), (43, 'pass'), (44, 'pass'), (45, 'pass'), (46, 'pass'), (47, 'pass'), (48, 'disabled'), (49, 'pass'), (50, 'pass')])
    def test_02_case_device_monitoring(self, driver, case_id, mode):
        # Typical step logs are emitted from driver/page objects.
        if "device_monitoring" == "ui":
            DashboardPage().open(driver)
            if mode == "assert":
                DashboardPage().assert_title(actual="Dashbord", expected="Dashboard")
            else:
                DashboardPage().assert_title(actual="Dashboard", expected="Dashboard")
            return

        driver.get("/app/device_monitoring")
        if mode == "missing":
            driver.find_element(Locator("css", "missing-element"), timeout_s=10)
        elif mode == "slow":
            driver.find_element(Locator("css", "slow-element"), timeout_s=3)
        elif mode == "disabled":
            el = driver.find_element(Locator("css", "disabled-button"), timeout_s=10)
            driver.click(el)
        elif mode == "webdriver":
            raise WebDriverException("Browser crashed unexpectedly while executing command")
        elif mode == "assert":
            assert 1 == 2
        else:
            assert True
