"""
API Package Initialization
Step 8: Authentication API Setup
"""

from flask import Blueprint

# Create API blueprint
api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

def init_api(app):
    """Initialize API with Flask app"""
    # Import auth routes (includes device endpoints)
    from . import auth_routes
    print("✅ Auth routes loaded")
    
    app.register_blueprint(api_bp)
    print("✅ API routes registered")