
import pytest
from framework.fake_webdriver import FakeWebDriver
from framework.page_objects import HardwareControlPage

class TestHardwareControlContextAware:
    @pytest.fixture
    def driver(self):
        d = FakeWebDriver()
        yield d
        d.quit()

    def test_01_availability_on_hardware_module(self, driver):
        page = HardwareControlPage().open(driver)
        # deterministic missing element -> NoSuchElementException
        page.open_module(driver, module_id="missing-status")
