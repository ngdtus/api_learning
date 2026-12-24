from marshmallow import Schema
from library.extension import db
from library.library_ma import BorrowSchema
from library.model import Borrow
from flask import request, jsonify
from datetime import date
import json

borrow_schema = BorrowSchema()
borrows_schema = BorrowSchema(many=True)

# Service function to add a new borrow
def add_borrow_service():
    data = request.json
    if data and 'student_id' in data and 'book_id' in data and 'borrow_date' in data:
        student_id = data['student_id']
        book_id = data['book_id']
        borrow_date = date.fromisoformat(data['borrow_date'])
        try:
            new_borrow = Borrow(student_id, book_id, borrow_date, return_date=None)
            db.session.add(new_borrow)
            db.session.commit()
            return "Borrow added successfully"
        except IndentationError:
            db.session.rollback()
            return "Cannot add borrow"
    else:
        return "Invalid data"

# Service function to get a borrow by ID
def get_borrow_by_id_service(borrow_id):
    borrow = Borrow.query.get(borrow_id)
    if borrow:
        return borrow_schema.jsonify(borrow)
    else:
        return "Borrow not found"

# Service function to get all borrows
def get_all_borrows_service():
    borrows = Borrow.query.all()
    return borrows_schema.dump(borrows, many=True)

# Service function to update a borrow by return date
def update_borrow_service(borrow_id):   
    borrow = Borrow.query.get(borrow_id)
    data = request.json
    if borrow:
        if data and 'return_date' in data:
            try:
                borrow.return_date = date.fromisoformat(data['return_date'])
                db.session.commit()
                return "Borrow updated successfully"
            except IndentationError:
                db.session.rollback()
                return "Cannot update borrow"
    else:
        return "Borrow not found"

# Service function to delete a borrow by ID
def delete_borrow_by_id_service(borrow_id):
    borrow = Borrow.query.get(borrow_id)
    if borrow:
        try:
            db.session.delete(borrow)
            db.session.commit()
            return "Borrow deleted successfully"
        except IndentationError:
            db.session.rollback()
            return "Cannot delete borrow"
    else:
        return "Borrow not found"