"""
Simplified API Routes - Working Version
Step 12: Simple but functional API for anomaly detection demo
"""

from flask import request, jsonify, session
from datetime import datetime, timedelta
from database.models import User, Device, Alert
from app import db
from app.api import api_bp

# Simple session-based authentication (no JWT complexity)
@api_bp.route('/simple/login', methods=['POST'])
def simple_login():
    """Simple login with sessions"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.is_active:
            # Store user in session
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            session.permanent = True
            
            # Update last login
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            return jsonify({
                'message': 'Login successful',
                'user': user.to_dict(),
                'session_id': session.get('user_id')
            }), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
            
    except Exception as e:
        return jsonify({'error': f'Login failed: {str(e)}'}), 500

@api_bp.route('/simple/me', methods=['GET'])
def simple_get_user():
    """Get current user from session"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Not logged in'}), 401
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'user': user.to_dict(),
            'session_active': True
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/simple/devices', methods=['GET'])
def simple_get_devices():
    """Get devices with simple session auth"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401
        
        devices = Device.query.order_by(Device.last_seen.desc()).all()
        devices_data = [device.to_dict() for device in devices]
        
        return jsonify({
            'devices': devices_data,
            'total': len(devices_data),
            'user_id': user_id
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/simple/devices', methods=['POST'])
def simple_add_device():
    """Add device with simple session auth"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401
        
        user = User.query.get(user_id)
        data = request.get_json()
        
        required_fields = ['device_id', 'device_name', 'device_type']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        # Check if device exists
        existing = Device.query.filter_by(device_id=data['device_id']).first()
        if existing:
            return jsonify({'error': 'Device already exists'}), 409
        
        # Create device
        device = Device(
            device_id=data['device_id'],
            device_name=data['device_name'],
            device_type=data['device_type'],
            hospital_name=user.hospital_name,
            department=data.get('department', 'General'),
            room_number=data.get('room_number'),
            ip_address=data.get('ip_address'),
            status='active',
            last_seen=datetime.utcnow()
        )
        
        db.session.add(device)
        db.session.commit()
        
        return jsonify({
            'message': 'Device added successfully',
            'device': device.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/simple/stats', methods=['GET'])
def simple_dashboard_stats():
    """Get dashboard stats with simple auth"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401
        
        # Device stats
        total_devices = Device.query.count()
        online_devices = Device.query.filter(
            Device.last_seen >= datetime.utcnow() - timedelta(minutes=5)
        ).count()
        
        # Alert stats
        total_alerts = Alert.query.count()
        open_alerts = Alert.query.filter_by(status='open').count()
        
        return jsonify({
            'devices': {
                'total': total_devices,
                'online': online_devices,
                'offline': total_devices - online_devices
            },
            'alerts': {
                'total': total_alerts,
                'open': open_alerts
            },
            'anomaly_detection': {
                'status': 'active',
                'last_scan': datetime.utcnow().isoformat(),
                'user_id': user_id
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/simple/logout', methods=['POST'])
def simple_logout():
    """Simple logout"""
    try:
        session.clear()
        return jsonify({'message': 'Logged out successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Anomaly Detection Demo Endpoint
@api_bp.route('/simple/detect-anomaly', methods=['POST'])
def simple_detect_anomaly():
    """Simple anomaly detection demo"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401
        
        data = request.get_json()
        device_id = data.get('device_id', 'TEST_DEVICE')
        
        # Simple rule-based anomaly detection
        import random
        
        # Simulate device data analysis
        anomaly_score = random.uniform(-1.0, 0.5)
        is_anomaly = anomaly_score < -0.3
        
        # Determine severity
        if anomaly_score < -0.8:
            severity = 'critical'
        elif anomaly_score < -0.5:
            severity = 'high'
        elif anomaly_score < -0.3:
            severity = 'medium'
        else:
            severity = 'low'
        
        result = {
            'device_id': device_id,
            'anomaly_detected': is_anomaly,
            'anomaly_score': round(anomaly_score, 3),
            'severity': severity,
            'confidence': round(abs(anomaly_score), 3),
            'timestamp': datetime.utcnow().isoformat(),
            'analysis': {
                'data_size': data.get('data_size', random.randint(100, 5000)),
                'access_time': data.get('access_time', datetime.utcnow().hour),
                'department': data.get('department', 'ICU')
            }
        }
        
        # Create alert if anomaly detected
        if is_anomaly:
            device = Device.query.filter_by(device_id=device_id).first()
            if device:
                alert = Alert(
                    device_id=device.id,
                    alert_type='anomaly',
                    severity=severity,
                    title=f'Anomaly detected in {device.device_name}',
                    description=f'Anomaly score: {anomaly_score:.3f}',
                    status='open'
                )
                db.session.add(alert)
                db.session.commit()
                result['alert_created'] = True
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500