from pages.products_page import ProductsPage


def test_search_product(page):

    page.goto("https://automationexercise.com/")

    products_page = ProductsPage(page)

    products_page.navigate_to_products()

    assert products_page.is_page_loaded()

    products_page.search_product("Blue Top")

    product_names = products_page.get_product_names()

    assert len(product_names) > 0
    assert any("Blue Top" in name for name in product_names)