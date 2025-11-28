from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Gallery(db.Model):
 id = db.Column(db.Integer, primary_key=True)
 filename = db.Column(db.String(255), nullable=False)
 media_type = db.Column(db.String(50), nullable=False)  # 'image' or 'video'


def to_dict(self):
    return {
        'id': self.id,
        'filename': self.filename,
        'media_type': self.media_type
    }

