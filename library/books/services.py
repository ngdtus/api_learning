from marshmallow import Schema
from library.extension import db
from library.library_ma import BooksSchema
from library.model import Books
from flask import request, jsonify
import json

book_schema = BooksSchema()     
books_schema = BooksSchema(many=True)

# Service function to add a new book
def add_book_service():
    data = request.json
    if data and 'name' in data and 'page_count' in data and 'author_id' in data and 'category_id' in data:
        name = data['name']
        page_count = data['page_count']
        author_id = data['author_id']
        category_id = data['category_id']
        try:
            new_book = Books(name, page_count, author_id, category_id)
            db.session.add(new_book)
            db.session.commit()
            return "Add successfully"
        except IndentationError:
            db.session.rollback()
            return "Can not add book"
    else:
        return "Invalid data"

# Service function to get books
def get_book_by_id_service(book_id):
    book = Books.query.get(book_id)
    if book:
        return book_schema.jsonify(book)
    else:
        return "Book not found"

# Service function to get all books
def get_all_books_service():
    books = Books.query.all()
    if books:
        return books_schema.jsonify(books)
    else:
        return "No books found"

# Service function to update a book
def update_book_by_id_service(book_id):
    book = Books.query.get(book_id)
    data = request.json
    if book:
        if data and 'page_count' in data:
                try:
                    book.page_count = data['page_count']
                    db.session.commit()
                    return "Update successfully"
                except IndentationError:
                    db.session.rollback()
                    return "Can not update book"
    else:
        return "Book not found"


# Service function to delete a book
def delete_book_by_id_service(book_id):
    book = Books.query.get(book_id)
    if book:
        try:
            db.session.delete(book)
            db.session.commit()
            return "Delete successfully"
        except IndentationError:
            db.session.rollback()
            return "Can not delete book"
    else:
        return "Book not found"