"""
Configuration settings for Healthcare IoT Anomaly Detection System
Step 3: Basic Configuration Setup
"""

import os
from datetime import timedelta

class Config:
    """Base configuration class"""
    
    # Basic Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database Configuration (SQLite for development)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///healthcare_iot.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Basic Security Settings
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)  # 24 hours for development
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)  # 30 days
    JWT_ALGORITHM = 'HS256'
    
    # Hospital Settings
    HOSPITAL_NAME = os.environ.get('HOSPITAL_NAME') or 'Kathmandu Valley Healthcare'
    ORGANIZATION_ID = os.environ.get('ORGANIZATION_ID') or 'KV-HEALTH-001'
    
    # File paths
    LOG_FILE_PATH = os.path.join(os.getcwd(), 'data', 'logs', 'app.log')
    
    @staticmethod
    def init_app(app):
        """Initialize app with this config"""
        # Create necessary directories
        os.makedirs(os.path.dirname(Config.LOG_FILE_PATH), exist_ok=True)

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///dev_healthcare_iot.db'

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # In production, these should come from environment variables
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///prod_healthcare_iot.db'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Get configuration based on environment"""
    return config[os.environ.get('FLASK_ENV') or 'development']