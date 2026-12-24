from flask import Flask, app, request, Blueprint
from .books.controller import books
from .students.controller import students
from .borrow.controller import borrow
from .category_author.controller import author
from .category_author.controller import category
from .extension import db, ma
from .model import Students, Books, Borrow, Category, Author
import os

def create_db (app):
    with app.app_context():
        db.create_all()
        print("Database created successfully!")

def create_app(config_file="config.py"):
    app = Flask(__name__)
    app.config.from_pyfile(config_file)
    db.init_app(app)
    ma.init_app(app)
    create_db(app)
    app.register_blueprint(books)
    app.register_blueprint(students)
    app.register_blueprint(borrow)
    app.register_blueprint(author)
    app.register_blueprint(category)
    #print(app.config["SECRET_KEY"])
    return app 
