import pytest
from main import BooksCollector

class TestBooksCollector:

    @pytest.mark.parametrize(
        'books',
        [
            ['Шерлок Холмс'],
            ['Шерлок Холмс', 'Кладбище домашних животных', 'Вокруг света за 80 дней']
        ]
    )
    def test_add_new_book_success(self, books_collect, books):
        for book in books:
            books_collect.add_new_book(book)

        assert book in books_collect.books_genre

    def test_set_book_genre_success(self, books_collect):
        books = {
            'Шерлок Холмс': 'Детективы',
            'Кладбище домашних животных': 'Ужасы',
            'Вокруг света за 80 дней': 'Фантастика'
        }
        for book, genre in books.items():
            books_collect.add_new_book(book)
            books_collect.set_book_genre(book, genre)

        assert books_collect.get_book_genre(book) == genre

    def test_set_book_genre_fail(self, books_collect):
        books = {
            'Гензель и Гретель': 'Сказка'
        }
        for book, genre in books.items():
            books_collect.add_new_book(book)
            books_collect.set_book_genre(book, genre)

        assert not genre in books_collect.genre

    @pytest.mark.parametrize('genre_choice, expected_count, expected_books', [
        ('Ужасы', 2, ['Кладбище домашних животных', 'Оно']),
        ('Детективы', 1, ['Убийство в Восточном экспрессе']),
        ('Фантастика', 1, ['Вокруг света за 80 дней']),
        ('Комедии', 0, [])
    ])
    def test_get_books_with_specific_genre_parametrized_success(self, books_collect, genre_choice, expected_count, expected_books):
        books = {
            'Убийство в Восточном экспрессе': 'Детективы',
            'Кладбище домашних животных': 'Ужасы',
            'Вокруг света за 80 дней': 'Фантастика',
            'Оно': 'Ужасы'
        }
    
        for book, genre in books.items():
            books_collect.add_new_book(book)
            books_collect.set_book_genre(book, genre)
    
        result = books_collect.get_books_with_specific_genre(genre_choice)

        assert len(result) == expected_count
        for expected_book in expected_books:
            assert expected_book in result

    def test_get_books_for_children_success(self, books_collect):
        books = {
            'Шерлок Холмс': 'Детективы',
            'Золушка': 'Мультфильмы',
            'Вокруг света за 80 дней': 'Фантастика'
        }

        for book, genre in books.items():
            books_collect.add_new_book(book)
            books_collect.set_book_genre(book, genre)

        result = books_collect.get_books_for_children()

        assert 'Мультфильмы', 'Фантастика' in result
        for genre_adult in books_collect.genre_age_rating:
            assert genre_adult not in result

    def test_add_book_in_favorites_success(self, books_collect):
        book = "Вокруг света за 80 дней"
    
        books_collect.add_new_book(book)
    
        books_collect.add_book_in_favorites(book)
    
        assert book in books_collect.get_list_of_favorites_books()
        assert len(books_collect.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_success(self, books_collect):
        books = ['Граф Монте-Кристо', 'Вокруг света за 80 дней', 'Оно']
        for book in books:
            books_collect.add_new_book(book)
            books_collect.add_book_in_favorites(book)

        books_collect.delete_book_from_favorites('Оно')
        assert 'Оно' not in books_collect.get_list_of_favorites_books()
