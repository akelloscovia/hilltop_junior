# Controllers (Routes) for Flask Admin Dashboard
# Uses Blueprints for modular structure

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime

from models import db, User, Student, Teacher, Staff, ClassLevel, Subject, Exam, ExamResult, Attendance, FeeStructure, Payment, Announcement, Event

admin = Blueprint('admin', __name__, url_prefix='/admin')

# --------------------------------------
# AUTHENTICATION
# --------------------------------------
@admin.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid credentials', 'danger')

    return render_template('admin/login.html')


@admin.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('admin.login'))


# --------------------------------------
# DASHBOARD HOME
# --------------------------------------
@admin.route('/dashboard')
@login_required
def dashboard():
    total_students = Student.query.count()
    total_teachers = Teacher.query.count()
    total_classes = ClassLevel.query.count()
    total_payments = Payment.query.count()

    return render_template('admin/dashboard.html',
                           total_students=total_students,
                           total_teachers=total_teachers,
                           total_classes=total_classes,
                           total_payments=total_payments)


# --------------------------------------
# STUDENT MANAGEMENT
# --------------------------------------
@admin.route('/students')
@login_required
def students():
    all_students = Student.query.all()
    return render_template('admin/students.html', students=all_students)


@admin.route('/students/add', methods=['GET', 'POST'])
@login_required
def add_student():
    classes = ClassLevel.query.all()

    if request.method == 'POST':
        student = Student(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            gender=request.form['gender'],
            dob=request.form['dob'],
            admission_no=request.form['admission_no'],
            class_level_id=request.form['class_level'],
            parent_name=request.form['parent_name'],
            parent_contact=request.form['parent_contact'],
            address=request.form['address']
        )
        db.session.add(student)
        db.session.commit()
        return redirect(url_for('admin.students'))

    return render_template('admin/add_student.html', classes=classes)


# --------------------------------------
# TEACHERS
# --------------------------------------
@admin.route('/teachers')
@login_required
def teachers():
    all_teachers = Teacher.query.all()
    return render_template('admin/teachers.html', teachers=all_teachers)


@admin.route('/teachers/add', methods=['GET', 'POST'])
@login_required
def add_teacher():
    if request.method == 'POST':
        teacher = Teacher(
            name=request.form['name'],
            phone=request.form['phone'],
            subject_specialization=request.form['subject']
        )
        db.session.add(teacher)
        db.session.commit()
        return redirect(url_for('admin.teachers'))

    return render_template('admin/add_teacher.html')


# --------------------------------------
# CLASS MANAGEMENT
# --------------------------------------
@admin.route('/classes')
@login_required
def classes():
    all_classes = ClassLevel.query.all()
    return render_template('admin/classes.html', classes=all_classes)


@admin.route('/classes/add', methods=['GET', 'POST'])
@login_required
def add_class():
    if request.method == 'POST':
        level = ClassLevel(
            name=request.form['name'],
            description=request.form['description']
        )
        db.session.add(level)
        db.session.commit()
        return redirect(url_for('admin.classes'))

    return render_template('admin/add_class.html')


# --------------------------------------
# PAYMENTS
# --------------------------------------
@admin.route('/payments')
@login_required
def payments():
    all_payments = Payment.query.all()
    return render_template('admin/payments.html', payments=all_payments)


# --------------------------------------
# ANNOUNCEMENTS
# --------------------------------------
@admin.route('/announcements')
@login_required
def announcements():
    all_ann = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return render_template('admin/announcements.html', announcements=all_ann)


@admin.route('/announcements/add', methods=['GET', 'POST'])
@login_required
def add_announcement():
    if request.method == 'POST':
        ann = Announcement(
            title=request.form['title'],
            message=request.form['message']
        )
        db.session.add(ann)
        db.session.commit()
        return redirect(url_for('admin.announcements'))

    return render_template('admin/add_announcement.html')


# --------------------------------------
# EVENTS
# --------------------------------------
@admin.route('/events')
@login_required
def events():
    all_events = Event.query.all()
    return render_template('admin/events.html', events=all_events)


@admin.route('/events/add', methods=['GET', 'POST'])
@login_required
def add_event():
    if request.method == 'POST':
        event = Event(
            name=request.form['name'],
            date=request.form['date'],
            description=request.form['description']
        )
        db.session.add(event)
        db.session.commit()
        return redirect(url_for('admin.events'))

    return render_template('admin/add_event.html')
