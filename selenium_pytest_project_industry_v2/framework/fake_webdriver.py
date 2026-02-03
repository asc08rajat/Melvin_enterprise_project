
from dataclasses import dataclass
from selenium.common.exceptions import NoSuchElementException, TimeoutException, ElementNotInteractableException, WebDriverException
from .logger import get_logger

log = get_logger()

@dataclass(frozen=True)
class Locator:
    by: str
    value: str

class FakeWebDriver:
    """
    A lightweight stand-in for WebDriver to generate realistic Selenium exception
    types and step logs quickly (industry often uses mocks/fakes for fast suites).
    """
    def __init__(self, base_url: str = "https://example.test"):
        self.base_url = base_url
        self.current_url = None

    def get(self, path: str):
        self.current_url = self.base_url.rstrip("/") + "/" + path.lstrip("/")
        log.info(f'Navigate url="{self.current_url}"')

    def find_element(self, locator: Locator, timeout_s: int = 10):
        log.info(f'FindElement by="{locator.by}" value="{locator.value}" timeout={timeout_s} url="{self.current_url}"')
        # Deterministic failure patterns based on locator value
        if "missing" in locator.value:
            raise NoSuchElementException(f'Unable to locate element: {locator.by}={locator.value} url={self.current_url}')
        if "slow" in locator.value:
            raise TimeoutException(f'Timed out after {timeout_s}s waiting for element: {locator.by}={locator.value} url={self.current_url}')
        if "disabled" in locator.value:
            raise ElementNotInteractableException(f'Element not interactable: {locator.by}={locator.value} url={self.current_url}')
        return {"by": locator.by, "value": locator.value}

    def click(self, element):
        log.info(f'Click element="{element.get("by")}={element.get("value")}" url="{self.current_url}"')
        if "disabled" in element.get("value", ""):
            raise ElementNotInteractableException(f'Click failed: disabled element {element} url={self.current_url}')

    def quit(self):
        log.info("Driver quit")
