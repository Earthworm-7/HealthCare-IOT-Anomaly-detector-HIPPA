#!/usr/bin/env python3
"""
Database Initialization Script
Step 7: Initialize database with sample data
"""

from app import create_app, db
from database.models import User, Device, Alert
from config import get_config
from datetime import datetime, timedelta
import random

def create_sample_devices():
    """Create sample IoT devices for testing"""
    
    sample_devices = [
        {
            'device_id': 'ECG_001',
            'device_name': 'ECG Monitor - Room 101',
            'device_type': 'ECG Monitor',
            'department': 'ICU',
            'room_number': '101',
            'ip_address': '192.168.1.101',
            'manufacturer': 'Philips',
            'model': 'IntelliVue MX40'
        },
        {
            'device_id': 'BP_002',
            'device_name': 'Blood Pressure Monitor - Room 102',
            'device_type': 'Blood Pressure Monitor',
            'department': 'General Ward',
            'room_number': '102',
            'ip_address': '192.168.1.102',
            'manufacturer': 'Omron',
            'model': 'HEM-7120'
        },
        {
            'device_id': 'INS_003',
            'device_name': 'Insulin Pump - Patient A',
            'device_type': 'Insulin Pump',
            'department': 'Endocrinology',
            'room_number': '103',
            'ip_address': '192.168.1.103',
            'manufacturer': 'Medtronic',
            'model': 'MiniMed 670G'
        },
        {
            'device_id': 'PULSE_004',
            'device_name': 'Pulse Oximeter - Emergency',
            'device_type': 'Pulse Oximeter',
            'department': 'Emergency',
            'room_number': 'ER-01',
            'ip_address': '192.168.1.104',
            'manufacturer': 'Masimo',
            'model': 'Rad-97'
        },
        {
            'device_id': 'TEMP_005',
            'device_name': 'Digital Thermometer - Pediatrics',
            'device_type': 'Thermometer',
            'department': 'Pediatrics',
            'room_number': '201',
            'ip_address': '192.168.1.105',
            'manufacturer': 'Braun',
            'model': 'ThermoScan 7'
        }
    ]
    
    print("Creating sample devices...")
    
    for device_data in sample_devices:
        # Check if device already exists
        existing_device = Device.query.filter_by(device_id=device_data['device_id']).first()
        if not existing_device:
            device = Device(
                device_id=device_data['device_id'],
                device_name=device_data['device_name'],
                device_type=device_data['device_type'],
                hospital_name='Kathmandu Valley Healthcare',
                department=device_data['department'],
                room_number=device_data['room_number'],
                ip_address=device_data['ip_address'],
                manufacturer=device_data['manufacturer'],
                model=device_data['model'],
                firmware_version='1.0.0',
                status='active',
                last_seen=datetime.utcnow()
            )
            db.session.add(device)
            print(f"✅ Created device: {device_data['device_name']}")
        else:
            print(f"ℹ️  Device already exists: {device_data['device_name']}")
    
    db.session.commit()

def create_sample_alerts():
    """Create sample alerts for testing"""
    
    devices = Device.query.all()
    if not devices:
        print("⚠️  No devices found. Create devices first.")
        return
    
    sample_alerts = [
        {
            'alert_type': 'anomaly',
            'severity': 'medium',
            'title': 'Unusual data pattern detected',
            'description': 'Device showing abnormal data transmission patterns'
        },
        {
            'alert_type': 'security',
            'severity': 'high',
            'title': 'Unauthorized access attempt',
            'description': 'Multiple failed login attempts detected'
        },
        {
            'alert_type': 'device_error',
            'severity': 'low',
            'title': 'Device connection timeout',
            'description': 'Device temporarily lost network connection'
        }
    ]
    
    print("Creating sample alerts...")
    
    for i, alert_data in enumerate(sample_alerts):
        device = random.choice(devices)
        
        alert = Alert(
            device_id=device.id,
            alert_type=alert_data['alert_type'],
            severity=alert_data['severity'],
            title=alert_data['title'],
            description=alert_data['description'],
            status='open',
            created_at=datetime.utcnow() - timedelta(hours=random.randint(1, 24))
        )
        db.session.add(alert)
        print(f"✅ Created alert: {alert_data['title']}")
    
    db.session.commit()

def create_additional_users():
    """Create additional test users"""
    
    test_users = [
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
    
    print("Creating additional users...")
    
    for user_data in test_users:
        existing_user = User.query.filter_by(username=user_data['username']).first()
        if not existing_user:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                role=user_data['role'],
                hospital_name='Kathmandu Valley Healthcare',
                department=user_data['department'],
                is_active=True
            )
            user.set_password(user_data['password'])
            db.session.add(user)
            print(f"✅ Created user: {user_data['username']} ({user_data['role']})")
        else:
            print(f"ℹ️  User already exists: {user_data['username']}")
    
    db.session.commit()

def main():
    """Main initialization function"""
    
    print("=" * 60)
    print("🏥 Healthcare IoT Database Initialization")
    print("   Kathmandu Valley Healthcare Network")
    print("=" * 60)
    
    # Create app context
    config = get_config()
    app = create_app(config)
    
    with app.app_context():
        print("📊 Database initialization starting...")
        
        # Create sample data
        create_sample_devices()
        print()
        create_sample_alerts()
        print()
        create_additional_users()
        
        print()
        print("📈 Database Statistics:")
        print(f"   Users: {User.query.count()}")
        print(f"   Devices: {Device.query.count()}")
        print(f"   Alerts: {Alert.query.count()}")
        
        print()
        print("🎉 Database initialization completed!")
        print()
        print("Test Credentials:")
        print("   Admin: admin / admin123")
        print("   Doctor: doctor1 / doctor123")
        print("   Nurse: nurse1 / nurse123")
        print("   Technician: technician1 / tech123")

if __name__ == "__main__":
    main()