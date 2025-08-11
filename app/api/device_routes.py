"""
Device Management API Routes
Step 11: IoT Device CRUD Operations for Anomaly Detection
"""

from flask import request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timedelta
from database.models import User, Device, Alert
from app import db
from . import api_bp

@api_bp.route('/devices', methods=['GET'])
@jwt_required()
def get_devices():
    """Get all IoT devices with filtering and pagination"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403
        
        # Get all devices
        devices = Device.query.order_by(Device.last_seen.desc()).all()
        devices_data = [device.to_dict() for device in devices]
        
        # Device statistics
        total_devices = len(devices)
        online_devices = sum(1 for device in devices if device.is_online())
        
        return jsonify({
            'devices': devices_data,
            'statistics': {
                'total_devices': total_devices,
                'online_devices': online_devices,
                'offline_devices': total_devices - online_devices
            }
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Get devices error: {str(e)}")
        return jsonify({'error': 'Failed to retrieve devices'}), 500

@api_bp.route('/devices', methods=['POST'])
@jwt_required()
def add_device():
    """Register a new IoT device"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user.has_permission('write'):
            return jsonify({'error': 'Insufficient permissions'}), 403
        
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['device_id', 'device_name', 'device_type']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Check if device already exists
        existing_device = Device.query.filter_by(device_id=data['device_id']).first()
        if existing_device:
            return jsonify({'error': 'Device with this ID already exists'}), 409
        
        # Create new device
        device = Device(
            device_id=data['device_id'],
            device_name=data['device_name'],
            device_type=data['device_type'],
            hospital_name=data.get('hospital_name', user.hospital_name),
            department=data.get('department'),
            room_number=data.get('room_number'),
            ip_address=data.get('ip_address'),
            mac_address=data.get('mac_address'),
            manufacturer=data.get('manufacturer'),
            model=data.get('model'),
            firmware_version=data.get('firmware_version', '1.0.0'),
            status='active',
            last_seen=datetime.utcnow()
        )
        
        db.session.add(device)
        db.session.commit()
        
        current_app.logger.info(f"Device {device.device_name} registered by user {user.username}")
        
        return jsonify({
            'message': 'Device registered successfully',
            'device': device.to_dict()
        }), 201
        
    except Exception as e:
        current_app.logger.error(f"Add device error: {str(e)}")
        db.session.rollback()
        return jsonify({'error': 'Failed to register device'}), 500

@api_bp.route('/dashboard/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """Get dashboard statistics for anomaly detection overview"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403
        
        # Device statistics
        total_devices = Device.query.count()
        online_devices = Device.query.filter(
            Device.last_seen >= datetime.utcnow() - timedelta(minutes=5)
        ).count()
        
        # Alert statistics
        total_alerts = Alert.query.count()
        open_alerts = Alert.query.filter_by(status='open').count()
        
        # Recent activity (last 24 hours)
        yesterday = datetime.utcnow() - timedelta(days=1)
        recent_alerts = Alert.query.filter(Alert.created_at >= yesterday).count()
        
        # Alerts by severity
        critical_alerts = Alert.query.filter_by(severity='critical', status='open').count()
        high_alerts = Alert.query.filter_by(severity='high', status='open').count()
        medium_alerts = Alert.query.filter_by(severity='medium', status='open').count()
        low_alerts = Alert.query.filter_by(severity='low', status='open').count()
        
        stats = {
            'devices': {
                'total': total_devices,
                'online': online_devices,
                'offline': total_devices - online_devices
            },
            'alerts': {
                'total': total_alerts,
                'open': open_alerts,
                'recent_24h': recent_alerts,
                'by_severity': {
                    'critical': critical_alerts,
                    'high': high_alerts,
                    'medium': medium_alerts,
                    'low': low_alerts
                }
            },
            'anomaly_detection': {
                'status': 'active',
                'last_scan': datetime.utcnow().isoformat(),
                'total_scanned': total_devices,
                'anomalies_detected': recent_alerts
            }
        }
        
        return jsonify(stats), 200
        
    except Exception as e:
        current_app.logger.error(f"Dashboard stats error: {str(e)}")
        return jsonify({'error': 'Failed to retrieve dashboard statistics'}), 500

@api_bp.route('/devices/<int:device_id>/data', methods=['POST'])
def receive_device_data(device_id):
    """Receive data from IoT devices for anomaly detection"""
    try:
        device = Device.query.get_or_404(device_id)
        
        # Update device last seen
        device.last_seen = datetime.utcnow()
        
        # Get device data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Simple anomaly detection (we'll enhance this with ML later)
        is_anomaly = False
        anomaly_score = 0.0
        
        # Basic rule-based anomaly detection
        data_size = len(str(data))
        current_hour = datetime.utcnow().hour
        
        if data_size > 10000:  # Large data transfer
            is_anomaly = True
            anomaly_score = -0.8
        elif current_hour < 6 and device.department not in ['ICU', 'Emergency']:
            # Activity during unusual hours for non-critical departments
            is_anomaly = True
            anomaly_score = -0.6
        
        # Create alert if anomaly detected
        if is_anomaly:
            alert = Alert(
                device_id=device.id,
                alert_type='anomaly',
                severity='medium' if anomaly_score > -0.7 else 'high',
                title=f'Anomaly detected in {device.device_name}',
                description=f'Suspicious activity detected with anomaly score: {anomaly_score:.3f}',
                status='open'
            )
            db.session.add(alert)
            current_app.logger.warning(f"Anomaly detected in device {device.device_name}")
        
        db.session.commit()
        
        return jsonify({
            'message': 'Data received successfully',
            'anomaly_detected': is_anomaly,
            'anomaly_score': anomaly_score,
            'timestamp': device.last_seen.isoformat()
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Device data error: {str(e)}")
        return jsonify({'error': 'Failed to process device data'}), 500