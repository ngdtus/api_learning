from marshmallow import Schema
from library.extension import db
from library.library_ma import AuthorSchema
from library.model import Author
from library.library_ma import CategorySchema
from library.model import Category
from flask import request, jsonify
import json

author_schema = AuthorSchema()
category_schema = CategorySchema()

# Service funtion to add author 
def add_author_service():
    data = request.json
    if data and 'name' in data:
        name = data['name']
        try:
            new_author = Author(name)
            db.session.add(new_author)
            db.session.commit()
            return "Add successfully"
        except IndentationError:
            db.session.rollback()
            return "Can not add author"
    else:
        return "Invalid data"

# Service funtion to get author by ID
def get_author_by_id_service(author_id):
    author = Author.query.get(author_id)
    if author:
        return author_schema.jsonify(author)
    else:
        return "Author not found"

# Service funtion to add category
def add_category_service():
    data = request.json
    if data and 'name' in data:
        name = data['name']
        try:
            new_category = Category(name)
            db.session.add(new_category)
            db.session.commit()
            return "Add successfully"
        except IndentationError:
            db.session.rollback()
            return "Can not add category"
    else:
        return "Invalid data"

# Service funtion to get category by ID
def get_category_by_id_service(category_id):
    category = Category.query.get(category_id)
    if category:
        return category_schema.jsonify(category)
    else:
        return "Category not found"