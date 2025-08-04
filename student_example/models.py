from extensions import db
from datetime import datetime

#added comment to models.py

class Student(db.Model):
    __tablename__ = 'Student'

    student_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    first_name = db.Column(db.String(50), nullable=False)
    family_name = db.Column(db.String(50), nullable=False)
    dob = db.Column(db.Date, nullable=False)

    attempts = db.relationship('Attempt', back_populates='student')

class Module(db.Model):
    __tablename__ = 'Module'

    module_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False)

    attempts = db.relationship('Attempt', back_populates='module')

class Attempt(db.Model):
    __tablename__ = 'Attempt'

    attempt_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    student_id = db.Column(db.Integer, db.ForeignKey('Student.student_id'), nullable=False)
    module_id = db.Column(db.Integer, db.ForeignKey('Module.module_id'), nullable=False)
    date_attempted = db.Column(db.Date, nullable=False)
    grade = db.Column(db.String(1), nullable=False)

    student = db.relationship('Student', back_populates='attempts')
    module = db.relationship('Module', back_populates='attempts')
