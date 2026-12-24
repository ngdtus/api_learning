from marshmallow import Schema
from library.extension import db
from library.library_ma import BooksSchema
from library.model import Books
from flask import request
import json

book_schema = BooksSchema()     
books_schema = BooksSchema(many=True)

def add_book_service():
    name = request.json['name']
    page_count = request.json['page_count']
    author_id = request.json['author_id']  
    category_id = request.json['category_id']
    try:
        new_book = Books(name, page_count, author_id, category_id)
        db.session.add(new_book)
        db.session.commit()
        return "Add successfully"
    except IndentationError:
        db.session.rollback()
        return "Can not add book"
    

