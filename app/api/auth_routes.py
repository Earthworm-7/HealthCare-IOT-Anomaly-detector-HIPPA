"""
Authentication API Routes
Updated for role-based dashboard redirection
"""

from flask import request, jsonify, current_app
from flask_jwt_extended import (
    create_access_token, create_refresh_token,
    jwt_required, get_jwt_identity, get_jwt
)
from datetime import datetime, timedelta
from database.models import User
from app import db
from . import api_bp
from app.models.anomaly_detector import anomaly_detector
import json
import random

@api_bp.route('/auth/login', methods=['POST'])
def login():
    """User login endpoint with role-based redirection"""
    try:
        # Get request data
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        username = data.get('username')
        password = data.get('password')

        # Validate input
        if not username or not password:
            return jsonify({'error': 'Username and password are required'}), 400

        # Find user
        user = User.query.filter_by(username=username).first()
        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401

        # Check password
        if not user.check_password(password):
            return jsonify({'error': 'Invalid credentials'}), 401

        # Check if user is active
        if not user.is_active:
            return jsonify({'error': 'Account is disabled'}), 401

        # Create tokens with longer expiration
        access_token = create_access_token(
            identity=user.id,
            expires_delta=timedelta(hours=24)  # 24 hours for development
        )
        refresh_token = create_refresh_token(
            identity=user.id,
            expires_delta=timedelta(days=30)  # 30 days
        )

        # Update last login
        user.last_login = datetime.utcnow()
        db.session.commit()

        # Determine redirect URL based on role
        redirect_url = '/advanced'  # Default for all users
        if user.role == 'admin':
            redirect_url = '/admin-dashboard'
        elif user.role == 'technician':
            redirect_url = '/technician-dashboard'
        elif user.role == 'doctor':
            redirect_url = '/doctor-dashboard'
        elif user.role == 'nurse':
            redirect_url = '/nurse-dashboard'
        else:
            redirect_url = '/advanced'

        # Log successful login
        current_app.logger.info(f"User {username} logged in successfully")

        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': user.to_dict(),
            'redirect_url': redirect_url
        }), 200

    except Exception as e:
        current_app.logger.error(f"Login error: {str(e)}")
        return jsonify({'error': 'Login failed'}), 500

# Add this route to your Project/app/api/auth_routes.py file

@api_bp.route('/hipaa/compliance-report', methods=['GET'])
@jwt_required()
def hipaa_compliance_report_data():
    """HIPAA Compliance Report Data - Restricted to medical staff and admins"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        # Access control: Only doctors, nurses, and admins
        if user.role not in ['doctor', 'nurse', 'admin']:
            return jsonify({'error': 'Access denied. HIPAA reports are restricted to medical staff and administrators.'}), 403
        
        # Generate comprehensive HIPAA compliance data
        now = datetime.utcnow()
        last_7d = now - timedelta(days=7)
        last_30d = now - timedelta(days=30)
        
        # Device compliance statistics
        from database.models import Device, Alert
        
        total_devices = Device.query.count()
        online_devices = Device.query.filter(
            Device.last_seen >= now - timedelta(minutes=5)
        ).count()
        
        # Alert statistics for HIPAA reporting
        total_alerts = Alert.query.filter(Alert.created_at >= last_7d).count()
        critical_alerts = Alert.query.filter(
            Alert.severity == 'critical',
            Alert.created_at >= last_7d
        ).count()
        
        security_alerts = Alert.query.filter(
            Alert.alert_type == 'security',
            Alert.created_at >= last_7d
        ).count()
        
        anomaly_alerts = Alert.query.filter(
            Alert.alert_type == 'anomaly',
            Alert.created_at >= last_7d
        ).count()
        
        # HIPAA Safeguards Compliance Assessment
        administrative_compliance = {
            'access_management': True,  # Role-based access implemented
            'security_officer': True,   # Admin role exists
            'workforce_training': True, # User roles and permissions
            'contingency_plan': True,   # Backup and recovery procedures
            'score': 100
        }
        
        physical_compliance = {
            'device_controls': True,    # Device registration and monitoring
            'workstation_use': True,   # User session management
            'media_controls': True,     # Data encryption and secure storage
            'facility_access': False,  # Physical security not implemented
            'score': 75
        }
        
        technical_compliance = {
            'access_control': True,     # JWT authentication
            'audit_controls': True,     # Activity logging
            'integrity': True,         # Data integrity checks
            'transmission_security': True, # HTTPS encryption
            'score': 100
        }
        
        overall_compliance_score = (
            administrative_compliance['score'] * 0.4 +
            physical_compliance['score'] * 0.3 +
            technical_compliance['score'] * 0.3
        )
        
        # Anomaly detection performance metrics
        anomaly_trends = []
        for i in range(7):
            date = now - timedelta(days=6-i)
            daily_anomalies = Alert.query.filter(
                Alert.alert_type == 'anomaly',
                Alert.created_at >= date,
                Alert.created_at < date + timedelta(days=1)
            ).count()
            anomaly_trends.append({
                'date': date.strftime('%Y-%m-%d'),
                'anomalies': daily_anomalies,
                'critical': Alert.query.filter(
                    Alert.alert_type == 'anomaly',
                    Alert.severity == 'critical',
                    Alert.created_at >= date,
                    Alert.created_at < date + timedelta(days=1)
                ).count()
            })
        
        # Device security status by type
        device_types = ['ECG Monitor', 'Blood Pressure Monitor', 'Insulin Pump', 'Pulse Oximeter', 'Thermometer']
        device_security_status = []
        
        for device_type in device_types:
            devices_of_type = Device.query.filter_by(device_type=device_type).all()
            secure_count = 0
            warning_count = 0
            critical_count = 0
            
            for device in devices_of_type:
                # Simulate security assessment
                recent_alerts = Alert.query.filter_by(device_id=device.id).filter(
                    Alert.created_at >= last_7d
                ).count()
                
                if recent_alerts == 0:
                    secure_count += 1
                elif recent_alerts <= 2:
                    warning_count += 1
                else:
                    critical_count += 1
            
            device_security_status.append({
                'device_type': device_type,
                'secure': secure_count,
                'warning': warning_count,
                'critical': critical_count,
                'total': len(devices_of_type)
            })
        
        # Security events by category
        alert_categories = {
            'Access Control': Alert.query.filter(
                Alert.description.contains('access'),
                Alert.created_at >= last_7d
            ).count(),
            'Data Integrity': Alert.query.filter(
                Alert.description.contains('data'),
                Alert.created_at >= last_7d
            ).count(),
            'Device Security': Alert.query.filter(
                Alert.alert_type == 'anomaly',
                Alert.created_at >= last_7d
            ).count(),
            'Network Security': Alert.query.filter(
                Alert.description.contains('network'),
                Alert.created_at >= last_7d
            ).count()
        }
        
        # Hourly anomaly score simulation (for real-time monitoring chart)
        hourly_anomaly_scores = []
        for hour in range(24):
            # Simulate realistic anomaly scores based on hospital activity patterns
            if 6 <= hour <= 22:  # Day shift - higher activity
                base_score = random.uniform(0.1, 0.3)
            else:  # Night shift - lower activity
                base_score = random.uniform(0.05, 0.15)
            
            hourly_anomaly_scores.append({
                'hour': f"{hour:02d}:00",
                'score': base_score,
                'threshold': 0.5
            })
        
        # Recent critical findings
        recent_critical_alerts = Alert.query.filter(
            Alert.severity.in_(['critical', 'high']),
            Alert.created_at >= last_7d
        ).order_by(Alert.created_at.desc()).limit(5).all()
        
        critical_findings = []
        for alert in recent_critical_alerts:
            critical_findings.append({
                'id': alert.id,
                'title': alert.title,
                'description': alert.description,
                'severity': alert.severity,
                'device_name': alert.device.device_name if alert.device else 'Unknown',
                'created_at': alert.created_at.isoformat(),
                'time_ago': format_time_ago(now - alert.created_at),
                'hipaa_category': determine_hipaa_category(alert)
            })
        
        # Compliance recommendations
        recommendations = generate_hipaa_recommendations(
            administrative_compliance,
            physical_compliance,
            technical_compliance,
            total_alerts,
            critical_alerts
        )
        
        report_data = {
            'report_metadata': {
                'generated_at': now.isoformat(),
                'generated_by': user.username,
                'user_role': user.role,
                'hospital_name': user.hospital_name,
                'report_period': '7 days',
                'next_review_date': (now + timedelta(days=90)).isoformat()
            },
            'compliance_summary': {
                'overall_score': round(overall_compliance_score, 1),
                'administrative': administrative_compliance,
                'physical': physical_compliance,
                'technical': technical_compliance,
                'status': 'COMPLIANT' if overall_compliance_score >= 85 else 'NON_COMPLIANT'
            },
            'security_metrics': {
                'total_devices': total_devices,
                'online_devices': online_devices,
                'total_alerts_7d': total_alerts,
                'critical_alerts_7d': critical_alerts,
                'security_alerts_7d': security_alerts,
                'anomaly_alerts_7d': anomaly_alerts,
                'uptime_percentage': round((online_devices / max(total_devices, 1)) * 100, 1)
            },
            'anomaly_trends': anomaly_trends,
            'alert_categories': alert_categories,
            'device_security_status': device_security_status,
            'hourly_anomaly_scores': hourly_anomaly_scores,
            'critical_findings': critical_findings,
            'recommendations': recommendations,
            'audit_trail': {
                'access_logs_enabled': True,
                'data_modification_logs': True,
                'authentication_logs': True,
                'device_activity_logs': True,
                'retention_period_days': 90
            }
        }
        
        current_app.logger.info(f"HIPAA compliance report generated by {user.username} ({user.role})")
        
        return jsonify(report_data), 200
        
    except Exception as e:
        current_app.logger.error(f"HIPAA compliance report error: {str(e)}")
        return jsonify({'error': 'Failed to generate HIPAA compliance report'}), 500

def determine_hipaa_category(alert):
    """Determine which HIPAA safeguard category the alert relates to"""
    description_lower = alert.description.lower()
    
    if any(keyword in description_lower for keyword in ['access', 'login', 'authentication', 'authorization']):
        return 'Administrative Safeguards'
    elif any(keyword in description_lower for keyword in ['device', 'physical', 'workstation', 'media']):
        return 'Physical Safeguards'
    elif any(keyword in description_lower for keyword in ['network', 'encryption', 'transmission', 'audit']):
        return 'Technical Safeguards'
    else:
        return 'General Security'

def generate_hipaa_recommendations(admin_compliance, physical_compliance, technical_compliance, total_alerts, critical_alerts):
    """Generate HIPAA-specific recommendations based on compliance status"""
    recommendations = []
    
    # Administrative recommendations
    if admin_compliance['score'] < 100:
        recommendations.append({
            'category': 'Administrative Safeguards',
            'priority': 'HIGH',
            'title': 'Complete Administrative Safeguards Implementation',
            'description': 'Address missing administrative controls to achieve full HIPAA compliance.',
            'actions': ['Implement missing controls', 'Update policies and procedures', 'Conduct staff training']
        })
    
    # Physical recommendations
    if physical_compliance['score'] < 100:
        recommendations.append({
            'category': 'Physical Safeguards',
            'priority': 'MEDIUM',
            'title': 'Enhance Physical Security Controls',
            'description': 'Improve physical safeguards, particularly facility access controls.',
            'actions': ['Implement facility access controls', 'Review workstation security', 'Update media handling procedures']
        })
    
    # Alert-based recommendations
    if critical_alerts > 0:
        recommendations.append({
            'category': 'Incident Response',
            'priority': 'HIGH',
            'title': 'Address Critical Security Alerts',
            'description': f'{critical_alerts} critical security alerts require immediate attention.',
            'actions': ['Investigate critical alerts', 'Implement corrective measures', 'Update security monitoring']
        })
    
    if total_alerts > 20:
        recommendations.append({
            'category': 'Monitoring and Auditing',
            'priority': 'MEDIUM',
            'title': 'Review Alert Thresholds',
            'description': 'High alert volume may indicate need for threshold adjustment.',
            'actions': ['Review alert thresholds', 'Optimize detection rules', 'Reduce false positives']
        })
    
    # General recommendations
    recommendations.append({
        'category': 'Continuous Improvement',
        'priority': 'LOW',
        'title': 'Regular Security Assessments',
        'description': 'Maintain regular security assessments to ensure ongoing compliance.',
        'actions': ['Schedule quarterly reviews', 'Update risk assessments', 'Monitor regulatory changes']
    })
    
    return recommendations

def format_time_ago(time_diff):
    """Format time difference in human-readable format"""
    total_seconds = int(time_diff.total_seconds())
    if total_seconds < 60:
        return f"{total_seconds} seconds ago"
    elif total_seconds < 3600:
        minutes = total_seconds // 60
        return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
    elif total_seconds < 86400:
        hours = total_seconds // 3600
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    else:
        days = total_seconds // 86400
        return f"{days} day{'s' if days != 1 else ''} ago"

@api_bp.route('/network/real-time-monitoring', methods=['GET'])
@jwt_required()
def get_network_monitoring():
    """Real-time network monitoring for technical dashboard"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if user.role not in ['technician', 'admin']:
            return jsonify({'error': 'Technical access required'}), 403
        
        import random
        import time
        
        # Simulate real network monitoring data
        current_time = datetime.utcnow()
        
        # Network traffic data (in Mbps)
        inbound_traffic = random.uniform(10, 100)
        outbound_traffic = random.uniform(5, 50)
        
        # Attack detection patterns
        attack_indicators = {
            'ddos_detected': random.random() < 0.05,  # 5% chance
            'port_scan_detected': random.random() < 0.08,  # 8% chance
            'unusual_traffic_spike': inbound_traffic > 80,
            'suspicious_connections': random.randint(0, 15),
            'blocked_ips': random.randint(0, 5)
        }
        
        # WiFi network status
        wifi_networks = []
        wifi_names = ['Hospital_Main', 'IoT_Devices', 'Guest_Network', 'Staff_WiFi']
        
        for wifi in wifi_names:
            wifi_networks.append({
                'name': wifi,
                'signal_strength': random.randint(60, 100),
                'connected_devices': random.randint(5, 50),
                'bandwidth_usage': random.uniform(10, 90),
                'security_status': random.choice(['Secure', 'Warning', 'Critical']),
                'encryption': 'WPA3' if wifi != 'Guest_Network' else 'WPA2'
            })
        
        # Network device status
        network_devices = [
            {
                'name': 'Main Router',
                'ip': '192.168.1.1',
                'status': 'online',
                'cpu_usage': random.uniform(20, 80),
                'memory_usage': random.uniform(30, 70),
                'uptime_days': 45
            },
            {
                'name': 'IoT Switch',
                'ip': '192.168.1.10',
                'status': 'online',
                'cpu_usage': random.uniform(15, 60),
                'memory_usage': random.uniform(25, 65),
                'uptime_days': 30
            },
            {
                'name': 'Security Firewall',
                'ip': '192.168.1.5',
                'status': 'online',
                'cpu_usage': random.uniform(40, 90),
                'memory_usage': random.uniform(50, 85),
                'uptime_days': 60
            }
        ]
        
        # Threat analysis
        threat_level = 'LOW'
        if attack_indicators['ddos_detected'] or attack_indicators['suspicious_connections'] > 10:
            threat_level = 'CRITICAL'
        elif attack_indicators['port_scan_detected'] or attack_indicators['unusual_traffic_spike']:
            threat_level = 'HIGH'
        elif attack_indicators['suspicious_connections'] > 5:
            threat_level = 'MEDIUM'
        
        network_data = {
            'timestamp': current_time.isoformat(),
            'traffic': {
                'inbound_mbps': round(inbound_traffic, 2),
                'outbound_mbps': round(outbound_traffic, 2),
                'total_mbps': round(inbound_traffic + outbound_traffic, 2),
                'packet_loss': random.uniform(0, 2),
                'latency_ms': random.uniform(5, 50)
            },
            'attack_indicators': attack_indicators,
            'threat_level': threat_level,
            'wifi_networks': wifi_networks,
            'network_devices': network_devices,
            'security_events': {
                'blocked_attempts_last_hour': random.randint(0, 20),
                'malware_detected': random.randint(0, 3),
                'intrusion_attempts': random.randint(0, 8)
            }
        }
        
        return jsonify(network_data), 200
        
    except Exception as e:
        current_app.logger.error(f"Network monitoring error: {str(e)}")
        return jsonify({'error': 'Failed to get network data'}), 500


@api_bp.route('/admin/real-time-monitoring', methods=['GET'])
@jwt_required()
def admin_real_time_monitoring():
    """Real-time monitoring endpoint for admin dashboard"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403

        # Get all devices with real-time anomaly detection
        from database.models import Device
        devices = Device.query.all()
        
        device_data = []
        total_devices = len(devices)
        active_devices = 0
        anomalies_detected = 0
        
        for device in devices:
            # Simulate real-time activity
            import random
            is_active = random.choice([True, False, True, True])  # 75% active
            activity_level = random.choice(['low', 'medium', 'high'])
            
            if is_active:
                active_devices += 1
            
            # Generate real-time metrics for admin monitoring
            real_time_metrics = {
                'access_pattern_deviation': random.uniform(0, 20),
                'data_exfiltration_risk': random.uniform(0, 25),
                'privilege_escalation_attempts': random.randint(0, 8),
                'authentication_anomalies': random.randint(0, 12),
                'system_performance': random.uniform(70, 95),
                'network_latency': random.uniform(10, 200),
                'device_health_score': random.uniform(60, 95),
                'error_rate': random.uniform(0, 10)
            }
            
            # Prepare device data for anomaly detection
            device_anomaly_data = {
                'device_id': device.device_id,
                'device_type': device.device_type,
                'device_name': device.device_name,
                'department': device.department,
                'data_size': random.randint(100, 2000),
                'access_frequency': random.randint(5, 50),
                'response_time': random.randint(20, 150),
                'error_rate': real_time_metrics['error_rate'],
                **real_time_metrics
            }
            
            # Run admin-specific anomaly detection
            anomaly_result = anomaly_detector.detect_anomaly_role_based(device_anomaly_data, 'admin')
            
            if anomaly_result.get('anomaly_detected'):
                anomalies_detected += 1
            
            device_data.append({
                'device': device.to_dict(),
                'is_active': is_active,
                'activity_level': activity_level,
                'real_time_metrics': real_time_metrics,
                'anomaly_result': anomaly_result
            })
        
        current_app.logger.info(f"Admin real-time monitoring: {total_devices} devices, {active_devices} active, {anomalies_detected} anomalies")
        
        return jsonify({
            'timestamp': datetime.utcnow().isoformat(),
            'total_devices': total_devices,
            'active_devices': active_devices,
            'anomalies_detected': anomalies_detected,
            'devices': device_data,
            'monitoring_status': 'active',
            'admin_user': user.username
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Admin real-time monitoring error: {str(e)}")
        return jsonify({'error': f'Real-time monitoring failed: {str(e)}'}), 500

@api_bp.route('/admin/simulate-scenarios', methods=['POST'])
@jwt_required()
def admin_simulate_scenarios():
    """Simulate security scenarios for admin testing"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403

        data = request.get_json() or {}
        scenario_type = data.get('scenario_type', 'normal')
        
        # Define scenario configurations
        scenarios = {
            'normal': {
                'name': 'Normal Operations',
                'description': 'Standard hospital operations',
                'security_risk': 'low',
                'anomaly_probability': 0.05
            },
            'data_breach': {
                'name': 'Data Breach Simulation',
                'description': 'Simulated unauthorized data access',
                'security_risk': 'critical',
                'anomaly_probability': 0.8
            },
            'ddos_attack': {
                'name': 'DDoS Attack Simulation',
                'description': 'Network overload simulation',
                'security_risk': 'high',
                'anomaly_probability': 0.6
            },
            'insider_threat': {
                'name': 'Insider Threat Simulation',
                'description': 'Malicious insider activity',
                'security_risk': 'high',
                'anomaly_probability': 0.7
            },
            'device_malfunction': {
                'name': 'Device Malfunction Simulation',
                'description': 'Critical device failures',
                'security_risk': 'medium',
                'anomaly_probability': 0.4
            }
        }
        
        scenario = scenarios.get(scenario_type, scenarios['normal'])
        
        # Get all devices and run scenario
        from database.models import Device
        devices = Device.query.all()
        
        results = []
        anomalies_detected = 0
        critical_alerts = 0
        
        for device in devices:
            # Generate scenario-specific device data
            device_data = generate_scenario_device_data(device, scenario)
            
            # Run anomaly detection
            anomaly_result = anomaly_detector.detect_anomaly_role_based(device_data, 'admin')
            
            if anomaly_result.get('anomaly_detected'):
                anomalies_detected += 1
                if anomaly_result.get('severity') == 'critical':
                    critical_alerts += 1
            
            results.append({
                'device': device.to_dict(),
                'scenario_data': device_data,
                'anomaly_result': anomaly_result
            })
        
        current_app.logger.info(f"Admin scenario simulation '{scenario_type}': {anomalies_detected} anomalies, {critical_alerts} critical")
        
        return jsonify({
            'scenario': scenario,
            'timestamp': datetime.utcnow().isoformat(),
            'total_devices': len(devices),
            'anomalies_detected': anomalies_detected,
            'critical_alerts': critical_alerts,
            'results': results,
            'executed_by': user.username
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Admin scenario simulation error: {str(e)}")
        return jsonify({'error': f'Scenario simulation failed: {str(e)}'}), 500

def generate_scenario_device_data(device, scenario):
    """Generate device data based on scenario type"""
    import random
    
    base_data = {
        'device_id': device.device_id,
        'device_type': device.device_type,
        'device_name': device.device_name,
        'department': device.department
    }
    
    if scenario['name'] == 'Data Breach Simulation':
        # High data access, suspicious patterns
        base_data.update({
            'data_size': random.randint(10000, 50000),
            'access_frequency': random.randint(200, 500),
            'response_time': random.randint(100, 300),
            'error_rate': random.uniform(5, 15),
            'access_pattern_deviation': random.uniform(20, 50),
            'data_exfiltration_risk': random.uniform(30, 60),
            'privilege_escalation_attempts': random.randint(10, 25),
            'authentication_anomalies': random.randint(15, 40)
        })
    elif scenario['name'] == 'DDoS Attack Simulation':
        # High network activity
        base_data.update({
            'data_size': random.randint(5000, 20000),
            'access_frequency': random.randint(300, 800),
            'response_time': random.randint(500, 2000),
            'error_rate': random.uniform(10, 30),
            'network_latency': random.uniform(1000, 5000),
            'system_performance': random.uniform(20, 50)
        })
    elif scenario['name'] == 'Insider Threat Simulation':
        # Subtle but suspicious patterns
        base_data.update({
            'data_size': random.randint(2000, 8000),
            'access_frequency': random.randint(50, 150),
            'response_time': random.randint(30, 100),
            'error_rate': random.uniform(2, 8),
            'access_pattern_deviation': random.uniform(10, 25),
            'privilege_escalation_attempts': random.randint(3, 8),
            'authentication_anomalies': random.randint(5, 15)
        })
    elif scenario['name'] == 'Device Malfunction Simulation':
        # Device performance issues
        base_data.update({
            'data_size': random.randint(50, 500),
            'access_frequency': random.randint(2, 10),
            'response_time': random.randint(800, 3000),
            'error_rate': random.uniform(20, 50),
            'system_performance': random.uniform(10, 40),
            'device_health_score': random.uniform(5, 30)
        })
    else:  # Normal operations
        base_data.update({
            'data_size': random.randint(100, 1000),
            'access_frequency': random.randint(10, 30),
            'response_time': random.randint(20, 80),
            'error_rate': random.uniform(0, 2),
            'access_pattern_deviation': random.uniform(0, 3),
            'data_exfiltration_risk': random.uniform(0, 2),
            'privilege_escalation_attempts': random.randint(0, 1),
            'authentication_anomalies': random.randint(0, 2)
        })
    
    return base_data

@api_bp.route('/auth/logout', methods=['POST'])
@jwt_required()
def logout():
    """User logout endpoint"""
    try:
        user_id = get_jwt_identity()
        current_app.logger.info(f"User {user_id} logged out successfully")
        return jsonify({'message': 'Logout successful'}), 200
    except Exception as e:
        current_app.logger.error(f"Logout error: {str(e)}")
        return jsonify({'error': 'Logout failed'}), 500

@api_bp.route('/auth/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    """Refresh access token"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user or not user.is_active:
            return jsonify({'error': 'User not found or inactive'}), 401

        # Create new access token
        new_access_token = create_access_token(
            identity=user_id,
            expires_delta=timedelta(hours=8)
        )

        return jsonify({
            'access_token': new_access_token,
            'user': user.to_dict()
        }), 200

    except Exception as e:
        current_app.logger.error(f"Token refresh error: {str(e)}")
        return jsonify({'error': 'Token refresh failed'}), 500

@api_bp.route('/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """Get current user information"""
    try:
        user_id = int(get_jwt_identity())  # Convert string back to int
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404

        return jsonify({
            'user': user.to_dict()
        }), 200

    except Exception as e:
        current_app.logger.error(f"Get user error: {str(e)}")
        return jsonify({'error': 'Failed to get user information'}), 500

@api_bp.route('/admin/users', methods=['GET'])
@jwt_required()
def admin_manage_users():
    """User management for admins"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403

        users = User.query.all()
        user_list = [u.to_dict() for u in users]
        
        return jsonify({
            'users': user_list,
            'total_users': len(user_list),
            'timestamp': datetime.utcnow().isoformat()
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Admin user management error: {str(e)}")
        return jsonify({'error': 'Failed to get users'}), 500

@api_bp.route('/admin/system-settings', methods=['GET'])
@jwt_required()
def admin_system_settings():
    """System settings for admins"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403

        # Return system configuration info
        settings = {
            'anomaly_detection': {
                'enabled': True,
                'models_trained': len(anomaly_detector.role_models),
                'last_training': datetime.utcnow().isoformat()
            },
            'monitoring': {
                'real_time_enabled': True,
                'alert_threshold': 'medium',
                'retention_days': 30
            },
            'security': {
                'authentication_required': True,
                'session_timeout': 24,
                'password_policy': 'standard'
            }
        }
        
        return jsonify({
            'settings': settings,
            'timestamp': datetime.utcnow().isoformat()
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Admin system settings error: {str(e)}")
        return jsonify({'error': 'Failed to get system settings'}), 500

@api_bp.route('/admin/security-audit', methods=['POST'])
@jwt_required()
def admin_security_audit():
    """Security audit for admins"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403

        # Simulate security audit
        audit_results = {
            'audit_timestamp': datetime.utcnow().isoformat(),
            'performed_by': user.username,
            'security_score': random.randint(75, 95),
            'vulnerabilities_found': random.randint(0, 5),
            'recommendations': [
                'Update device firmware regularly',
                'Review user access permissions quarterly',
                'Implement network segmentation',
                'Enable multi-factor authentication'
            ],
            'compliance_status': 'HIPAA Compliant',
            'next_audit_due': (datetime.utcnow() + timedelta(days=90)).isoformat()
        }
        
        current_app.logger.info(f"Security audit performed by admin {user.username}")
        
        return jsonify(audit_results), 200
        
    except Exception as e:
        current_app.logger.error(f"Security audit error: {str(e)}")
        return jsonify({'error': 'Security audit failed'}), 500

@api_bp.route('/admin/generate-report', methods=['POST'])
@jwt_required()
def admin_generate_report():
    """Generate reports for admins"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403

        data = request.get_json() or {}
        report_type = data.get('report_type', 'security_summary')
        
        # Generate report based on type
        report = {
            'report_id': f"RPT_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}",
            'report_type': report_type,
            'generated_by': user.username,
            'generated_at': datetime.utcnow().isoformat(),
            'summary': {
                'total_devices': Device.query.count() if 'Device' in locals() else 10,
                'active_alerts': random.randint(2, 15),
                'security_incidents': random.randint(0, 3),
                'system_uptime': '99.8%'
            },
            'download_url': f'/api/v1/admin/download-report/{report_type}'
        }
        
        current_app.logger.info(f"Report generated by admin {user.username}: {report_type}")
        
        return jsonify(report), 200
        
    except Exception as e:
        current_app.logger.error(f"Report generation error: {str(e)}")
        return jsonify({'error': 'Report generation failed'}), 500

@api_bp.route('/auth/change-password', methods=['POST'])
@jwt_required()
def change_password():
    """Change user password"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404

        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')

        if not current_password or not new_password:
            return jsonify({'error': 'Current and new passwords are required'}), 400

        # Verify current password
        if not user.check_password(current_password):
            return jsonify({'error': 'Current password is incorrect'}), 401

        # Validate new password (basic validation)
        if len(new_password) < 6:
            return jsonify({'error': 'New password must be at least 6 characters'}), 400

        # Update password
        user.set_password(new_password)
        user.updated_at = datetime.utcnow()
        db.session.commit()

        current_app.logger.info(f"User {user.username} changed password")
        return jsonify({'message': 'Password changed successfully'}), 200

    except Exception as e:
        current_app.logger.error(f"Change password error: {str(e)}")
        return jsonify({'error': 'Password change failed'}), 500

# Enhanced Anomaly Detection Endpoints with Role-Based Analysis

@api_bp.route('/anomaly/detect', methods=['POST'])
@jwt_required()
def enhanced_anomaly_detection():
    """Enhanced role-based anomaly detection endpoint"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        data = request.get_json() or {}

        # Get device for analysis
        device_id = data.get('device_id')
        if device_id and device_id != 'SCAN_ALL':
            from database.models import Device
            device = Device.query.filter_by(device_id=device_id).first()
            if not device:
                return jsonify({'error': 'Device not found'}), 404
        else:
            # Use first available device for demo
            from database.models import Device
            device = Device.query.first()
            if not device:
                return jsonify({'error': 'No devices available'}), 404

        # Prepare enhanced device data for role-based analysis
        import random
        device_data = {
            'device_id': device.device_id,
            'device_type': device.device_type,
            'device_name': device.device_name,
            'department': device.department,
            # Base features
            'data_size': data.get('data_size', random.randint(100, 2000)),
            'access_frequency': data.get('access_frequency', random.randint(5, 50)),
            'response_time': data.get('response_time', random.randint(20, 150)),
            'error_rate': data.get('error_rate', random.uniform(0, 3)),
            # Enhanced features based on user role
            'patient_data_access': data.get('patient_data_access', random.randint(10, 80)),
            'critical_alert_frequency': data.get('critical_alert_frequency', random.randint(1, 10)),
            'medication_dispense_rate': data.get('medication_dispense_rate', random.randint(2, 20)),
            'vital_signs_anomaly': data.get('vital_signs_anomaly', random.randint(0, 5)),
            'emergency_access_pattern': data.get('emergency_access_pattern', random.randint(1, 8)),
            'system_performance': data.get('system_performance', random.randint(70, 95)),
            'network_latency': data.get('network_latency', random.randint(10, 200)),
            'device_health_score': data.get('device_health_score', random.randint(60, 95)),
            'maintenance_pattern': data.get('maintenance_pattern', random.randint(5, 50)),
            'firmware_consistency': data.get('firmware_consistency', random.randint(60, 95)),
            'access_pattern_deviation': data.get('access_pattern_deviation', random.uniform(0, 10)),
            'privilege_escalation_attempts': data.get('privilege_escalation_attempts', random.randint(0, 5)),
            'data_exfiltration_risk': data.get('data_exfiltration_risk', random.uniform(0, 15)),
            'authentication_anomalies': data.get('authentication_anomalies', random.randint(0, 8))
        }

        # Run enhanced role-based anomaly detection
        result = anomaly_detector.detect_anomaly_role_based(device_data, user.role)

        # Create alert if anomaly detected
        if result.get('anomaly_detected'):
            from database.models import Alert
            
            # Create role-specific alert description
            alert_description = f"Role-based anomaly detection ({user.role}) identified suspicious behavior. "
            alert_description += f"Anomaly score: {result.get('anomaly_score', 0):.3f}. "
            alert_description += f"Priority: {result.get('priority_level', 'Unknown')}. "
            
            if result.get('role_specific_analysis', {}).get('immediate_concerns'):
                concerns = result['role_specific_analysis']['immediate_concerns']
                alert_description += f"Immediate concerns: {', '.join(concerns[:2])}."

            alert = Alert(
                device_id=device.id,
                alert_type='anomaly',
                severity=result.get('severity', 'medium'),
                title=f'Role-based anomaly detected by {user.role} in {device.device_name}',
                description=alert_description,
                status='open'
            )
            db.session.add(alert)
            db.session.commit()

            result['alert_created'] = True
            result['alert_id'] = alert.id

        current_app.logger.info(f"Enhanced role-based anomaly detection completed by {user.role} user {user.username}")

        return jsonify(result), 200

    except Exception as e:
        current_app.logger.error(f"Enhanced anomaly detection error: {str(e)}")
        return jsonify({'error': f'Anomaly detection failed: {str(e)}'}), 500

@api_bp.route('/anomaly/train-model', methods=['POST'])
@jwt_required()
def train_role_specific_anomaly_model():
    """Train role-specific anomaly detection models"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('write'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        data = request.get_json() or {}
        device_type = data.get('device_type', 'all')
        target_role = data.get('target_role', user.role)

        # Only admins can train models for other roles
        if target_role != user.role and user.role != 'admin':
            return jsonify({'error': 'Insufficient permissions to train models for other roles'}), 403

        if device_type == 'all':
            # Train all device types for the specified role
            device_types = ['ECG Monitor', 'Blood Pressure Monitor', 'Insulin Pump', 
                           'Pulse Oximeter', 'Thermometer']
            results = {}
            
            for dt in device_types:
                try:
                    result = anomaly_detector.train_role_specific_model(dt, target_role)
                    results[dt] = result
                except Exception as e:
                    results[dt] = {'error': str(e), 'status': 'failed'}

            current_app.logger.info(f"Role-specific models trained for {target_role} by user {user.username}")
            
            return jsonify({
                'message': f'Role-specific models trained for {target_role}',
                'results': results,
                'trained_by': user.username,
                'target_role': target_role,
                'timestamp': datetime.utcnow().isoformat()
            }), 200

        else:
            # Train specific device type model for the role
            result = anomaly_detector.train_role_specific_model(device_type, target_role)
            
            current_app.logger.info(f"Role-specific model for {device_type} trained for {target_role} by user {user.username}")
            
            return jsonify({
                'message': f'Role-specific model for {device_type} trained for {target_role}',
                'result': result,
                'trained_by': user.username,
                'target_role': target_role
            }), 200

    except Exception as e:
        current_app.logger.error(f"Role-specific model training error: {str(e)}")
        return jsonify({'error': f'Model training failed: {str(e)}'}), 500

@api_bp.route('/anomaly/model-info', methods=['GET'])
@jwt_required()
def get_role_specific_model_info():
    """Get information about role-specific anomaly detection models"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        device_type = request.args.get('device_type')
        target_role = request.args.get('role', user.role)

        # Only admins can view model info for other roles
        if target_role != user.role and user.role != 'admin':
            target_role = user.role

        model_info = anomaly_detector.get_role_model_info(target_role, device_type)
        
        # Add user context
        model_info['requested_by'] = user.username
        model_info['user_role'] = user.role
        model_info['target_role'] = target_role

        return jsonify(model_info), 200

    except Exception as e:
        current_app.logger.error(f"Get role-specific model info error: {str(e)}")
        return jsonify({'error': f'Failed to get model info: {str(e)}'}), 500

@api_bp.route('/devices/advanced', methods=['GET'])
@jwt_required()
def get_devices_advanced():
    """Enhanced device listing with role-based anomaly detection status"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        # Get query parameters for filtering
        search = request.args.get('search', '').lower()
        device_type = request.args.get('type', '')
        department = request.args.get('department', '')
        status = request.args.get('status', '')

        # Build query
        from database.models import Device, Alert
        query = Device.query

        if search:
            query = query.filter(
                (Device.device_name.contains(search)) |
                (Device.device_id.contains(search))
            )

        if device_type:
            query = query.filter(Device.device_type == device_type)

        if department:
            query = query.filter(Device.department == department)

        if status:
            query = query.filter(Device.status == status)

        devices = query.order_by(Device.last_seen.desc()).all()

        # Enhanced device data with role-specific anomaly info
        devices_data = []
        for device in devices:
            device_dict = device.to_dict()

            # Add role-specific anomaly detection info
            recent_anomalies = Alert.query.filter_by(
                device_id=device.id,
                alert_type='anomaly'
            ).filter(
                Alert.created_at >= datetime.utcnow() - timedelta(days=7)
            ).count()

            # Check if role-specific model exists
            model_key = f"{user.role}_{device.device_type}"
            has_role_model = model_key in anomaly_detector.role_models

            device_dict['anomaly_info'] = {
                'recent_anomalies_7d': recent_anomalies,
                'role_model_available': has_role_model,
                'user_role': user.role,
                'role_specific_monitoring': has_role_model,
                'last_scan': (datetime.utcnow() - timedelta(
                    minutes=random.randint(1, 60)
                )).isoformat(),
                'role_focus_areas': anomaly_detector.role_thresholds.get(user.role, {}).get('focus_areas', [])
            }

            devices_data.append(device_dict)

        # Get available role models for user's role
        available_models = [key for key in anomaly_detector.role_models.keys() if key.startswith(user.role)]

        return jsonify({
            'devices': devices_data,
            'total': len(devices_data),
            'user_role': user.role,
            'filters_applied': {
                'search': search,
                'type': device_type,
                'department': department,
                'status': status
            },
            'role_specific_models_available': available_models,
            'role_focus_areas': anomaly_detector.role_thresholds.get(user.role, {}).get('focus_areas', [])
        }), 200

    except Exception as e:
        current_app.logger.error(f"Get advanced devices error: {str(e)}")
        return jsonify({'error': 'Failed to retrieve devices'}), 500

@api_bp.route('/devices/<int:device_id>/test-anomaly', methods=['POST'])
@jwt_required()
def test_device_role_based_anomaly_detection(device_id):
    """Test role-based anomaly detection for a specific device"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('write'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        from database.models import Device
        device = Device.query.get_or_404(device_id)

        # Role-specific test scenarios
        role_test_scenarios = {
            'admin': [
                {
                    'name': 'Normal Administrative Monitoring',
                    'data': {
                        'data_size': 500, 'access_frequency': 30, 'response_time': 50, 'error_rate': 0.5,
                        'access_pattern_deviation': 1, 'privilege_escalation_attempts': 0,
                        'data_exfiltration_risk': 0.5, 'authentication_anomalies': 0
                    }
                },
                {
                    'name': 'Security Breach Simulation',
                    'data': {
                        'data_size': 10000, 'access_frequency': 200, 'response_time': 100, 'error_rate': 5,
                        'access_pattern_deviation': 25, 'privilege_escalation_attempts': 8,
                        'data_exfiltration_risk': 30, 'authentication_anomalies': 15
                    }
                },
                {
                    'name': 'System Compromise Test',
                    'data': {
                        'data_size': 50000, 'access_frequency': 500, 'response_time': 500, 'error_rate': 15,
                        'access_pattern_deviation': 40, 'privilege_escalation_attempts': 20,
                        'data_exfiltration_risk': 50, 'authentication_anomalies': 25
                    }
                }
            ],
            'doctor': [
                {
                    'name': 'Normal Patient Monitoring',
                    'data': {
                        'data_size': 800, 'access_frequency': 25, 'response_time': 30, 'error_rate': 1,
                        'patient_data_access': 40, 'critical_alert_frequency': 3,
                        'vital_signs_anomaly': 1, 'medication_dispense_rate': 8
                    }
                },
                {
                    'name': 'Patient Emergency Scenario',
                    'data': {
                        'data_size': 2000, 'access_frequency': 80, 'response_time': 20, 'error_rate': 2,
                        'patient_data_access': 120, 'critical_alert_frequency': 25,
                        'vital_signs_anomaly': 15, 'emergency_access_pattern': 20
                    }
                },
                {
                    'name': 'Medical Device Malfunction',
                    'data': {
                        'data_size': 100, 'access_frequency': 5, 'response_time': 800, 'error_rate': 25,
                        'patient_data_access': 200, 'critical_alert_frequency': 50,
                        'vital_signs_anomaly': 30, 'medication_dispense_rate': 100
                    }
                }
            ],
            'nurse': [
                {
                    'name': 'Routine Patient Care',
                    'data': {
                        'data_size': 300, 'access_frequency': 20, 'response_time': 40, 'error_rate': 0.8,
                        'patient_data_access': 30, 'critical_alert_frequency': 2,
                        'vital_signs_anomaly': 0.5, 'emergency_access_pattern': 2
                    }
                },
                {
                    'name': 'Multiple Patient Alerts',
                    'data': {
                        'data_size': 1500, 'access_frequency': 100, 'response_time': 60, 'error_rate': 3,
                        'patient_data_access': 150, 'critical_alert_frequency': 20,
                        'vital_signs_anomaly': 8, 'emergency_access_pattern': 15
                    }
                },
                {
                    'name': 'Night Shift Anomaly',
                    'data': {
                        'data_size': 2000, 'access_frequency': 80, 'response_time': 100, 'error_rate': 5,
                        'patient_data_access': 200, 'critical_alert_frequency': 30,
                        'emergency_access_pattern': 25, 'vital_signs_anomaly': 12
                    }
                }
            ],
            'technician': [
                {
                    'name': 'Normal Maintenance Check',
                    'data': {
                        'data_size': 400, 'access_frequency': 15, 'response_time': 25, 'error_rate': 0.5,
                        'system_performance': 90, 'network_latency': 20,
                        'device_health_score': 85, 'maintenance_pattern': 10
                    }
                },
                {
                    'name': 'System Performance Issues',
                    'data': {
                        'data_size': 200, 'access_frequency': 8, 'response_time': 300, 'error_rate': 8,
                        'system_performance': 45, 'network_latency': 800,
                        'device_health_score': 30, 'maintenance_pattern': 80
                    }
                },
                {
                    'name': 'Critical Hardware Failure',
                    'data': {
                        'data_size': 50, 'access_frequency': 2, 'response_time': 2000, 'error_rate': 35,
                        'system_performance': 15, 'network_latency': 2000,
                        'device_health_score': 10, 'firmware_consistency': 20
                    }
                }
            ]
        }

        test_scenarios = role_test_scenarios.get(user.role, role_test_scenarios['admin'])
        test_results = []

        for scenario in test_scenarios:
            device_data = {
                'device_id': device.device_id,
                'device_type': device.device_type,
                'device_name': device.device_name,
                'department': device.department,
                **scenario['data']
            }

            result = anomaly_detector.detect_anomaly_role_based(device_data, user.role)
            test_results.append({
                'scenario': scenario['name'],
                'input_data': scenario['data'],
                'result': result
            })

        current_app.logger.info(f"Role-based anomaly detection test completed for device {device.device_name} by {user.role} user {user.username}")

        return jsonify({
            'device_id': device_id,
            'device_name': device.device_name,
            'device_type': device.device_type,
            'user_role': user.role,
            'test_results': test_results,
            'test_timestamp': datetime.utcnow().isoformat(),
            'tested_by': user.username,
            'role_focus_areas': anomaly_detector.role_thresholds.get(user.role, {}).get('focus_areas', [])
        }), 200

    except Exception as e:
        current_app.logger.error(f"Role-based device anomaly test error: {str(e)}")
        return jsonify({'error': f'Anomaly test failed: {str(e)}'}), 500

@api_bp.route('/alerts/advanced', methods=['GET'])
@jwt_required()
def get_alerts_advanced():
    """Enhanced alert listing with role-based filtering and analytics"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        # Get query parameters
        severity = request.args.get('severity', '')
        status = request.args.get('status', '')
        alert_type = request.args.get('type', '')
        days = int(request.args.get('days', 7))
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))

        # Build query
        from database.models import Alert, Device
        query = Alert.query.join(Device)

        # Filter by date range
        start_date = datetime.utcnow() - timedelta(days=days)
        query = query.filter(Alert.created_at >= start_date)

        if severity:
            query = query.filter(Alert.severity == severity)

        if status:
            query = query.filter(Alert.status == status)

        if alert_type:
            query = query.filter(Alert.alert_type == alert_type)

        # Role-based filtering - users see different priority alerts
        if user.role == 'doctor':
            # Doctors see patient-safety related alerts primarily
            query = query.filter(
                (Alert.severity.in_(['critical', 'high'])) |
                (Alert.description.contains('patient')) |
                (Alert.description.contains('medical'))
            )
        elif user.role == 'nurse':
            # Nurses see immediate care alerts
            query = query.filter(
                (Alert.severity.in_(['critical', 'high', 'medium'])) |
                (Alert.description.contains('monitoring')) |
                (Alert.description.contains('vital'))
            )
        elif user.role == 'technician':
            # Technicians see technical and maintenance alerts
            query = query.filter(
                (Alert.description.contains('technical')) |
                (Alert.description.contains('system')) |
                (Alert.description.contains('maintenance'))
            )

        # Order by creation date (newest first)
        query = query.order_by(Alert.created_at.desc())

        # Paginate
        alerts = query.paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )

        # Enhanced alert data with role-specific information
        alert_data = []
        for alert in alerts.items:
            alert_dict = alert.to_dict()
            alert_dict['device'] = alert.device.to_dict() if alert.device else None

            # Add time since creation
            time_diff = datetime.utcnow() - alert.created_at
            alert_dict['time_since_creation'] = {
                'total_minutes': int(time_diff.total_seconds() / 60),
                'human_readable': format_time_ago(time_diff)
            }

            # Add role-specific priority
            alert_dict['role_priority'] = self._calculate_alert_priority_for_role(alert, user.role)

            alert_data.append(alert_dict)

        # Calculate role-specific analytics
        all_alerts_query = Alert.query.filter(Alert.created_at >= start_date)
        analytics = {
            'total_alerts': all_alerts_query.count(),
            'role_relevant_alerts': len(alert_data),
            'by_severity': {
                'critical': all_alerts_query.filter_by(severity='critical').count(),
                'high': all_alerts_query.filter_by(severity='high').count(),
                'medium': all_alerts_query.filter_by(severity='medium').count(),
                'low': all_alerts_query.filter_by(severity='low').count()
            },
            'by_status': {
                'open': all_alerts_query.filter_by(status='open').count(),
                'acknowledged': all_alerts_query.filter_by(status='acknowledged').count(),
                'resolved': all_alerts_query.filter_by(status='resolved').count()
            },
            'role_focus': anomaly_detector.role_thresholds.get(user.role, {}).get('focus_areas', [])
        }

        return jsonify({
            'alerts': alert_data,
            'pagination': {
                'total': alerts.total,
                'pages': alerts.pages,
                'current_page': page,
                'per_page': per_page,
                'has_next': alerts.has_next,
                'has_prev': alerts.has_prev
            },
            'analytics': analytics,
            'user_role': user.role,
            'filters_applied': {
                'severity': severity,
                'status': status,
                'type': alert_type,
                'days': days
            }
        }), 200

    except Exception as e:
        current_app.logger.error(f"Get advanced alerts error: {str(e)}")
        return jsonify({'error': 'Failed to retrieve alerts'}), 500

def _calculate_alert_priority_for_role(self, alert, user_role):
    """Calculate alert priority based on user role"""
    role_priorities = {
        'admin': {
            'critical': 'P0', 'high': 'P1', 'medium': 'P2', 'low': 'P3'
        },
        'doctor': {
            'critical': 'P0', 'high': 'P0', 'medium': 'P1', 'low': 'P2'
        },
        'nurse': {
            'critical': 'P0', 'high': 'P1', 'medium': 'P2', 'low': 'P3'
        },
        'technician': {
            'critical': 'P1', 'high': 'P2', 'medium': 'P3', 'low': 'P4'
        }
    }
    
    return role_priorities.get(user_role, {}).get(alert.severity, 'P3')

@api_bp.route('/dashboard/advanced-stats', methods=['GET'])
@jwt_required()
def get_advanced_dashboard_stats():
    """Enhanced dashboard statistics with role-based insights"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user.has_permission('read'):
            return jsonify({'error': 'Insufficient permissions'}), 403

        # Time periods for analysis
        now = datetime.utcnow()
        last_24h = now - timedelta(hours=24)
        last_7d = now - timedelta(days=7)

        # Device statistics
        from database.models import Device, Alert
        total_devices = Device.query.count()
        online_devices = Device.query.filter(
            Device.last_seen >= now - timedelta(minutes=5)
        ).count()

        # Role-specific alert statistics
        total_alerts = Alert.query.count()
        open_alerts = Alert.query.filter_by(status='open').count()
        alerts_24h = Alert.query.filter(Alert.created_at >= last_24h).count()
        anomaly_alerts_7d = Alert.query.filter(
            Alert.alert_type == 'anomaly',
            Alert.created_at >= last_7d
        ).count()

        # Role-specific model information
        user_role_models = [key for key in anomaly_detector.role_models.keys() if key.startswith(user.role)]
        role_model_info = anomaly_detector.get_role_model_info(user.role)

        # Role-specific insights
        role_insights = {
            'user_role': user.role,
            'role_models_available': len(user_role_models),
            'role_focus_areas': anomaly_detector.role_thresholds.get(user.role, {}).get('focus_areas', []),
            'role_sensitivity': anomaly_detector.role_thresholds.get(user.role, {}).get('sensitivity', 0.2),
            'role_specific_features': {
                'medical_monitoring': user.role in ['doctor', 'nurse'],
                'technical_analysis': user.role in ['technician', 'admin'],
                'security_focus': user.role == 'admin',
                'patient_care_focus': user.role in ['doctor', 'nurse']
            }
        }

        stats = {
            'devices': {
                'total': total_devices,
                'online': online_devices,
                'offline': total_devices - online_devices
            },
            'alerts': {
                'total': total_alerts,
                'open': open_alerts,
                'last_24h': alerts_24h,
                'anomaly_alerts_7d': anomaly_alerts_7d
            },
            'role_insights': role_insights,
            'anomaly_detection': {
                'role_models_trained': len(user_role_models),
                'system_health': 'operational',
                'last_model_update': datetime.utcnow().isoformat()
            },
            'timestamp': now.isoformat(),
            'hospital': user.hospital_name
        }

        return jsonify(stats), 200

    except Exception as e:
        current_app.logger.error(f"Advanced dashboard stats error: {str(e)}")
        return jsonify({'error': 'Failed to get dashboard statistics'}), 500


# Add these routes to your Project/app/api/auth_routes.py file

@api_bp.route('/doctor/patients', methods=['GET'])
@jwt_required()
def get_doctor_patients():
    """Get patient data for doctor dashboard - Enhanced with device correlations"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if user.role not in ['doctor', 'admin']:
            return jsonify({'error': 'Doctor access required'}), 403
        
        # Get devices and correlate with patient data
        from database.models import Device, Alert
        devices = Device.query.all()
        
        # Generate realistic patient data correlated with devices
        patients = []
        patient_names = [
            'Raj Kumar Sharma', 'Maya Devi Thapa', 'Suresh Bahadur Gurung',
            'Kamala Devi Poudel', 'Deepak Kumar Yadav', 'Sunita Kumari Shah',
            'Raman Singh Rana', 'Geeta Devi Shrestha', 'Mohan Lal Joshi',
            'Sita Kumari Tamang'
        ]
        
        conditions = [
            'Cardiac Monitoring', 'Hypertension', 'Diabetes Type 2',
            'Post-Operative Care', 'Respiratory Monitoring', 'Critical Care',
            'Pediatric Care', 'Emergency Care', 'ICU Monitoring', 'General Ward'
        ]
        
        for i, device in enumerate(devices):
            # Calculate patient status based on device anomalies
            recent_alerts = Alert.query.filter_by(device_id=device.id).filter(
                Alert.created_at >= datetime.utcnow() - timedelta(days=1)
            ).count()
            
            if recent_alerts > 3:
                status = 'critical'
            elif recent_alerts > 0:
                status = 'warning'
            else:
                status = 'stable'
            
            # Generate realistic vital signs
            base_hr = 75
            base_bp_sys = 120
            base_bp_dia = 80
            base_temp = 37.0
            base_o2 = 98
            
            # Adjust vitals based on status
            if status == 'critical':
                hr_variance = random.randint(-20, 40)
                bp_variance = random.randint(-20, 30)
                temp_variance = random.uniform(-1, 2)
                o2_variance = random.randint(-8, 0)
            elif status == 'warning':
                hr_variance = random.randint(-10, 20)
                bp_variance = random.randint(-10, 15)
                temp_variance = random.uniform(-0.5, 1)
                o2_variance = random.randint(-3, 0)
            else:
                hr_variance = random.randint(-5, 10)
                bp_variance = random.randint(-5, 10)
                temp_variance = random.uniform(-0.2, 0.5)
                o2_variance = random.randint(0, 2)
            
            patient = {
                'id': i + 1,
                'name': patient_names[i % len(patient_names)],
                'age': random.randint(25, 85),
                'gender': random.choice(['Male', 'Female']),
                'condition': conditions[i % len(conditions)],
                'room': device.room_number or f"Room {random.randint(100, 300)}",
                'status': status,
                'device_id': device.id,
                'device': {
                    'id': device.id,
                    'name': device.device_name,
                    'type': device.device_type,
                    'department': device.department,
                    'is_online': device.is_online(),
                    'last_seen': device.last_seen.isoformat() if device.last_seen else None
                },
                'vitals': {
                    'heart_rate': max(40, base_hr + hr_variance),
                    'blood_pressure': {
                        'systolic': max(80, base_bp_sys + bp_variance),
                        'diastolic': max(50, base_bp_dia + (bp_variance // 2))
                    },
                    'temperature': round(max(35.0, base_temp + temp_variance), 1),
                    'oxygen_saturation': max(85, base_o2 + o2_variance),
                    'last_updated': datetime.utcnow().isoformat()
                },
                'anomalies': {
                    'recent_count': recent_alerts,
                    'last_24h': recent_alerts,
                    'severity_breakdown': {
                        'critical': Alert.query.filter_by(device_id=device.id, severity='critical').filter(
                            Alert.created_at >= datetime.utcnow() - timedelta(days=1)
                        ).count(),
                        'high': Alert.query.filter_by(device_id=device.id, severity='high').filter(
                            Alert.created_at >= datetime.utcnow() - timedelta(days=1)
                        ).count()
                    }
                },
                'medical_notes': generate_medical_notes(status, conditions[i % len(conditions)]),
                'last_assessment': (datetime.utcnow() - timedelta(
                    minutes=random.randint(15, 480)
                )).isoformat()
            }
            
            patients.append(patient)
        
        # Sort by criticality
        patients.sort(key=lambda x: {'critical': 0, 'warning': 1, 'stable': 2}[x['status']])
        
        return jsonify({
            'patients': patients,
            'summary': {
                'total': len(patients),
                'critical': len([p for p in patients if p['status'] == 'critical']),
                'warning': len([p for p in patients if p['status'] == 'warning']),
                'stable': len([p for p in patients if p['status'] == 'stable'])
            },
            'generated_at': datetime.utcnow().isoformat(),
            'doctor': user.username
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Doctor patients error: {str(e)}")
        return jsonify({'error': 'Failed to load patient data'}), 500

@api_bp.route('/doctor/realtime-anomalies', methods=['GET'])
@jwt_required()
def get_realtime_anomalies():
    """Get real-time anomaly data for doctor dashboard"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if user.role not in ['doctor', 'admin']:
            return jsonify({'error': 'Doctor access required'}), 403
        
        # Generate real-time anomaly data points
        current_time = datetime.utcnow()
        anomaly_data = []
        
        # Generate last 20 data points (5-second intervals)
        for i in range(20):
            timestamp = current_time - timedelta(seconds=(19-i) * 5)
            
            # Simulate realistic anomaly scores with medical context
            base_score = 0.1  # Normal baseline
            
            # Add time-based variations (higher activity during day shift)
            hour = timestamp.hour
            if 6 <= hour <= 22:  # Day shift
                time_factor = 1.2
            else:  # Night shift
                time_factor = 0.7
            
            # Add random medical events
            if random.random() < 0.15:  # 15% chance of elevated activity
                event_factor = random.uniform(1.5, 3.0)
            else:
                event_factor = 1.0
            
            anomaly_score = min(1.0, base_score * time_factor * event_factor + random.uniform(0, 0.2))
            
            anomaly_data.append({
                'timestamp': timestamp.isoformat(),
                'time_label': timestamp.strftime('%H:%M:%S'),
                'anomaly_score': round(anomaly_score, 3),
                'threshold': 0.5,
                'patient_count_affected': random.randint(0, 3) if anomaly_score > 0.3 else 0,
                'device_alerts': random.randint(0, 2) if anomaly_score > 0.4 else 0
            })
        
        # Recent critical events
        critical_events = []
        if any(point['anomaly_score'] > 0.5 for point in anomaly_data[-5:]):
            critical_events.append({
                'timestamp': current_time.isoformat(),
                'message': 'High anomaly score detected in ICU monitoring',
                'severity': 'high',
                'affected_patients': random.randint(1, 3),
                'recommended_action': 'Immediate patient assessment recommended'
            })
        
        return jsonify({
            'anomaly_data': anomaly_data,
            'critical_events': critical_events,
            'monitoring_status': 'active',
            'last_updated': current_time.isoformat(),
            'thresholds': {
                'warning': 0.3,
                'critical': 0.5,
                'emergency': 0.8
            }
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Real-time anomalies error: {str(e)}")
        return jsonify({'error': 'Failed to get real-time anomaly data'}), 500

@api_bp.route('/doctor/patient/<int:patient_id>/emergency', methods=['POST'])
@jwt_required()
def activate_patient_emergency(patient_id):
    """Activate emergency protocol for a patient"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if user.role not in ['doctor', 'admin']:
            return jsonify({'error': 'Doctor access required'}), 403
        
        data = request.get_json() or {}
        emergency_type = data.get('emergency_type', 'general')
        notes = data.get('notes', '')
        
        # Log emergency activation
        current_app.logger.warning(f"Emergency protocol activated by Dr. {user.username} for patient {patient_id}")
        
        # In a real system, this would:
        # 1. Alert medical team
        # 2. Prepare emergency equipment
        # 3. Update patient status in EMR
        # 4. Notify family
        # 5. Document emergency response
        
        emergency_response = {
            'emergency_id': f"EMRG_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}",
            'patient_id': patient_id,
            'activated_by': user.username,
            'activation_time': datetime.utcnow().isoformat(),
            'emergency_type': emergency_type,
            'notes': notes,
            'actions_taken': [
                'Medical team alerted',
                'Emergency equipment prepared',
                'Patient monitoring increased to real-time',
                'Family notification initiated',
                'Emergency response documented'
            ],
            'response_team': [
                'Dr. Emergency Physician',
                'ICU Nurse Team',
                'Respiratory Therapist',
                'Medical Equipment Technician'
            ],
            'estimated_response_time': '2-3 minutes',
            'priority_level': 'CRITICAL'
        }
        
        return jsonify({
            'message': 'Emergency protocol activated successfully',
            'emergency_response': emergency_response
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Emergency activation error: {str(e)}")
        return jsonify({'error': 'Failed to activate emergency protocol'}), 500

@api_bp.route('/doctor/vital-signs', methods=['GET'])
@jwt_required()
def get_vital_signs_summary():
    """Get vital signs summary for all patients"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if user.role not in ['doctor', 'admin']:
            return jsonify({'error': 'Doctor access required'}), 403
        
        # Generate vital signs summary
        from database.models import Device
        devices = Device.query.all()
        
        vital_summary = {
            'critical_patients': random.randint(1, 3),
            'high_priority': random.randint(3, 8),
            'stable_patients': len(devices) - random.randint(4, 11),
            'under_monitoring': random.randint(8, 15),
            'alerts': {
                'heart_rate_abnormal': random.randint(0, 2),
                'blood_pressure_critical': random.randint(0, 1),
                'temperature_fever': random.randint(0, 3),
                'oxygen_saturation_low': random.randint(0, 2)
            },
            'trends': {
                'improving': random.randint(5, 10),
                'stable': random.randint(10, 15),
                'deteriorating': random.randint(0, 3)
            },
            'last_updated': datetime.utcnow().isoformat()
        }
        
        return jsonify(vital_summary), 200
        
    except Exception as e:
        current_app.logger.error(f"Vital signs summary error: {str(e)}")
        return jsonify({'error': 'Failed to get vital signs summary'}), 500

def generate_medical_notes(status, condition):
    """Generate realistic medical notes based on patient status"""
    notes_templates = {
        'critical': [
            f"Patient requires immediate attention due to {condition} complications.",
            "Vital signs showing concerning trends. Continuous monitoring required.",
            "Medical intervention may be necessary. Consulting specialist.",
            "Patient condition has deteriorated. Emergency protocols considered."
        ],
        'warning': [
            f"Patient with {condition} showing mild irregularities in monitoring.",
            "Vital signs slightly elevated. Increasing monitoring frequency.",
            "Some concerning patterns noted. Will continue observation.",
            "Patient condition stable but requires close monitoring."
        ],
        'stable': [
            f"Patient with {condition} responding well to treatment.",
            "All vital signs within normal ranges. Continue current care plan.",
            "Patient condition stable. Routine monitoring continues.",
            "Good response to treatment. No immediate concerns noted."
        ]
    }
    
    return random.choice(notes_templates.get(status, notes_templates['stable']))

@api_bp.route('/devices/update-status', methods=['POST'])
@jwt_required()
def update_device_status():
    """Update device last_seen to show as online"""
    try:
        # Update all devices to show as recently seen (for demo purposes)
        devices = Device.query.all()
        for device in devices:
            device.last_seen = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'message': 'Device status updated',
            'updated_devices': len(devices)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Patient trends and analytics
@api_bp.route('/doctor/patient-trends', methods=['GET'])
@jwt_required()
def get_patient_trends():
    """Get patient health trends for analytics charts"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if user.role not in ['doctor', 'admin']:
            return jsonify({'error': 'Doctor access required'}), 403
        
        # Generate weekly trend data
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        
        trends = {
            'critical_patients': [2, 1, 3, 2, 1, 2, 1],
            'stable_patients': [15, 18, 16, 19, 17, 20, 18],
            'device_alerts': [5, 3, 7, 4, 2, 6, 3],
            'emergency_calls': [1, 0, 2, 1, 0, 1, 0],
            'patient_satisfaction': [4.2, 4.5, 4.1, 4.6, 4.4, 4.7, 4.3]
        }
        
        return jsonify({
            'days': days,
            'trends': trends,
            'period': 'weekly',
            'generated_at': datetime.utcnow().isoformat()
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Patient trends error: {str(e)}")
        return jsonify({'error': 'Failed to get patient trends'}), 500

# Helper Functions

def format_time_ago(time_diff):
    """Format time difference in human-readable format"""
    total_seconds = int(time_diff.total_seconds())
    if total_seconds < 60:
        return f"{total_seconds} seconds ago"
    elif total_seconds < 3600:
        minutes = total_seconds // 60
        return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
    elif total_seconds < 86400:
        hours = total_seconds // 3600
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    else:
        days = total_seconds // 86400
        return f"{days} day{'s' if days != 1 else ''} ago"

# Legacy compatibility endpoints
@api_bp.route('/devices', methods=['GET'])
@jwt_required()
def get_devices():
    """Legacy devices endpoint - redirects to advanced"""
    return get_devices_advanced()

@api_bp.route('/dashboard/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """Legacy dashboard stats - redirects to advanced"""
    return get_advanced_dashboard_stats()

# JWT error handlers
@api_bp.errorhandler(401)
def handle_unauthorized(e):
    return jsonify({'error': 'Unauthorized access'}), 401

@api_bp.errorhandler(422)
def handle_unprocessable_entity(e):
    return jsonify({'error': 'Invalid token'}), 422 # Project/app/api/auth_routes.py - Enhanced with role-based anomaly detection

