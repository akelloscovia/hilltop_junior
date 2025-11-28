from app.extensions import db

class FooterInfo(db.Model):
    __tablename__ = "footer_info"

    id = db.Column(db.Integer, primary_key=True)

    # Contact Info
    address = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    # Social Links
    facebook = db.Column(db.String(255))
    twitter = db.Column(db.String(255))
    instagram = db.Column(db.String(255))
    youtube = db.Column(db.String(255))
 