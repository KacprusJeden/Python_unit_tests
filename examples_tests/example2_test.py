import pytest
from examples.example2 import is_prime, get_user_id
from unittest import mock

@pytest.mark.parametrize("num, expected",[
    (2, True),
    (3, True),
    (10, False),
    (20, False),
    (7, True),
    (5, True),
    (100, False)
])
def test_is_prime(num, expected):
    assert is_prime(num) == expected

@mock.patch("examples.example2.get_user_id")
def test_get_user_id(mock_get_user_id):
    mock_get_user_id.return_value = 'Alice'
    username = get_user_id(1)
    assert username == 'Alice'