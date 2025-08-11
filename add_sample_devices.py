#!/usr/bin/env python3
"""
Quick fix: Add sample devices to see API working
"""

from app import create_app, db
from database.models import Device, Alert
from config import get_config
from datetime import datetime
import random

def add_sample_devices():
    """Add sample devices for testing"""
    
    sample_devices = [
        {
            'device_id': 'ECG_001',
            'device_name': 'ECG Monitor - ICU Room 101',
            'device_type': 'ECG Monitor',
            'department': 'ICU',
            'room_number': '101',
            'ip_address': '192.168.1.101',
            'manufacturer': 'Philips',
            'model': 'IntelliVue MX40'
        },
        {
            'device_id': 'BP_002',
            'device_name': 'Blood Pressure Monitor - Ward 102',
            'device_type': 'Blood Pressure Monitor',
            'department': 'General Ward',
            'room_number': '102',
            'ip_address': '192.168.1.102',
            'manufacturer': 'Omron',
            'model': 'HEM-7120'
        },
        {
            'device_id': 'INS_003',
            'device_name': 'Insulin Pump - Diabetes Care',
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
    
    print("Adding sample devices...")
    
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
    
    # Add some sample alerts
    devices = Device.query.all()
    if devices and Alert.query.count() == 0:
        print("Adding sample alerts...")
        
        for i, device in enumerate(devices[:3]):  # Add alerts for first 3 devices
            alert = Alert(
                device_id=device.id,
                alert_type='anomaly',
                severity=['low', 'medium', 'high'][i % 3],
                title=f'Test alert for {device.device_name}',
                description=f'Sample anomaly detected in {device.device_type}',
                status='open'
            )
            db.session.add(alert)
            print(f"✅ Created alert for: {device.device_name}")
    
    db.session.commit()
    
    print(f"\n📊 Database Summary:")
    print(f"   Devices: {Device.query.count()}")
    print(f"   Alerts: {Alert.query.count()}")

# Update the create_sample_devices function
def create_sample_devices():
    # ... existing code ...
    
    for device_data in sample_devices:
        existing_device = Device.query.filter_by(device_id=device_data['device_id']).first()
        if not existing_device:
            device = Device(
                # ... existing fields ...
                last_seen=datetime.utcnow()  # This ensures device shows as online
            )
            db.session.add(device)
        else:
            # Update existing device to show as online
            existing_device.last_seen = datetime.utcnow()
            
    db.session.commit()

def main():
    config = get_config()
    app = create_app(config)
    
    with app.app_context():
        add_sample_devices()
        print("✅ Sample data added successfully!")

if __name__ == "__main__":
    main()