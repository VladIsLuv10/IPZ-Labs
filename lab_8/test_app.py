import pytest
from app import app
from api import validate_product


# Тестові дані товару
def product_data():
    return {
        "name": "Тестове вудилище",
        "category": "Вудилища",
        "price": 1000,
        "image": "rod.jpg",
        "description": "Тестовий опис"
    }


# UNIT ТЕСТИ

# 1. Коректні дані товару
def test_valid_product():
    data, error = validate_product(product_data())
    assert error is None
    assert data is not None


# 2. Порожня назва
def test_empty_name():
    product = product_data()
    product["name"] = ""

    data, error = validate_product(product)
    assert error is not None


# 3. Від'ємна ціна
def test_negative_price():
    product = product_data()
    product["price"] = -100

    data, error = validate_product(product)
    assert error is not None


# 4. Некоректна категорія
def test_invalid_category():
    product = product_data()
    product["category"] = "Невідома"

    data, error = validate_product(product)
    assert error is not None


# 5. Порожній опис
def test_empty_description():
    product = product_data()
    product["description"] = ""

    data, error = validate_product(product)
    assert error is not None


# Тестовий клієнт Flask
@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# INTEGRATION ТЕСТИ

# 6. Отримання всіх товарів
def test_get_products(client):
    response = client.get("/api/v1/products")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


# 7. Отримання категорій
def test_get_categories(client):
    response = client.get("/api/v1/categories")

    assert response.status_code == 200
    assert "Вудилища" in response.get_json()


# 8. Отримання неіснуючого товару
def test_product_not_found(client):
    response = client.get("/api/v1/products/999999")

    assert response.status_code == 404