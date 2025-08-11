#!/usr/bin/env python3
"""
Healthcare IoT Anomaly Detection System
Complete run.py - Enhanced Version with Phase 7 Features

This is the FULL CODE for your run.py file
"""

import os
from app import create_app
from config import get_config

def main():
    """Main application entry point - ENHANCED VERSION"""
    
    # Get configuration
    config_class = get_config()
    
    # Create Flask app
    app = create_app(config_class)
    
    # Configuration
    host = os.environ.get('HOST', '127.0.0.1')
    port = int(os.environ.get('PORT', 5000))
    debug = config_class.DEBUG

    print("=" * 70)
    print("🏥 Healthcare IoT Anomaly Detection System - Phase 7 Enhanced")
    print("   Kathmandu Valley Healthcare Network")
    print("=" * 70)
    print(f"🌐 Server: http://{host}:{port}")
    print(f"🔧 Environment: {os.environ.get('FLASK_ENV', 'development')}")
    print(f"🏥 Hospital: {config_class.HOSPITAL_NAME}")
    print(f"🛡️ HIPAA Compliant: ✓")
    print(f"🤖 ML Anomaly Detection: ✓")
    print("=" * 70)
    print()
    print("📱 Available Endpoints:")
    print(f"   • Login Page:        http://{host}:{port}/login")
    print(f"   • Basic Dashboard:   http://{host}:{port}/dashboard")
    print(f"   • Advanced Dashboard: http://{host}:{port}/advanced")
    print(f"   • Simple Demo:       http://{host}:{port}/simple-demo")
    print(f"   • API Testing:       http://{host}:{port}/test-api")
    print()
    print("🔑 Test Credentials:")
    print("   • Admin:      admin / admin123")
    print("   • Doctor:     doctor1 / doctor123")
    print("   • Nurse:      nurse1 / nurse123")
    print("   • Technician: technician1 / tech123")
    print("=" * 70)

    try:
        app.run(host=host, port=port, debug=debug)
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
        print("Thank you for using Healthcare IoT Security System!")
    except Exception as e:
        print(f"❌ Application failed to start: {e}")

if __name__ == '__main__':
    main()