from .extension import ma
from marshmallow import fields

class StudentsSchema(ma.Schema):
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
    class Meta:
        fields = ("id", "student_id", "book_id", "borrow_date", "return_date")  

class CategorySchema(ma.Schema):
    class Meta:
        fields = ("id", "name")

class AuthorSchema(ma.SQLAlchemyAutoSchema):   
    class Meta:
        fields = ("id", "name") 