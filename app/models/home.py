# models/home.py
from app import db

class HomePage(db.Model):
    __tablename__ = 'home_page'
    id = db.Column(db.Integer, primary_key=True)
    hero_title = db.Column(db.String(255))
    hero_subtitle = db.Column(db.Text)
    hero_image = db.Column(db.String(255))  # Background image
    about_title = db.Column(db.String(255))
    about_text = db.Column(db.Text)
    about_link = db.Column(db.String(255))  # Link to full About page

class ProductPreview(db.Model):
    __tablename__ = 'product_previews'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    image = db.Column(db.String(255))
    description = db.Column(db.Text)
    home_page_id = db.Column(db.Integer, db.ForeignKey('home_page.id'))

class GalleryImage(db.Model):
    __tablename__ = 'gallery_images'
    id = db.Column(db.Integer, primary_key=True)
    image = db.Column(db.String(255))
    alt_text = db.Column(db.String(255))
    home_page_id = db.Column(db.Integer, db.ForeignKey('home_page.id'))
