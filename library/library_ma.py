from .extension import ma
from marshmallow import fields

class StudentsSchema(ma.Schema):
    id = fields.Integer()
    name = fields.String()
    age = fields.Integer()
    birth_date = fields.Date()
    gender = fields.String()
    class_name = fields.String()
    class Meta:
        fields = ("id", "name", "age", "birth_date", "gender", "class_name")

class BooksSchema(ma.Schema):
    id = fields.Integer()
    name = fields.String()
    page_count = fields.Integer()
    author_id = fields.Integer()
    category_id = fields.Integer()
    class Meta:
        fields = ("id", "name", "page_count", "author_id", "category_id")   

class BorrowSchema(ma.Schema):
    id = fields.Integer()
    student_id = fields.Integer()
    book_id = fields.Integer()
    borrow_date = fields.Date()
    return_date = fields.Date(allow_none=True)
    class Meta:
        fields = ("id", "student_id", "book_id", "borrow_date", "return_date")  

class CategorySchema(ma.Schema):
    id = fields.Integer()
    name = fields.String()
    class Meta:
        fields = ("id", "name")

class AuthorSchema(ma.SQLAlchemyAutoSchema): 
    id = fields.Integer()
    name = fields.String()  
    class Meta:
        fields = ("id", "name") 