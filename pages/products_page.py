
from pages.base_page import BasePage


class ProductsPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Locators
        self.products_link = page.get_by_role("link", name="Products")
        self.search_input = page.get_by_placeholder("Search Product")
        self.search_button = page.locator("#submit_search")
        self.product_names = page.locator(".productinfo p")

    def is_page_loaded(self):
        return "products" in self._page.url

    # Page Actions
    def navigate_to_products(self):
        self.products_link.click()

    def search_product(self, product_name):
        self.search_input.fill(product_name)
        self.search_button.click()

    def get_product_names(self):
        return self.product_names.all_text_contents()
