from flask import Blueprint
from .services import add_book_service

books = Blueprint('books', __name__)

# Get all books
@books.route('/get-all-books')
def get_all_books():
    return "All books"

# Get book by id

# Add a new book
@books.route('/book-management/book', methods=['POST'])
def add_book():
    return add_book_service()

# Update book by id

# Delete book by id

# Search books
