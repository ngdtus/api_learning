from .extension import ma

class StudentsSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        fields = ("id", "name", "age", "birth_date", "gender", "class_name")

class BooksSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        fields = ("id", "name", "page_count", "author_id", "category_id")

class BorrowSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        fields = ("id", "student_id", "book_id", "borrow_date", "return_date")  

class CategorySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        fields = ("id", "name")

class AuthorSchema(ma.SQLAlchemyAutoSchema):   
    class Meta:
        fields = ("id", "name") 