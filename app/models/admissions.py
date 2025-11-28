from app import db
import datetime

class AdmissionApplication(db.Model):
    __tablename__ = 'admission_applications'

    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    parent_name = db.Column(db.String(100), nullable=False)
    parent_email = db.Column(db.String(120), nullable=False)
    contact_number = db.Column(db.String(20), nullable=False)
    grade_applied = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), default='Pending')  # Pending, Approved, Rejected
    submitted_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    def __repr__(self):
        return f"<AdmissionApplication {self.student_name} ({self.grade_applied})>"

    def to_dict(self):
        return {
            'id': self.id,
            'student_name': self.student_name,
            'date_of_birth': self.date_of_birth.strftime('%Y-%m-%d'),
            'parent_name': self.parent_name,
            'parent_email': self.parent_email,
            'contact_number': self.contact_number,
            'grade_applied': self.grade_applied,
            'status': self.status,
            'submitted_at': self.submitted_at.strftime('%Y-%m-%d %H:%M:%S')
        }
