from flask import Flask, send_from_directory, render_template_string
from dotenv import load_dotenv
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os

# Import extensions
from .extensions import db, migrate, login_manager, jwt, bcrypt

# Import blueprints
from app.controllers.user_controller import users
from app.controllers.contactmessage_controller import contact
from app.controllers.home_controller import home_bp
from app.controllers.contactinfo_controller import contact_info
from app.controllers.footer_controller import footer_bp
from app.controllers.about_controller import aboutus_bp
from app.controllers.auth_controller import auth

from config import Config

# Utility function
def save_file(file, folder="hero"):
    if not file:
        return None
    filename = secure_filename(file.filename)
    
    # Determine path based on folder type
    folder_map = {
        "hero": Config.UPLOAD_FOLDER_ABOUT_HERO,
        "operations": Config.UPLOAD_FOLDER_ABOUT_OPERATIONS,
        "team": Config.UPLOAD_FOLDER_ABOUT_TEAM,
        "pillars": Config.UPLOAD_FOLDER_ABOUT_PILLARS,
        "focus_areas": Config.UPLOAD_FOLDER_ABOUT_FOCUS
    }
    path = folder_map.get(folder, Config.UPLOAD_FOLDER_ABOUT)
    full_path = os.path.join(path, filename)
    file.save(full_path)
    return f"/uploads/about/{folder}/{filename}"

# Flask App Factory
def create_app():
    load_dotenv()

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    STATIC_FOLDER = os.path.join(BASE_DIR, '..', 'static')
    UPLOAD_FOLDER = os.path.join(STATIC_FOLDER, 'uploads', 'products')

    app = Flask(__name__, static_url_path='/static', static_folder=STATIC_FOLDER)
    app.config.from_object(Config)
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

    # Upload Routes
    @app.route('/uploads/products/<filename>')
    def uploaded_product_file(filename):
        return send_from_directory(os.path.join(app.static_folder, 'uploads/products'), filename)

    @app.route('/uploads/home/<path:filename>')
    def uploaded_home_file(filename):
        return send_from_directory(os.path.join(app.static_folder, 'uploads/home'), filename)

    @app.route('/uploads/about/<folder>/<filename>')
    def uploaded_about_file(folder, filename):
        return send_from_directory(os.path.join(app.static_folder, 'uploads/about', folder), filename)

    # CORS
    CORS(
        app,
        resources={r"/api/*": {"origins": ""}},
        supports_credentials=True,
        allow_headers=["Content-Type", "Authorization"]
    )

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)  # Essential for flask db commands
    login_manager.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)

    # Brevo Email Config
    app.config["BREVO_API_KEY"] = os.getenv("BREVO_API_KEY")
    app.config["SENDER_EMAIL"] = os.getenv("SENDER_EMAIL")
    app.config["SENDER_NAME"] = os.getenv("SENDER_NAME")

    print("Brevo key loaded:", bool(app.config["BREVO_API_KEY"]))
    print("Sender email:", app.config["SENDER_EMAIL"])

    # Import models here (so migrations can detect them)
    from app.models.user import User
    from app.models.contact_message import ContactMessage
    from app.models.about import AboutPage, Operation, CorePillar, FocusArea, TeamMember
    from app.models.home import HomePage, GalleryImage, ProductPreview
    from app.models.contact_info import ContactInfo
    from app.models.footer import FooterInfo

    # Register Blueprints
    app.register_blueprint(auth, url_prefix="/api/v1/auth")
    app.register_blueprint(users, url_prefix="/api/v1/users")
    app.register_blueprint(contact, url_prefix="/api/v1/contact")
    app.register_blueprint(home_bp, url_prefix="/api/v1/home")
    app.register_blueprint(contact_info)
    app.register_blueprint(footer_bp)
    app.register_blueprint(aboutus_bp)

    # Simple landing page
    @app.route("/")
    def index():
        return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Hilltop Junior School</title>
            <style>
                body { margin: 0; font-family: Arial, sans-serif; background-color: #f9fff9; display: flex; align-items: center; justify-content: center; height: 100vh; }
                .card { background-color: white; border-radius: 10px; box-shadow: 0 4px 20px rgba(0,0,0,0.1); padding: 30px; max-width: 400px; text-align: center; border-top: 6px solid #2e7d32; }
                h1 { color: #2e7d32; margin-bottom: 10px; }
                p { color: #555; font-size: 1rem; }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>Hilltop Junior School</h1>
                <p>Backend server is running successfully.</p>
            </div>
        </body>
        </html>
        """)

    return app
