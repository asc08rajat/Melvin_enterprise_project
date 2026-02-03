
import pytest
from selenium.common.exceptions import WebDriverException
from framework.fake_webdriver import FakeWebDriver, Locator
from framework.page_objects import DashboardPage

class TestUiModule2:
    @pytest.fixture
    def driver(self):
        d = FakeWebDriver()
        yield d
        d.quit()

    @pytest.mark.parametrize("case_id,mode", [(1, 'pass'), (2, 'pass'), (3, 'pass'), (4, 'assert'), (5, 'pass'), (6, 'pass'), (7, 'pass'), (8, 'missing'), (9, 'disabled'), (10, 'pass'), (11, 'slow'), (12, 'pass'), (13, 'pass'), (14, 'pass'), (15, 'pass'), (16, 'pass'), (17, 'pass'), (18, 'pass'), (19, 'pass'), (20, 'pass'), (21, 'webdriver'), (22, 'pass'), (23, 'pass'), (24, 'pass'), (25, 'pass'), (26, 'assert'), (27, 'pass'), (28, 'pass'), (29, 'pass'), (30, 'missing'), (31, 'pass'), (32, 'pass'), (33, 'pass'), (34, 'pass'), (35, 'pass'), (36, 'pass'), (37, 'pass'), (38, 'pass'), (39, 'pass'), (40, 'disabled'), (41, 'pass'), (42, 'webdriver'), (43, 'disabled'), (44, 'webdriver'), (45, 'pass'), (46, 'pass'), (47, 'pass'), (48, 'webdriver'), (49, 'slow'), (50, 'missing')])
    def test_02_case_ui(self, driver, case_id, mode):
        # Typical step logs are emitted from driver/page objects.
        if "ui" == "ui":
            DashboardPage().open(driver)
            if mode == "assert":
                DashboardPage().assert_title(actual="Dashbord", expected="Dashboard")
            else:
                DashboardPage().assert_title(actual="Dashboard", expected="Dashboard")
            return

        driver.get("/app/ui")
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
