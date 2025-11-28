from flask import Blueprint, request, jsonify, current_app, send_from_directory
from werkzeug.utils import secure_filename
import os
from models import db, Gallery  # Your Gallery model

gallery_bp = Blueprint('gallery', __name__, url_prefix='/gallery')


ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'mov', 'avi', 'mkv'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Get all gallery items

@gallery_bp.route('/', methods=['GET'])
def get_gallery():
   items = Gallery.query.all()
   return jsonify([item.to_dict() for item in items])

# Upload a new image/video
@gallery_bp.route('/upload', methods=['POST'])
def upload_media():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        upload_folder = current_app.config.get('UPLOAD_FOLDER', 'uploads')
        os.makedirs(upload_folder, exist_ok=True)
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)

        media_type = 'video' if filename.rsplit('.', 1)[1].lower() in {'mp4', 'mov', 'avi', 'mkv'} else 'image'
        new_item = Gallery(filename=filename, media_type=media_type)
        db.session.add(new_item)
        db.session.commit()
        
        return jsonify(new_item.to_dict()), 201
    
    return jsonify({'error': 'File type not allowed'}), 400
# Get a single image/video by id

@gallery_bp.route('/[int:item_id](int:item_id)', methods=['GET'])
def get_media(item_id):
   item = Gallery.query.get_or_404(item_id)
   upload_folder = current_app.config.get('UPLOAD_FOLDER', 'uploads')
   return send_from_directory(upload_folder, item.filename)

# Delete an image/video
@gallery_bp.route('/<int:item_id>', methods=['DELETE'])
def delete_media(item_id):
    item = Gallery.query.get_or_404(item_id)
    upload_folder = current_app.config.get('UPLOAD_FOLDER', 'uploads')
    
    try:
        os.remove(os.path.join(upload_folder, item.filename))
    except FileNotFoundError:
        pass

    db.session.delete(item)
    db.session.commit()
    
    return jsonify({'message': 'Item deleted'}), 200