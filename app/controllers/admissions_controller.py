from flask import Blueprint, request, jsonify, current_app
from app import db
from app.models import AdmissionApplication  # make sure this model exists
import datetime

admissions_bp = Blueprint('admissions', __name__, url_prefix='/admissions')

# Submit a new admission application
@admissions_bp.route('/apply', methods=['POST'])
def apply():
    data = request.get_json()
    
    required_fields = ['student_name', 'date_of_birth', 'parent_name', 'parent_email', 'grade_applied', 'contact_number']
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return jsonify({'error': f'Missing fields: {", ".join(missing_fields)}'}), 400

    # Create a new application
    new_application = AdmissionApplication(
        student_name=data['student_name'],
        date_of_birth=datetime.datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date(),
        parent_name=data['parent_name'],
        parent_email=data['parent_email'],
        grade_applied=data['grade_applied'],
        contact_number=data['contact_number'],
        submitted_at=datetime.datetime.utcnow(),
        status='Pending'  # default status
    )
    
    db.session.add(new_application)
    db.session.commit()
    
    return jsonify(new_application.to_dict()), 201

# Get all admission applications (admin view)
@admissions_bp.route('/applications', methods=['GET'])
def get_applications():
    applications = AdmissionApplication.query.order_by(AdmissionApplication.submitted_at.desc()).all()
    return jsonify([app.to_dict() for app in applications]), 200

# Get a single application by ID
@admissions_bp.route('/applications/<int:app_id>', methods=['GET'])
def get_application(app_id):
    app = AdmissionApplication.query.get_or_404(app_id)
    return jsonify(app.to_dict()), 200
