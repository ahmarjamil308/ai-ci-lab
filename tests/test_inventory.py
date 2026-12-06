import pytest
from app.inventory import add_stock, remove_stock, low_stock


@pytest.mark.core
def test_add_stock_new_item():
    stock = {}
    add_stock(stock, "pen", 10)
    assert stock["pen"] == 10


@pytest.mark.core
def test_add_stock_existing_item():
    stock = {"pen": 5}
    add_stock(stock, "pen", 7)
    assert stock["pen"] == 12


@pytest.mark.core
def test_remove_stock_valid():
    stock = {"book": 10}
    remove_stock(stock, "book", 4)
    assert stock["book"] == 6


def test_remove_stock_insufficient():
    stock = {"book": 2}
    with pytest.raises(ValueError):
        remove_stock(stock, "book", 5)


def test_remove_stock_missing_item():
    stock = {}
    with pytest.raises(ValueError):
        remove_stock(stock, "laptop", 1)


def test_low_stock():
    stock = {"pen": 2, "book": 15, "eraser": 4}
    assert sorted(low_stock(stock, 5)) == ["eraser", "pen"]

# updated comment

# updated comment

# updated comment
