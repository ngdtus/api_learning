from marshmallow import Schema
from library.extension import db
from library.library_ma import StudentsSchema
from library.model import Students
from flask import request, jsonify
from datetime import date 
import json

student_schema = StudentsSchema()
students_schema = StudentsSchema(many=True)

# Service function to add a new student
def add_student_service():
    data = request.json
    if data and 'name' in data and 'age' in data and 'birth_date' in data and 'gender' in data and 'class_name' in data:
        name = data['name']
        age = data['age']
        birth_date = date.fromisoformat(data['birth_date'])
        gender = data['gender']
        class_name = data['class_name']
        try:
            new_student = Students(name, age, birth_date, gender,    class_name)
            db.session.add(new_student)
            db.session.commit()
            return "Add successfully"
        except IndentationError:
            db.session.rollback()
            return "Can not add student"
    else:
        return "Invalid data"

# Service function to get a student by ID
def get_student_by_id_service(student_id):
    student = Students.query.get(student_id)
    if student:
        return student_schema.jsonify(student)
    else:
        return "Student not found"


# Service function to get all students
def get_all_students_service():
    students = Students.query.all()
    if students:
        return students_schema.jsonify(students)
    else:
        return "No students found"

# Service function to update a student by ID
def update_student_by_id_service(student_id):
    student = Students.query.get(student_id)
    data = request.json
    if student:
        if data and 'age' in data:
                try:
                    student.age = data['age']
                    db.session.commit()
                    return "Update successfully"
                except IndentationError:
                    db.session.rollback()
                    return "Can not update student"
    else:
        return "Student not found"

# Service function to delete a student by ID
def delete_student_by_id_service(student_id):
    student = Students.query.get(student_id)
    if student:
        try:
            db.session.delete(student)
            db.session.commit()
            return "Delete successfully"
        except IndentationError:
            db.session.rollback()
            return "Can not delete student"
    else:
        return "Student not found"