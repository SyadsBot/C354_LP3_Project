from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Student
from datetime import datetime

student_bp = Blueprint('student', __name__)

@student_bp.route('/students')
def students():
    students = Student.query.all()
    return render_template('students.html', students=students)

@student_bp.route('/student/add', methods=['GET', 'POST'])
def student_add():
    if request.method == 'POST':
        first_name = request.form.get('name1')
        family_name = request.form.get('name2')
        date_of_birth = request.form.get('datebirth')

        if all([first_name, family_name, date_of_birth]):
            try:
                dob = datetime.strptime(date_of_birth, '%Y-%m-%d').date()
                new_student = Student(first_name=first_name, family_name=family_name, dob=dob)
                db.session.add(new_student)
                db.session.commit()
                flash('Student Successfully Added.', 'success')
                return redirect(url_for('student.students'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error adding student: {str(e)}', 'danger')
        else:
            flash('Please enter all fields', 'warning')

    return render_template('student_add.html')

@student_bp.route('/student/edit/<int:id>', methods=['GET', 'POST'])
def student_edit(id):
    student = Student.query.get_or_404(id)
    if request.method == 'POST':
        # Bug 4: Editing and Submitting does not change anything
        # The form submits 'subid', but we're looking for 'stdid'
        student_id = request.form.get('stdid')  
        
        # Collect form data
        first_name = request.form.get('name1')
        family_name = request.form.get('name2')
        date_of_birth = request.form.get('datebirth')

        if all([first_name, family_name, date_of_birth]) and student_id:
            try:
                student.first_name = first_name
                student.family_name = family_name
                student.dob = datetime.strptime(date_of_birth, '%Y-%m-%d').date()
                db.session.commit()
                flash('Student Updated Successfully', 'success')
            except Exception as e:
                db.session.rollback()
                flash(f'Error updating student: {str(e)}', 'danger')
        else:
            flash('Please enter all fields', 'warning')

        return redirect(url_for('student.students'))

    return render_template('student_edit.html', student=student)

@student_bp.route('/student/delete/<int:id>', methods=['GET'])
def student_delete(id):
    student = Student.query.get_or_404(id)
    try:
        db.session.delete(student)
        db.session.commit()
        flash('Student Deleted Successfully', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting student: {str(e)}', 'danger')
    return redirect(url_for('student.students'))