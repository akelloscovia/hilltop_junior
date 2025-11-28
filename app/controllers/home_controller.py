from flask import Blueprint, jsonify, request
from app import db
from app.models import Student, Staff, Announcement  # adjust imports as needed

home_bp = Blueprint('home', __name__, url_prefix='/home')

# Home page route
@home_bp.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'Welcome to [Hilltop Junior School Kasangati] API',
        'status': 'We strive  to high standards  in Learning and behavior.'
    }), 200

# About page route
@home_bp.route('/about', methods=['GET'])
def about():
    return jsonify({
        'school_name': 'Hilltop Junior School Kasangati',
        'established': 2010,
        'motto': 'Knowledge, Discipline, Excellence',
        'location': 'Kasangati, ugannda'
    }), 200

# Announcements route
@home_bp.route('/announcements', methods=['GET'])
def announcements():
    all_announcements = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return jsonify([a.to_dict() for a in all_announcements]), 200

# Contact route
@home_bp.route('/contact', methods=['GET'])
def contact():
    return jsonify({
        'phone': '+1234567890',
        'email': 'info@school.com',
        'address': '123 School Street, City, Country'
    }), 200

# Optional: Get list of students
@home_bp.route('/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students]), 200

# Optional: Get list of staff
@home_bp.route('/staff', methods=['GET'])
def get_staff():
    staff = Staff.query.all()
    return jsonify([s.to_dict() for s in staff]), 200
