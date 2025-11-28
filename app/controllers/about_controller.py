from flask import Blueprint, jsonify
from app import db
from app.models import TeamMember  # optional, if you want to list staff/founders

aboutus_bp = Blueprint('aboutus', __name__, url_prefix='/aboutus')

# School overview
@aboutus_bp.route('/', methods=['GET'])
def about_school():
    return jsonify({
        'school_name': 'Sunrise International School',
        'established': 1995,
        'motto': 'Knowledge, Discipline, Excellence',
        'mission': 'To provide quality education and nurture responsible global citizens.',
        'vision': 'To become a center of academic excellence and holistic development.',
        'values': ['Integrity', 'Respect', 'Discipline', 'Innovation'],
        'location': '123 School Street, City, Country'
    }), 200

# Optional: List team members (founders, principals, or leadership)
@aboutus_bp.route('/team', methods=['GET'])
def team_members():
    members = TeamMember.query.all()
    return jsonify([m.to_dict() for m in members]), 200

# Optional: Get a single team member by ID
@aboutus_bp.route('/team/<int:member_id>', methods=['GET'])
def get_team_member(member_id):
    member = TeamMember.query.get_or_404(member_id)
    return jsonify(member.to_dict()), 200
