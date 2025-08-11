#!/usr/bin/env python3
"""
Project Setup Script
Creates the basic directory structure for Healthcare IoT Anomaly Detection System
"""

import os

def create_directory_structure():
    """Create the project directory structure"""
    
    directories = [
        'app',
        'app/models',
        'app/api',
        'app/services',
        'app/utils',
        'app/static',
        'app/static/css',
        'app/static/js',
        'app/static/images',
        'templates',
        'database',
        'data',
        'data/logs',
        'data/models',
        'data/uploads',
        'ml_training',
        'tests',
        'docs'
    ]
    
    print("Creating directory structure...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created: {directory}/")
    
    # Create __init__.py files for Python packages
    init_files = [
        'app/__init__.py',
        'app/models/__init__.py',
        'app/api/__init__.py',
        'app/services/__init__.py',
        'app/utils/__init__.py',
        'database/__init__.py',
        'ml_training/__init__.py',
        'tests/__init__.py'
    ]
    
    print("\nCreating __init__.py files...")
    for init_file in init_files:
        with open(init_file, 'w') as f:
            f.write('# This file makes Python treat the directory as a package\n')
        print(f"✓ Created: {init_file}")
    
    print("\n🎉 Project structure created successfully!")
    print("\nNext steps:")
    print("1. Run this script: python setup_project.py")
    print("2. Create .env file for environment variables")
    print("3. Test basic configuration")

def create_env_template():
    """Create .env template file"""
    env_content = """# Healthcare IoT Anomaly Detection System - Environment Variables
# Copy this file to .env and update the values

# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-super-secret-key-change-in-production
JWT_SECRET_KEY=your-jwt-secret-key-change-in-production

# Database Configuration
DATABASE_URL=sqlite:///healthcare_iot.db

# Encryption Configuration
ENCRYPTION_KEY=your-encryption-key-change-in-production

# Hospital Configuration
HOSPITAL_NAME=Kathmandu Valley Healthcare
ORGANIZATION_ID=KV-HEALTH-001
TIMEZONE=Asia/Kathmandu

# Anomaly Detection Configuration
ANOMALY_THRESHOLD=0.1
MODEL_RETRAIN_INTERVAL=7

# Logging Configuration
LOG_LEVEL=DEBUG
"""
    
    with open('.env.template', 'w') as f:
        f.write(env_content)
    
    print("✓ Created: .env.template")
    print("Please copy .env.template to .env and update the values")

if __name__ == "__main__":
    create_directory_structure()
    create_env_template()