"""
Database Models for Healthcare IoT Anomaly Detection System
Step 6: Basic Database Models
"""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from app import db

class User(db.Model):
    """User model for authentication and authorization"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # User information
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    role = db.Column(db.String(20), nullable=False, default='user')  # admin, doctor, nurse, technician, user
    hospital_name = db.Column(db.String(200))
    department = db.Column(db.String(100))
    
    # Account status
    is_active = db.Column(db.Boolean, default=True)
    last_login = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def set_password(self, password):
        """Set password hash"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def has_permission(self, permission):
        """Check if user has specific permission"""
        role_permissions = {
            'admin': ['read', 'write', 'delete', 'manage_users'],
            'doctor': ['read', 'write'],
            'nurse': ['read', 'write'],
            'technician': ['read', 'manage_devices'],
            'user': ['read']
        }
        return permission in role_permissions.get(self.role, [])
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'hospital_name': self.hospital_name,
            'department': self.department,
            'is_active': self.is_active,
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'created_at': self.created_at.isoformat()
        }
    
    def __repr__(self):
        return f'<User {self.username}>'

class Device(db.Model):
    """IoT Device model"""
    __tablename__ = 'devices'
    
    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.String(100), unique=True, nullable=False)
    device_name = db.Column(db.String(200), nullable=False)
    device_type = db.Column(db.String(100), nullable=False)
    
    # Location information
    hospital_name = db.Column(db.String(200))
    department = db.Column(db.String(100))
    room_number = db.Column(db.String(50))
    
    # Device status
    status = db.Column(db.String(20), default='active')  # active, offline, maintenance
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Network information
    ip_address = db.Column(db.String(45))  # IPv6 support
    mac_address = db.Column(db.String(17))
    
    # Device metadata
    manufacturer = db.Column(db.String(100))
    model = db.Column(db.String(100))
    firmware_version = db.Column(db.String(50))
    
    # Timestamps
    registered_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def is_online(self):
        """Check if device is online (seen within last 5 minutes)"""
        if not self.last_seen:
            return False
        return (datetime.utcnow() - self.last_seen).total_seconds() < 300


    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'device_id': self.device_id,
            'device_name': self.device_name,
            'device_type': self.device_type,
            'hospital_name': self.hospital_name,
            'department': self.department,
            'room_number': self.room_number,
            'status': self.status,
            'is_online': self.is_online(),
            'last_seen': self.last_seen.isoformat() if self.last_seen else None,
            'ip_address': self.ip_address,
            'manufacturer': self.manufacturer,
            'model': self.model,
            'registered_at': self.registered_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Device {self.device_name}>'

class Alert(db.Model):
    """Security alerts and anomalies"""
    __tablename__ = 'alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=False)
    
    # Alert information
    alert_type = db.Column(db.String(50), nullable=False)  # anomaly, security, device_error
    severity = db.Column(db.String(20), nullable=False)    # low, medium, high, critical
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Alert status
    status = db.Column(db.String(20), default='open')  # open, resolved, false_positive
    assigned_to = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = db.Column(db.DateTime)
    
    # Relationships
    device = db.relationship('Device', backref='alerts')
    assigned_user = db.relationship('User', backref='assigned_alerts')
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'device_id': self.device_id,
            'alert_type': self.alert_type,
            'severity': self.severity,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'assigned_to': self.assigned_to,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None
        }
    
    def __repr__(self):
        return f'<Alert {self.title}>'