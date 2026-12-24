from flask import Blueprint
from .services import (add_borrow_service, get_all_borrows_service, get_borrow_by_id_service, 
                       update_borrow_service, delete_borrow_by_id_service)

borrow = Blueprint('borrow', __name__)

# Add a new borrow
@borrow.route('/borrow-management/borrow', methods=['POST'])
def add_borrow():
    return add_borrow_service()

# Get a borrow by ID
@borrow.route('/borrow-management/borrow/<int:borrow_id>', methods=['GET'])
def get_borrow_by_id(borrow_id):
    return get_borrow_by_id_service(borrow_id)

# Get all borrows
@borrow.route('/borrow-management/borrows', methods=['GET'])    
def get_all_borrows():
    return get_all_borrows_service()

# Update a borrow by return date
@borrow.route('/borrow-management/borrow/<int:borrow_id>', methods=['PUT']) 
def update_borrow(borrow_id):
    return update_borrow_service(borrow_id)

# Delete a borrow by ID
@borrow.route('/borrow-management/borrow/<int:borrow_id>', methods=['DELETE'])
def delete_borrow_by_id(borrow_id):
    return delete_borrow_by_id_service(borrow_id)       