from flask import Blueprint
from .services import (add_author_service, get_author_by_id_service)
from .services import (add_category_service, get_category_by_id_service)

category = Blueprint('category', __name__)
author = Blueprint('author', __name__)

#Add a new author
@author.route('/author-management/author', methods=['POST'])
def add_author():
    return add_author_service()

# Get author by ID
@author.route('/author-management/author/<int:author_id>', methods=['GET'])
def get_author_by_id(author_id):
    return get_author_by_id_service(author_id)

#Add a new category
@category.route('/category-management/category', methods=['POST'])
def add_category():
    return add_category_service()

# Get category by ID
@category.route('/category-management/category/<int:category_id>', methods=['GET'])
def get_category_by_id(category_id):
    return get_category_by_id_service(category_id)