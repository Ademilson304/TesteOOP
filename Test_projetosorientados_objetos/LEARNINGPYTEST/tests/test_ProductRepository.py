import pytest
from unittest.mock import mock_open, patch
import json
from functions.ProductRepository import ProductRepository
from functions.Product import Product

@pytest.mark.parametrize("products", [
    ([Product(1), Product(2)]),  # Múltiplos
    ([]),  # Vazio
])
def test_init_and_list_products(products):
    repo = ProductRepository()
    for p in products:
        repo.add_product(p)
    assert repo.list_products() == products

@pytest.mark.parametrize("product", [
    (Product(1)),  # Válido
])
def test_add_get_update_remove(product):
    repo = ProductRepository()
    repo.add_product(product)
    assert repo.get_product(product.id) == product
    updated = Product(product.id, name="updated")
    repo.update_product(updated)
    assert repo.get_product(product.id).name == "updated"
    repo.remove_product(product.id)
    assert repo.get_product(product.id) is None

@pytest.mark.parametrize("invalid", [
    ("invalid"),  # Não Product
])
def test_add_update_invalid(invalid):
    repo = ProductRepository()
    with pytest.raises(ValueError):
        repo.add_product(invalid)
    with pytest.raises(ValueError):
        repo.update_product(invalid)

@pytest.mark.parametrize("json_data, expected_id", [
    (json.dumps([{"id": 1, "name": "test", "buyprice": 10, "sellprice": 20, "weight": 5.5, "volume": 10.5}]), 1),  # Válido
    (json.dumps([]), None),  # Vazio
])
def test_load(json_data, expected_id):
    with patch("builtins.open", mock_open(read_data=json_data)):
        repo = ProductRepository()
        repo.load()
        if expected_id:
            assert repo.get_product(expected_id) is not None
        else:
            assert repo.list_products() == []

def test_load_not_found():
    with patch("builtins.open", side_effect=FileNotFoundError):
        repo = ProductRepository()
        repo.load()
        assert repo.list_products() == []

def test_save():
    repo = ProductRepository()
    p = Product(1, "test", 10, 20, 5.5, 10.5)
    repo.add_product(p)
    expected = json.dumps([p.to_dict()])
    with patch("builtins.open", mock_open()) as m:
        repo.save()
        m().write.assert_called_with(expected)