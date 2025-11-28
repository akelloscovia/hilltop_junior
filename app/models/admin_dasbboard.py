# SQLAlchemy Models for Flask Admin Dashboard (School Management System)
# Compatible with Flask, Flask-SQLAlchemy, and Flask-Login

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime


db = SQLAlchemy()

# --------------------------------------
# 1. USER AUTHENTICATION
# --------------------------------------
class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default='admin')  # admin, teacher, staff

    def __repr__(self):
        return f"<User {self.username}>"


# --------------------------------------
# 2. SCHOOL INFORMATION
# --------------------------------------
class School(db.Model):
    __tablename__ = 'schools'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    motto = db.Column(db.String(255))
    address = db.Column(db.String(255))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    logo = db.Column(db.String(255))   # store file path

    def __repr__(self):
        return self.name


# --------------------------------------
# 3. CLASS LEVELS
# --------------------------------------
class ClassLevel(db.Model):
    __tablename__ = 'class_levels'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text)

    def __repr__(self):
        return self.name


# --------------------------------------
# 4. STUDENTS
# --------------------------------------
class Student(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(10))
    dob = db.Column(db.Date)
    admission_no = db.Column(db.String(100), unique=True, nullable=False)
    class_level_id = db.Column(db.Integer, db.ForeignKey('class_levels.id'))
    parent_name = db.Column(db.String(255))
    parent_contact = db.Column(db.String(20))
    address = db.Column(db.String(255))
    photo = db.Column(db.String(255))  # file path

    class_level = db.relationship('ClassLevel', backref='students')

    def __repr__(self):
        return f"{self.first_name} {self.last_name}"


# --------------------------------------
# 5. TEACHERS
# --------------------------------------
class Teacher(db.Model):
    __tablename__ = 'teachers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(20))
    subject_specialization = db.Column(db.String(150))
    profile_photo = db.Column(db.String(255))

    def __repr__(self):
        return self.name


# --------------------------------------
# 6. STAFF
# --------------------------------------
class Staff(db.Model):
    __tablename__ = 'staff'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(150))
    phone = db.Column(db.String(20))
    profile_photo = db.Column(db.String(255))

    def __repr__(self):
        return self.name


# --------------------------------------
# 7. SUBJECTS
# --------------------------------------
class Subject(db.Model):
    __tablename__ = 'subjects'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'))
    class_level_id = db.Column(db.Integer, db.ForeignKey('class_levels.id'))

    teacher = db.relationship('Teacher', backref='subjects')
    class_level = db.relationship('ClassLevel', backref='subjects')

    def __repr__(self):
        return self.name


# --------------------------------------
# 8. EXAMS & RESULTS
# --------------------------------------
class Exam(db.Model):
    __tablename__ = 'exams'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow)

    def __repr__(self):
        return self.title


class ExamResult(db.Model):
    __tablename__ = 'exam_results'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'))
    exam_id = db.Column(db.Integer, db.ForeignKey('exams.id'))
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'))
    score = db.Column(db.Float, nullable=False)

    student = db.relationship('Student')
    exam = db.relationship('Exam')
    subject = db.relationship('Subject')

    def __repr__(self):
        return f"{self.student} - {self.subject} - {self.score}"


# --------------------------------------
# 9. ATTENDANCE
# --------------------------------------
class Attendance(db.Model):
    __tablename__ = 'attendance'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'))
    date = db.Column(db.Date, default=datetime.utcnow)
    present = db.Column(db.Boolean, default=False)

    student = db.relationship('Student')

    def __repr__(self):
        return f"{self.student} - {self.date}"


# --------------------------------------
# 10. FINANCE
# --------------------------------------
class FeeStructure(db.Model):
    __tablename__ = 'fee_structures'

    id = db.Column(db.Integer, primary_key=True)
    class_level_id = db.Column(db.Integer, db.ForeignKey('class_levels.id'))
    amount = db.Column(db.Float, nullable=False)

    class_level = db.relationship('ClassLevel')

    def __repr__(self):
        return f"{self.class_level} - {self.amount}"


class Payment(db.Model):
    __tablename__ = 'payments'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'))
    amount_paid = db.Column(db.Float, nullable=False)
    date_paid = db.Column(db.Date, default=datetime.utcnow)
    transaction_id = db.Column(db.String(100), unique=True)

    student = db.relationship('Student')

    def __repr__(self):
        return f"{self.student} - {self.amount_paid}"


# --------------------------------------
# 11. ANNOUNCEMENTS & EVENTS
# --------------------------------------
class Announcement(db.Model):
    __tablename__ = 'announcements'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return self.title


class Event(db.Model):
    __tablename__ = 'events'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    date = db.Column(db.Date, nullable=False)
    description = db.Column(db.Text)

    def __repr__(self):
        return self.name
