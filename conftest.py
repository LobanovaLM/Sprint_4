import pytest
from main import BooksCollector



@pytest.fixture(scope = 'function')
def books_collect():
    books_collect = BooksCollector()
    return books_collect