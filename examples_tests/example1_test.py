import pytest
from unittest.mock import Mock
from examples.example1 import UserManager, ShoppingCart, ItemDatabase

@pytest.fixture()
def user_manager():
    return UserManager()

def test_add_user(user_manager):
    assert user_manager.add_user('Jan Kowalski', 'jkowalski@example.com') == True
    assert user_manager.get_user('Jan Kowalski') == 'jkowalski@example.com'

def test_add_duplicate_user(user_manager):
    user_manager.add_user('Jan Kowalski', 'jkowalski@example.com')
    with pytest.raises(ValueError, match="User already exists"):
        user_manager.add_user('Jan Kowalski', 'jkowalski@example.com')


@pytest.fixture()
def shopping_cart():
    cart = ShoppingCart(5)
    cart.add("apple")
    cart.add("banana")
    return cart

@pytest.fixture()
def item_db():
    return ItemDatabase()

def test_get_items(shopping_cart):
    assert shopping_cart.get_items() == ['apple', 'banana']

def test_get_size_items(shopping_cart):
    assert shopping_cart.size() == 2

def test_add_more_item_than_max_size(shopping_cart):
    with pytest.raises(OverflowError):
        for _ in range(10):
            shopping_cart.add("chocolate")

def test_get_total_price(shopping_cart, item_db):
    def mock_get_item(item: str):
        if item == "apple": return 1.0
        if item == "banana": return 2.0

    item_db.get = Mock(side_effect=mock_get_item)
    assert shopping_cart.get_total_price(item_db) == 3.0