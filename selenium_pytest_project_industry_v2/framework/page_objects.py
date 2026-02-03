
from dataclasses import dataclass
from .fake_webdriver import Locator, FakeWebDriver
from .logger import get_logger

log = get_logger()

@dataclass(frozen=True)
class HardwareControlPage:
    def open(self, driver: FakeWebDriver):
        driver.get("/app/hardware")
        return self

    def open_module(self, driver: FakeWebDriver, module_id: str):
        # realistic: module id used in locator
        loc = Locator("id", f"hw-{module_id}")
        el = driver.find_element(loc, timeout_s=10)
        driver.click(el)

@dataclass(frozen=True)
class DashboardPage:
    def open(self, driver: FakeWebDriver):
        driver.get("/ui/dashboard")
        return self

    def assert_title(self, actual: str, expected: str):
        log.info(f'Assert title expected="{expected}" actual="{actual}"')
        assert actual == expected
