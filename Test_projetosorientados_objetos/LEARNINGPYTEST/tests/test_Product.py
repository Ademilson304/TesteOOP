import pytest
from unittest.mock import mock_open, patch, call
import json
from functions.Product import Product

@pytest.mark.parametrize("args, kwargs, expected_details", [
    ((), {}, {"id": 0, "name": "new product", "buyprice": 0, "sellprice": 0, "weight": None, "volume": None}),  # Default
    ((1, "test", 10, 20, 5.5, 10.5), {}, {"id": 1, "name": "test", "buyprice": 10, "sellprice": 20, "weight": 5.5, "volume": 10.5}),  # Custom
])
def test_init_and_get_details(args, kwargs, expected_details):
    p = Product(*args, **kwargs)
    assert p.get_details() == expected_details

@pytest.mark.parametrize("sellprice, discount, expected_sellprice", [
    (100, 10, 90),
    (100, 0, 100),
    (100, 100, 0),
])
def test_apply_discount(sellprice, discount, expected_sellprice):
    p = Product(sellprice=sellprice)
    p.apply_discount(discount)
    assert p.sellprice == expected_sellprice

@pytest.mark.parametrize("discount", [-1, 101])
def test_apply_discount_error(discount):
    p = Product(sellprice=100)
    with pytest.raises(ValueError, match="Discount percentage must be between 0 and 100"):
        p.apply_discount(discount)

@pytest.mark.parametrize("p", [
    Product(),
    Product(1, "test", 10, 20, 5.5, 10.5),
])
def test_str_and_repr(p):
    expected = f"Product(id={p.id}, name='{p.name}', buyprice={p.buyprice}, sellprice={p.sellprice}, weight={p.weight}, volume={p.volume})"
    assert str(p) == expected
    assert repr(p) == expected

@pytest.mark.parametrize("p1, p2, expected", [
    (Product(1), Product(1), True),
    (Product(1), Product(2), False),
    (Product(1), "not product", False),
])
def test_eq(p1, p2, expected):
    assert (p1 == p2) == expected

def test_hash():
    p = Product(1)
    assert hash(p) == hash(p.id)

@pytest.mark.parametrize("new_buy, new_sell, expected_buy, expected_sell", [
    (20, None, 20, 0),
    (None, 30, 0, 30),
    (20, 30, 20, 30),
])
def test_update_price(new_buy, new_sell, expected_buy, expected_sell):
    p = Product()
    p.update_price(new_buy, new_sell)
    assert p.buyprice == expected_buy
    assert p.sellprice == expected_sell

@pytest.mark.parametrize("data, file_path, expected_id, expected_name, expected_buy, expected_sell, expected_weight, expected_volume", [
    ("1\ntest\n10.0\n20.0\n5.5\n10.5", "fake", 1, "test", 10.0, 20.0, 5.5, 10.5),
    ("1\ntest\n10.0\n20.0\n\n", "fake", 1, "test", 10.0, 20.0, None, None),
    ("1\ntest\n10.0\n20.0", "fake", 1, "test", 10.0, 20.0, None, None),
])
def test_fromFile(data, file_path, expected_id, expected_name, expected_buy, expected_sell, expected_weight, expected_volume):
    with patch("builtins.open", mock_open(read_data=data)):
        p = Product.fromFile(file_path)
        assert p.id == expected_id
        assert p.name == expected_name
        assert p.buyprice == expected_buy
        assert p.sellprice == expected_sell
        assert p.weight == expected_weight
        assert p.volume == expected_volume

@pytest.mark.parametrize("p, expected_writes", [
    (Product(1, "test", 10, 20, 5.5, 10.5), ["1\n", "test\n", "10\n", "20\n", "5.5\n", "10.5\n"]),
    (Product(1, "test", 10, 20, None, None), ["1\n", "test\n", "10\n", "20\n", "\n", "\n"]),
])
def test_toFile(p, expected_writes):
    with patch("builtins.open", mock_open()) as m:
        p.toFile("fake")
        handle = m()
        calls = [call(arg) for arg in expected_writes]
        handle.write.assert_has_calls(calls, any_order=False)

@pytest.mark.parametrize("data", [
    {"id": 1, "name": "test", "buyprice": 10, "sellprice": 20, "weight": 5.5, "volume": 10.5},
    {},
])
def test_to_dict_from_dict(data):
    p = Product.from_dict(data)
    assert p.to_dict() == data or p.to_dict() == {"id": 0, "name": "new product", "buyprice": 0, "sellprice": 0, "weight": None, "volume": None}

def test_to_json_from_json():
    p = Product(1, "test", 10, 20, 5.5, 10.5)
    json_str = p.to_json()
    p2 = Product.from_json(json_str)
    assert p2.to_dict() == p.to_dict()