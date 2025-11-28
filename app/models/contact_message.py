from app.extensions import db
from datetime import datetime

class ContactMessage(db.Model):
    __tablename__ = "contact_messages"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=True)
    phone = db.Column(db.String(50), nullable=True)
    message = db.Column(db.Text, nullable=False)

    responded = db.Column(db.Boolean, default=False, nullable=False)
    response_text = db.Column(db.Text, nullable=True)
    responded_at = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.now, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, nullable=False )
    
    reply = db.Column(db.Text) 
    replied_at = db.Column(db.DateTime)  
    def __repr__(self):
        return f"<ContactMessage from {self.first_name} {self.last_name} - {self.email or self.phone}>"
