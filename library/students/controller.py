from flask import Blueprint
from .services import (add_student_service, delete_student_by_id_service, get_all_students_service, 
                       get_student_by_id_service, update_student_by_id_service)

students = Blueprint('students', __name__)

# Add a new student
@students.route('/student-management/student', methods=['POST'])
def add_student():
    return add_student_service()

# Get a student by ID
@students.route('/student-management/student/<int:student_id>', methods=['GET'])
def get_student_by_id(student_id):
    return get_student_by_id_service(student_id)

# Get all students
@students.route('/student-management/students', methods=['GET'])
def get_all_students():
    return get_all_students_service()   

# Update a student by ID
@students.route('/student-management/student/<int:student_id>', methods=['PUT'])    
def update_student_by_id(student_id):
    return update_student_by_id_service(student_id)

# Delete a student by ID
@students.route('/student-management/student/<int:student_id>', methods=['DELETE'])
def delete_student_by_id(student_id):
    return delete_student_by_id_service(student_id) 