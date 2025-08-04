from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Attempt, Student, Module

attempt_bp = Blueprint('attempt', __name__)

@attempt_bp.route('/attempts')
def attempts():
    attempts = Attempt.query.all()
    return render_template('attempts.html', attempts=attempts)

@attempt_bp.route('/attempt/add', methods=['GET', 'POST'])
def attempt_add():
    if request.method == 'POST':
        student_id = request.form.get('studentname')
        module_id = request.form.get('moduleid')
        date_attempted = request.form.get('dateattempted')
        grade = request.form.get('gradereceived')

        if all([student_id, module_id, date_attempted, grade]):
            new_attempt = Attempt(
                student_id=student_id,
                module_id=module_id,
                date_attempted=datetime.strptime(date_attempted, '%Y-%m-%d').date(),
                grade=grade
            )
            db.session.add(new_attempt)
            db.session.commit()
            flash('Attempt Successfully Added.', 'success')
            return redirect(url_for('attempt.attempts'))
        else:
            flash('Please fill all fields', 'warning')

    students = Student.query.all()
    modules = Module.query.all()
    return render_template('attempt_add.html', students=students, modules=modules)

@attempt_bp.route('/attempt/edit/<int:id>', methods=['GET', 'POST'])
def attempt_edit(id):
    attempt = Attempt.query.get_or_404(id)
    if request.method == 'POST':
        attempt.student_id = request.form.get('studentId')
        attempt.module_id = request.form.get('moduleId')
        attempt.date_attempted = datetime.strptime(request.form.get('dateAttempted'), '%Y-%m-%d').date()
        attempt.grade = request.form.get('grade')
        db.session.commit()
        flash('Attempt Updated', 'success')
        return redirect(url_for('attempt.attempts'))

    students = Student.query.all()
    modules = Module.query.all()
    return render_template('attempt_edit.html', attempt=attempt, students=students, modules=modules)

@attempt_bp.route('/attempt/delete/<int:id>', methods=['GET'])
def attempt_delete(id):
    attempt = Attempt.query.get_or_404(id)
    db.session.delete(attempt)
    db.session.commit()
    flash('Attempt Deleted', 'success')
    return redirect(url_for('attempt.attempts'))
