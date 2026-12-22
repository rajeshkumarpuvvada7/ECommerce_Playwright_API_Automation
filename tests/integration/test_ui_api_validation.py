from utils.logger import get_logger

logger = get_logger(__name__)


def test_get_products_from_api(automation_api_client):
    response = automation_api_client.get("/productsList")

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["responseCode"] == 200
    assert len(response_data["products"]) > 0

    print(response_data["products"][0])


def test_get_product_details_from_ui(page):
    page.goto("https://automationexercise.com/products")

    product = page.locator(".features_items .productinfo").first

    product_name = product.locator("p").inner_text()
    product_price = product.locator("h2").inner_text()

    print("UI Product Name:", product_name)
    print("UI Product Price:", product_price)

    assert product_name == "Blue Top"
    assert product_price == "Rs. 500"


def test_validate_product_ui_against_api(page, automation_api_client):
    logger.info("Starting UI and API integration test")

    response = automation_api_client.get("/productsList")
    assert response.status_code == 200

    logger.info("Products API response received successfully")

    api_products = response.json()["products"]
    api_product = next(
        product for product in api_products
        if product["id"] == 1
    )

    page.goto("https://automationexercise.com/products")

    product = page.locator(".features_items .productinfo").first

    ui_name = product.locator("p").inner_text()
    ui_price = product.locator("h2").inner_text()

    logger.info("UI product details fetched successfully")

    assert ui_name == api_product["name"]
    assert ui_price == api_product["price"]

    logger.info("UI and API product details matched successfully")
