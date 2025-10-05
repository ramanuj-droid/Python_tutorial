import pytest
from source.pytest_fx import add

def test_add():
    result = add(2, 3)
    assert result == 5
