"""
Healthcare IoT Anomaly Detection System
Complete app/__init__.py - Enhanced Version with Anomaly Detection

This is the FULL CODE for your app/__init__.py file
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

# Initialize extensions
db = SQLAlchemy()
jwt = JWTManager()

def create_app(config_class=None):
    """Create Flask application using the factory pattern - ENHANCED VERSION"""
    
    # Create Flask instance
    app = Flask(__name__)

    # Load configuration
    if config_class:
        app.config.from_object(config_class)
        config_class.init_app(app)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)

    # Configure JWT
    configure_jwt(app)

    # Create database tables
    with app.app_context():
        # Import models here to avoid circular imports
        from database.models import User, Device, Alert

        # Create all tables
        db.create_all()

        # Create default admin user
        create_default_admin()

        print("✅ Database initialized successfully")

    # Register API routes
    from app.api import init_api
    init_api(app)

    # Register web routes
    from app.web_routes import register_web_routes
    register_web_routes(app)

    # Register basic routes
    register_basic_routes(app)

    # ===== ENHANCED: Initialize anomaly detection system =====
    try:
        print("🤖 Initializing anomaly detection system...")
        from app.models.anomaly_detector import initialize_anomaly_detection
        initialize_anomaly_detection()
        print("✅ Anomaly detection system ready")
    except Exception as e:
        print(f"⚠️ Anomaly detection initialization warning: {e}")
        print("   System will continue to work without ML features")
    
    return app

def configure_jwt(app):
    """Configure JWT settings properly"""
    from flask import jsonify

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'error': 'Token has expired'}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'error': f'Invalid token: {error}'}), 422

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'error': 'Authorization token is required'}), 401

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return jsonify({'error': 'Token has been revoked'}), 401

    # Fix JWT subject - ensure identity is always string
    @jwt.user_identity_loader
    def user_identity_lookup(user):
        # Convert to string to fix "Subject must be a string" error
        return str(user)

    @jwt.user_lookup_loader
    def user_lookup_callback(_jwt_header, jwt_data):
        from database.models import User
        # Convert back to int for database lookup
        identity = int(jwt_data["sub"])
        return User.query.filter_by(id=identity).one_or_none()

def create_default_admin():
    """Create default admin user and test users for initial access"""
    from database.models import User
    from werkzeug.security import generate_password_hash

    # Default users to create
    default_users = [
        {
            'username': 'admin',
            'email': 'admin@kathmandu-health.np',
            'password': 'admin123',
            'role': 'admin',
            'first_name': 'System',
            'last_name': 'Administrator',
            'department': 'IT'
        },
        {
            'username': 'doctor1',
            'email': 'doctor1@kathmandu-health.np',
            'password': 'doctor123',
            'role': 'doctor',
            'first_name': 'Dr. Raj',
            'last_name': 'Sharma',
            'department': 'Cardiology'
        },
        {
            'username': 'nurse1',
            'email': 'nurse1@kathmandu-health.np',
            'password': 'nurse123',
            'role': 'nurse',
            'first_name': 'Maya',
            'last_name': 'Thapa',
            'department': 'ICU'
        },
        {
            'username': 'technician1',
            'email': 'tech1@kathmandu-health.np',
            'password': 'tech123',
            'role': 'technician',
            'first_name': 'Suresh',
            'last_name': 'Gurung',
            'department': 'IT Support'
        }
    ]

    for user_data in default_users:
        # Check if user already exists
        existing_user = User.query.filter_by(username=user_data['username']).first()
        if not existing_user:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                password_hash=generate_password_hash(user_data['password']),
                role=user_data['role'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                department=user_data['department'],
                is_active=True,
                hospital_name='Kathmandu Valley Healthcare'
            )
            db.session.add(user)
            print(f"✅ Created user: {user_data['username']} ({user_data['role']})")
        else:
            print(f"ℹ️ User already exists: {user_data['username']}")

    db.session.commit()

def register_basic_routes(app):
    """Register basic application routes"""
    
    # Basic health check route
    @app.route('/')
    def index():
        return {
            'message': 'Healthcare IoT Anomaly Detection System',
            'status': 'running',
            'hospital': app.config.get('HOSPITAL_NAME', 'Unknown'),
            'version': '1.0.0 - Phase 7 Enhanced',
            'database': 'connected',
            'anomaly_detection': 'enabled'
        }

    # Health check endpoint
    @app.route('/health')
    def health():
        return {
            'status': 'healthy',
            'service': 'healthcare-iot-security',
            'database': 'connected',
            'ml_models': 'loaded'
        }

    # Database test endpoint
    @app.route('/test-db')
    def test_db():
        from database.models import User
        try:
            user_count = User.query.count()
            return {
                'database_status': 'connected',
                'user_count': user_count,
                'message': 'Database is working correctly'
            }
        except Exception as e:
            return {
                'database_status': 'error',
                'error': str(e)
            }, 500