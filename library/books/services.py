from library.extension import db
from library.library_ma import BooksSchema
from library.model import Books
from flask import request, jsonify
import json

book_schema = BooksSchema()
books_schema = BooksSchema(many=True)


def add_book_service():
    """
    Summary: Adds a new book to the library catalog. Each book belongs to one author
    and one category.

    Preconditions: Request body must be JSON with name, page_count, author_id and
    category_id. The referenced author and category should already exist — not
    validated here (SQLite foreign keys are not enforced).

    Behavior: Reads the book fields from the request body, inserts the book row and
    commits. Rolls back the session if the insert fails.

    Responses:
    - 200: on success, plain text "Add successfully".
    - 200: on failure, plain text "Can not add book".
    - 500: if a required body field is missing, or the commit raises a database error
      (only IndentationError is caught — see audit/2026-12-24-audit.md H1).

    Change Log:
    2026-12-23: Create. (tusnd)
    2026-12-24: Add documentation comments. (TrinhVanThuong)
    """
    # Path parameters

    # Body parameters
    name = request.json['name']
    page_count = request.json['page_count']
    author_id = request.json['author_id']
    category_id = request.json['category_id']
    try:
        # Create book
        new_book = Books(name, page_count, author_id, category_id)
        db.session.add(new_book)
        db.session.commit()

        # Created
        return "Add successfully"
    except IndentationError:
        # Undo the failed insert so the session stays usable
        db.session.rollback()
        return "Can not add book"
