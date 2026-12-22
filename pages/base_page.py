
from abc import ABC, abstractmethod


class BasePage(ABC):

    def __init__(self, page):
        self._page = page

    # Common browser actions
    def navigate(self, url):
        self._page.goto(url)

    def click_element(self, locator):
        locator.click()

    def enter_text(self, locator, value):
        locator.fill(value)

    def is_element_visible(self, locator):
        return locator.is_visible()

    def get_element_text(self, locator):
        return locator.text_content()

    # Abstract method
    @abstractmethod
    def is_page_loaded(self):
        pass
