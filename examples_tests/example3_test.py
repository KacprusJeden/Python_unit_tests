import pytest
from examples.example3 import Sort

@pytest.fixture()
def sort():
    return Sort(['Alice', 'John', 'Charlie', 'Bob'])

def test_sort_key_first_letter(sort):
    assert sort.sort_key_first_letter() == ['Alice', 'Bob', 'Charlie', 'John']

def test_sort_key_last_letter(sort):
    assert sort.sort_key_last_letter() == ['Bob', 'Alice', 'Charlie', 'John']

def test_sort_key_last_key(sort):
    assert sort.sort_key_len_items() == ['Bob', 'John', 'Alice', 'Charlie']