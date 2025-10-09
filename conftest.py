import pytest



@pytest.fixture(scope = 'function')
def books_collect():
    from main import BooksCollector
    books_collect = BooksCollector()
    return books_collect