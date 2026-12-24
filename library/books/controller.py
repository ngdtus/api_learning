from flask import Blueprint
from .services import (add_book_service, delete_book_by_id_service, get_book_by_id_service, 
                       get_all_books_service, update_book_by_id_service)
books = Blueprint('books', __name__)

'''
@books.route('/get-all-books')
def get_all_books():
    return "All books" 
'''

# Add a new book
@books.route('/book-management/book', methods=['POST'])
def add_book():
    return add_book_service()

# Get a book by ID
@books.route('/book-management/book/<int:book_id>', methods=['GET'])
def get_book_by_id(book_id):
    return get_book_by_id_service(book_id)

# Get all books
@books.route('/book-management/books', methods=['GET'])
def get_all_books():
    return get_all_books_service()  

# Update a book by ID
@books.route('/book-management/book/<int:book_id>', methods=['PUT'])
def update_book_by_id(book_id):
    return update_book_by_id_service(book_id)       

# Delete a book by ID
@books.route('/book-management/book/<int:book_id>', methods=['DELETE'])
def delete_book_by_id(book_id):
    return delete_book_by_id_service(book_id)       