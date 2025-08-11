# app/models/anomaly_detector.py - Enhanced version with role-based detection

"""
Enhanced Anomaly Detection System for Healthcare IoT
Role-based anomaly detection with specialized algorithms for each user type
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from datetime import datetime, timedelta
import joblib
import os
import logging
import json
from typing import Dict, List, Tuple, Any

class EnhancedHealthcareIoTAnomalyDetector:
    """
    Enhanced anomaly detection system with role-based detection capabilities
    Specialized detection algorithms for different healthcare user roles
    """

    def __init__(self, model_path: str = 'data/models/'):
        """Initialize the enhanced anomaly detector"""
        self.model_path = model_path
        self.models = {}  # Store models for different device types
        self.scalers = {}  # Store scalers for different device types
        self.role_models = {}  # Store role-specific models
        
        # Enhanced feature columns for different aspects
        self.base_features = [
            'data_size', 'access_hour', 'access_frequency', 'response_time', 
            'error_rate', 'data_pattern_score', 'network_usage'
        ]
        
        self.medical_features = [
            'patient_data_access', 'critical_alert_frequency', 'medication_dispense_rate',
            'vital_signs_anomaly', 'emergency_access_pattern'
        ]
        
        self.technical_features = [
            'system_performance', 'network_latency', 'device_health_score',
            'maintenance_pattern', 'firmware_consistency'
        ]
        
        self.security_features = [
            'access_pattern_deviation', 'privilege_escalation_attempts', 
            'data_exfiltration_risk', 'authentication_anomalies'
        ]

        self.device_profiles = {}
        self.role_thresholds = {}
        self.logger = logging.getLogger(__name__)

        # Ensure model directory exists
        os.makedirs(model_path, exist_ok=True)
        
        # Initialize role-specific thresholds
        self._initialize_role_thresholds()
        
        # Load existing models
        self._load_existing_models()

    def _initialize_role_thresholds(self):
        """Initialize role-specific anomaly detection thresholds"""
        self.role_thresholds = {
            'admin': {
                'security_weight': 0.4,
                'technical_weight': 0.3,
                'medical_weight': 0.3,
                'sensitivity': 0.15,  # High sensitivity for admins
                'critical_threshold': -0.3,
                'high_threshold': -0.5,
                'focus_areas': ['security', 'system_wide', 'access_patterns']
            },
            'doctor': {
                'security_weight': 0.2,
                'technical_weight': 0.2,
                'medical_weight': 0.6,
                'sensitivity': 0.25,  # Medium-high sensitivity for patient safety
                'critical_threshold': -0.4,
                'high_threshold': -0.6,
                'focus_areas': ['patient_safety', 'medical_devices', 'critical_alerts']
            },
            'nurse': {
                'security_weight': 0.15,
                'technical_weight': 0.25,
                'medical_weight': 0.6,
                'sensitivity': 0.3,  # Focus on immediate patient care
                'critical_threshold': -0.45,
                'high_threshold': -0.65,
                'focus_areas': ['patient_monitoring', 'device_status', 'immediate_alerts']
            },
            'technician': {
                'security_weight': 0.25,
                'technical_weight': 0.6,
                'medical_weight': 0.15,
                'sensitivity': 0.2,  # Focus on technical issues
                'critical_threshold': -0.35,
                'high_threshold': -0.55,
                'focus_areas': ['device_performance', 'system_maintenance', 'technical_failures']
            }
        }

    def _load_existing_models(self):
        """Load pre-trained models from disk"""
        try:
            model_files = [f for f in os.listdir(self.model_path) if f.endswith('.joblib')]
            for model_file in model_files:
                if '_role_' in model_file:
                    # Role-specific model
                    parts = model_file.replace('.joblib', '').split('_')
                    role = parts[parts.index('role') + 1]
                    device_type = '_'.join(parts[:parts.index('role')])
                    key = f"{role}_{device_type}"
                    self.role_models[key] = joblib.load(os.path.join(self.model_path, model_file))
                else:
                    # Standard device model
                    device_type = model_file.replace('_model.joblib', '')
                    model_path = os.path.join(self.model_path, model_file)
                    scaler_path = os.path.join(self.model_path, f'{device_type}_scaler.joblib')
                    
                    if os.path.exists(scaler_path):
                        self.models[device_type] = joblib.load(model_path)
                        self.scalers[device_type] = joblib.load(scaler_path)
                        self.logger.info(f"Loaded model for {device_type}")
        except Exception as e:
            self.logger.warning(f"Could not load existing models: {e}")

    def generate_enhanced_training_data(self, device_type: str, user_role: str, 
                                      num_samples: int = 2000) -> pd.DataFrame:
        """
        Generate enhanced training data with role-specific features
        """
        np.random.seed(42)
        
        # Enhanced device patterns with role-specific considerations
        device_patterns = {
            'ECG Monitor': {
                'base': {'data_size': (800, 1200, 50), 'access_frequency': (60, 90, 10), 
                        'response_time': (20, 100, 15), 'error_rate': (0, 2, 0.5)},
                'medical': {'patient_data_access': (40, 80, 10), 'critical_alert_frequency': (2, 8, 2),
                           'vital_signs_anomaly': (0, 3, 1)},
                'technical': {'system_performance': (85, 98, 5), 'network_latency': (10, 50, 8)},
                'security': {'access_pattern_deviation': (0, 2, 0.5), 'authentication_anomalies': (0, 1, 0.2)}
            },
            'Blood Pressure Monitor': {
                'base': {'data_size': (200, 500, 30), 'access_frequency': (4, 12, 2), 
                        'response_time': (30, 80, 10), 'error_rate': (0, 1.5, 0.3)},
                'medical': {'patient_data_access': (8, 24, 4), 'critical_alert_frequency': (0, 3, 1),
                           'vital_signs_anomaly': (0, 2, 0.5)},
                'technical': {'system_performance': (80, 95, 6), 'network_latency': (15, 60, 10)},
                'security': {'access_pattern_deviation': (0, 1.5, 0.3), 'authentication_anomalies': (0, 0.8, 0.15)}
            },
            'Insulin Pump': {
                'base': {'data_size': (150, 400, 25), 'access_frequency': (24, 48, 6), 
                        'response_time': (15, 60, 8), 'error_rate': (0, 1, 0.2)},
                'medical': {'patient_data_access': (20, 48, 6), 'medication_dispense_rate': (4, 12, 2),
                           'critical_alert_frequency': (1, 5, 1)},
                'technical': {'system_performance': (90, 99, 3), 'device_health_score': (85, 98, 4)},
                'security': {'access_pattern_deviation': (0, 1, 0.2), 'data_exfiltration_risk': (0, 0.5, 0.1)}
            },
            'Pulse Oximeter': {
                'base': {'data_size': (100, 300, 20), 'access_frequency': (30, 60, 8), 
                        'response_time': (10, 40, 5), 'error_rate': (0, 1.2, 0.25)},
                'medical': {'patient_data_access': (15, 40, 6), 'vital_signs_anomaly': (0, 2, 0.5)},
                'technical': {'system_performance': (82, 96, 5), 'network_latency': (8, 35, 6)},
                'security': {'access_pattern_deviation': (0, 1.2, 0.25), 'authentication_anomalies': (0, 0.6, 0.12)}
            },
            'Thermometer': {
                'base': {'data_size': (50, 150, 15), 'access_frequency': (8, 24, 4), 
                        'response_time': (5, 30, 3), 'error_rate': (0, 0.8, 0.15)},
                'medical': {'patient_data_access': (4, 16, 3), 'vital_signs_anomaly': (0, 1, 0.2)},
                'technical': {'system_performance': (75, 92, 6), 'device_health_score': (70, 90, 8)},
                'security': {'access_pattern_deviation': (0, 0.8, 0.15), 'authentication_anomalies': (0, 0.4, 0.08)}
            }
        }

        pattern = device_patterns.get(device_type, device_patterns['ECG Monitor'])
        role_config = self.role_thresholds[user_role]
        
        # Generate samples with role-specific focus
        normal_samples = int(num_samples * 0.92)  # 92% normal data
        anomaly_samples = num_samples - normal_samples  # 8% anomalies

        all_data = []

        # Generate normal data
        for _ in range(normal_samples):
            sample = self._generate_normal_sample(pattern, role_config, device_type, user_role)
            sample.append(0)  # Normal label
            all_data.append(sample)

        # Generate anomalous data with role-specific anomaly types
        for _ in range(anomaly_samples):
            sample = self._generate_anomaly_sample(pattern, role_config, device_type, user_role)
            sample.append(1)  # Anomaly label
            all_data.append(sample)

        # Create enhanced feature columns
        all_features = (self.base_features + self.medical_features + 
                       self.technical_features + self.security_features + ['label'])
        
        np.random.shuffle(all_data)
        df = pd.DataFrame(all_data, columns=all_features)
        
        return df

    def _generate_normal_sample(self, pattern: Dict, role_config: Dict, 
                               device_type: str, user_role: str) -> List[float]:
        """Generate a normal behavior sample with role-specific characteristics"""
        hour = np.random.randint(0, 24)
        
        # Time-based activity multiplier
        if 6 <= hour <= 22:  # Day shift
            activity_multiplier = np.random.uniform(0.8, 1.2)
        else:  # Night shift
            activity_multiplier = np.random.uniform(0.3, 0.7)

        # Base features
        base_data = []
        for feature in self.base_features:
            if feature == 'access_hour':
                base_data.append(hour)
            elif feature in pattern['base']:
                mean, _, std = pattern['base'][feature]
                value = max(0, np.random.normal(mean * activity_multiplier, std))
                base_data.append(value)
            else:
                # Calculate derived features
                if feature == 'data_pattern_score':
                    base_data.append(self._calculate_data_pattern_score(
                        base_data[0] if base_data else 100, 
                        base_data[2] if len(base_data) > 2 else 10, 
                        hour, device_type))
                elif feature == 'network_usage':
                    data_size = base_data[0] if base_data else 100
                    access_freq = base_data[2] if len(base_data) > 2 else 10
                    base_data.append((data_size * access_freq) / 3600)

        # Medical features
        medical_data = []
        for feature in self.medical_features:
            if feature in pattern.get('medical', {}):
                mean, _, std = pattern['medical'][feature]
                value = max(0, np.random.normal(mean * activity_multiplier, std))
            else:
                # Default values for missing medical features
                value = np.random.uniform(0, 5) * activity_multiplier
            medical_data.append(value)

        # Technical features
        technical_data = []
        for feature in self.technical_features:
            if feature in pattern.get('technical', {}):
                mean, _, std = pattern['technical'][feature]
                value = max(0, np.random.normal(mean, std))
            else:
                # Default technical performance values
                if 'performance' in feature or 'health' in feature:
                    value = np.random.uniform(80, 95)
                else:
                    value = np.random.uniform(10, 50)
            technical_data.append(value)

        # Security features
        security_data = []
        for feature in self.security_features:
            if feature in pattern.get('security', {}):
                mean, _, std = pattern['security'][feature]
                value = max(0, np.random.normal(mean, std))
            else:
                # Default low-risk security values
                value = np.random.uniform(0, 1)
            security_data.append(value)

        return base_data + medical_data + technical_data + security_data

    def _generate_anomaly_sample(self, pattern: Dict, role_config: Dict, 
                                device_type: str, user_role: str) -> List[float]:
        """Generate anomalous data with role-specific anomaly types"""
        
        # Role-specific anomaly types
        anomaly_types = {
            'admin': ['security_breach', 'system_compromise', 'privilege_escalation', 'data_exfiltration'],
            'doctor': ['patient_safety_risk', 'critical_device_failure', 'medication_error', 'vital_sign_anomaly'],
            'nurse': ['patient_monitoring_failure', 'device_malfunction', 'alert_system_failure'],
            'technician': ['system_failure', 'network_issues', 'device_performance_degradation', 'maintenance_required']
        }
        
        anomaly_type = np.random.choice(anomaly_types.get(user_role, anomaly_types['admin']))
        hour = np.random.randint(0, 24)
        
        # Generate base anomalous features
        base_data = self._generate_base_anomaly_features(anomaly_type, pattern, hour, device_type)
        
        # Generate role-specific anomalous features
        medical_data = self._generate_medical_anomaly_features(anomaly_type, pattern, user_role)
        technical_data = self._generate_technical_anomaly_features(anomaly_type, pattern, user_role)
        security_data = self._generate_security_anomaly_features(anomaly_type, pattern, user_role)
        
        return base_data + medical_data + technical_data + security_data

    def _generate_base_anomaly_features(self, anomaly_type: str, pattern: Dict, 
                                       hour: int, device_type: str) -> List[float]:
        """Generate base anomalous features"""
        if 'security' in anomaly_type or 'breach' in anomaly_type:
            # Security-related anomalies
            data_size = np.random.uniform(5000, 50000)
            access_frequency = np.random.uniform(100, 500)
            response_time = np.random.uniform(100, 1000)
            error_rate = np.random.uniform(5, 20)
        elif 'failure' in anomaly_type or 'malfunction' in anomaly_type:
            # Device failure anomalies
            data_size = np.random.uniform(10, 200)
            access_frequency = np.random.uniform(1, 5)
            response_time = np.random.uniform(500, 2000)
            error_rate = np.random.uniform(10, 50)
        elif 'performance' in anomaly_type:
            # Performance degradation
            data_size = np.random.uniform(100, 1000)
            access_frequency = np.random.uniform(5, 50)
            response_time = np.random.uniform(200, 800)
            error_rate = np.random.uniform(3, 15)
        else:
            # General anomaly
            data_size = np.random.uniform(1000, 10000)
            access_frequency = np.random.uniform(50, 200)
            response_time = np.random.uniform(50, 500)
            error_rate = np.random.uniform(2, 10)

        data_pattern_score = self._calculate_data_pattern_score(data_size, access_frequency, hour, device_type)
        network_usage = (data_size * access_frequency) / 3600

        return [data_size, hour, access_frequency, response_time, error_rate, 
                data_pattern_score, network_usage]

    def _generate_medical_anomaly_features(self, anomaly_type: str, pattern: Dict, user_role: str) -> List[float]:
        """Generate medical anomalous features"""
        medical_data = []
        
        if 'patient_safety' in anomaly_type or 'vital_sign' in anomaly_type:
            # High-risk medical anomalies
            medical_data = [
                np.random.uniform(100, 300),  # patient_data_access
                np.random.uniform(15, 50),    # critical_alert_frequency
                np.random.uniform(20, 100),   # medication_dispense_rate
                np.random.uniform(10, 30),    # vital_signs_anomaly
                np.random.uniform(5, 20)      # emergency_access_pattern
            ]
        elif 'medication' in anomaly_type:
            # Medication-related anomalies
            medical_data = [
                np.random.uniform(50, 150),   # patient_data_access
                np.random.uniform(8, 25),     # critical_alert_frequency
                np.random.uniform(50, 200),   # medication_dispense_rate - ANOMALOUS
                np.random.uniform(3, 10),     # vital_signs_anomaly
                np.random.uniform(2, 8)       # emergency_access_pattern
            ]
        else:
            # Default medical anomalies
            medical_data = [
                np.random.uniform(80, 200),   # patient_data_access
                np.random.uniform(10, 30),    # critical_alert_frequency
                np.random.uniform(15, 60),    # medication_dispense_rate
                np.random.uniform(5, 15),     # vital_signs_anomaly
                np.random.uniform(3, 12)      # emergency_access_pattern
            ]
        
        return medical_data

    def _generate_technical_anomaly_features(self, anomaly_type: str, pattern: Dict, user_role: str) -> List[float]:
        """Generate technical anomalous features"""
        if 'system_failure' in anomaly_type or 'performance' in anomaly_type:
            # System/performance issues
            return [
                np.random.uniform(20, 60),    # system_performance - LOW
                np.random.uniform(200, 1000), # network_latency - HIGH
                np.random.uniform(10, 50),    # device_health_score - LOW
                np.random.uniform(80, 100),   # maintenance_pattern - HIGH
                np.random.uniform(20, 70)     # firmware_consistency - LOW
            ]
        elif 'network' in anomaly_type:
            # Network-related issues
            return [
                np.random.uniform(60, 85),    # system_performance
                np.random.uniform(500, 2000), # network_latency - VERY HIGH
                np.random.uniform(70, 90),    # device_health_score
                np.random.uniform(10, 40),    # maintenance_pattern
                np.random.uniform(50, 80)     # firmware_consistency
            ]
        else:
            # General technical anomalies
            return [
                np.random.uniform(40, 70),    # system_performance
                np.random.uniform(100, 400),  # network_latency
                np.random.uniform(30, 70),    # device_health_score
                np.random.uniform(60, 90),    # maintenance_pattern
                np.random.uniform(40, 75)     # firmware_consistency
            ]

    def _generate_security_anomaly_features(self, anomaly_type: str, pattern: Dict, user_role: str) -> List[float]:
        """Generate security anomalous features"""
        if 'security_breach' in anomaly_type or 'privilege_escalation' in anomaly_type:
            # High-security risk anomalies
            return [
                np.random.uniform(15, 50),    # access_pattern_deviation - HIGH
                np.random.uniform(5, 25),     # privilege_escalation_attempts - HIGH
                np.random.uniform(8, 30),     # data_exfiltration_risk - HIGH
                np.random.uniform(10, 40)     # authentication_anomalies - HIGH
            ]
        elif 'data_exfiltration' in anomaly_type:
            # Data theft related
            return [
                np.random.uniform(8, 20),     # access_pattern_deviation
                np.random.uniform(2, 8),      # privilege_escalation_attempts
                np.random.uniform(20, 60),    # data_exfiltration_risk - VERY HIGH
                np.random.uniform(5, 15)      # authentication_anomalies
            ]
        else:
            # General security anomalies
            return [
                np.random.uniform(5, 15),     # access_pattern_deviation
                np.random.uniform(1, 5),      # privilege_escalation_attempts
                np.random.uniform(3, 12),     # data_exfiltration_risk
                np.random.uniform(2, 8)       # authentication_anomalies
            ]

    def train_role_specific_model(self, device_type: str, user_role: str) -> Dict[str, Any]:
        """Train a role-specific anomaly detection model"""
        self.logger.info(f"Training role-specific model for {user_role} - {device_type}")
        
        # Generate role-specific training data
        training_data = self.generate_enhanced_training_data(device_type, user_role, 3000)
        
        # Prepare features
        feature_columns = (self.base_features + self.medical_features + 
                          self.technical_features + self.security_features)
        X = training_data[feature_columns]
        y = training_data['label']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Use different algorithms based on role requirements
        role_config = self.role_thresholds[user_role]
        
        if user_role == 'admin':
            # Random Forest for comprehensive pattern detection
            model = RandomForestClassifier(
                n_estimators=200, max_depth=15, min_samples_split=5,
                min_samples_leaf=2, random_state=42, n_jobs=-1
            )
            model.fit(X_train_scaled, y_train)
        else:
            # Isolation Forest for other roles with role-specific contamination
            contamination = role_config['sensitivity']
            model = IsolationForest(
                contamination=contamination, random_state=42,
                n_estimators=150, max_samples='auto', max_features=1.0,
                bootstrap=False, n_jobs=-1
            )
            # Fit on normal data only
            normal_data = X_train_scaled[y_train == 0]
            model.fit(normal_data)
        
        # Evaluate model
        if user_role == 'admin':
            test_predictions = model.predict(X_test_scaled)
            test_accuracy = np.mean(test_predictions == y_test)
        else:
            test_predictions = model.predict(X_test_scaled)
            test_pred_binary = np.where(test_predictions == -1, 1, 0)
            test_accuracy = np.mean(test_pred_binary == y_test)
        
        # Store model and scaler
        model_key = f"{user_role}_{device_type}"
        self.role_models[model_key] = {
            'model': model,
            'scaler': scaler,
            'role': user_role,
            'device_type': device_type,
            'feature_columns': feature_columns
        }
        
        # Save to disk
        model_file = os.path.join(self.model_path, f'{device_type}_role_{user_role}_model.joblib')
        joblib.dump(self.role_models[model_key], model_file)
        
        training_results = {
            'device_type': device_type,
            'user_role': user_role,
            'test_accuracy': test_accuracy,
            'model_type': 'RandomForest' if user_role == 'admin' else 'IsolationForest',
            'training_samples': len(X_train),
            'test_samples': len(X_test),
            'role_sensitivity': role_config['sensitivity'],
            'model_saved': model_file,
            'training_completed': datetime.utcnow().isoformat()
        }
        
        self.logger.info(f"Role-specific model training completed for {user_role} - {device_type}. Accuracy: {test_accuracy:.3f}")
        
        return training_results

    def detect_anomaly_role_based(self, device_data: Dict[str, Any], user_role: str) -> Dict[str, Any]:
        """
        Enhanced role-based anomaly detection
        """
        device_type = device_data.get('device_type', 'ECG Monitor')
        model_key = f"{user_role}_{device_type}"
        
        # Check if we have a role-specific model
        if model_key not in self.role_models:
            self.logger.warning(f"No role-specific model for {user_role} - {device_type}, training new model...")
            self.train_role_specific_model(device_type, user_role)
        
        try:
            # Extract enhanced features
            features = self._extract_enhanced_features(device_data, user_role)
            
            # Get role-specific model
            model_data = self.role_models[model_key]
            model = model_data['model']
            scaler = model_data['scaler']
            
            # Scale features
            features_scaled = scaler.transform([features])
            
            # Get prediction
            if user_role == 'admin':
                # RandomForest gives probability scores
                prediction = model.predict(features_scaled)[0]
                prediction_proba = model.predict_proba(features_scaled)[0]
                anomaly_score = prediction_proba[1] if len(prediction_proba) > 1 else 0.5
                is_anomaly = prediction == 1
            else:
                # Isolation Forest
                prediction = model.predict(features_scaled)[0]
                anomaly_score = model.decision_function(features_scaled)[0]
                is_anomaly = prediction == -1
            
            # Role-specific severity calculation
            severity = self._calculate_role_specific_severity(anomaly_score, user_role, device_type, features)
            
            # Enhanced analysis with role-specific insights
            analysis = self._analyze_role_specific_anomaly(features, device_type, user_role, is_anomaly)
            
            # Generate role-specific recommendations
            recommendations = self._get_role_specific_recommendations(is_anomaly, severity, analysis, user_role)
            
            result = {
                'device_id': device_data.get('device_id', 'unknown'),
                'device_type': device_type,
                'user_role': user_role,
                'timestamp': datetime.utcnow().isoformat(),
                'anomaly_detected': bool(is_anomaly),
                'anomaly_score': float(anomaly_score),
                'confidence': float(abs(anomaly_score)),
                'severity': severity,
                'role_specific_analysis': analysis,
                'recommendations': recommendations,
                'priority_level': self._calculate_priority_level(severity, user_role),
                'model_version': f'enhanced_role_based_v2.0_{user_role}',
                'features_analyzed': dict(zip(model_data['feature_columns'], features))
            }
            
            self.logger.info(f"Role-based anomaly detection completed for {user_role} - {device_data.get('device_id')}: "
                           f"{'ANOMALY' if is_anomaly else 'NORMAL'} (score: {anomaly_score:.3f})")
            
            return result
            
        except Exception as e:
            self.logger.error(f"Role-based anomaly detection failed: {e}")
            return {
                'device_id': device_data.get('device_id', 'unknown'),
                'device_type': device_type,
                'user_role': user_role,
                'timestamp': datetime.utcnow().isoformat(),
                'anomaly_detected': False,
                'error': str(e),
                'severity': 'unknown'
            }

    def _extract_enhanced_features(self, device_data: Dict[str, Any], user_role: str) -> List[float]:
        """Extract enhanced features for role-based detection"""
        current_hour = datetime.utcnow().hour
        
        # Base features
        data_size = float(device_data.get('data_size', 0))
        access_frequency = float(device_data.get('access_frequency', 1))
        response_time = float(device_data.get('response_time', 50))
        error_rate = float(device_data.get('error_rate', 0))
        
        data_pattern_score = self._calculate_data_pattern_score(
            data_size, access_frequency, current_hour,
            device_data.get('device_type', 'ECG Monitor')
        )
        network_usage = (data_size * access_frequency) / 3600 if access_frequency > 0 else 0
        
        base_features = [data_size, current_hour, access_frequency, response_time, 
                        error_rate, data_pattern_score, network_usage]
        
        # Medical features (enhanced for medical roles)
        if user_role in ['doctor', 'nurse']:
            medical_features = [
                float(device_data.get('patient_data_access', np.random.uniform(10, 50))),
                float(device_data.get('critical_alert_frequency', np.random.uniform(1, 5))),
                float(device_data.get('medication_dispense_rate', np.random.uniform(2, 10))),
                float(device_data.get('vital_signs_anomaly', np.random.uniform(0, 2))),
                float(device_data.get('emergency_access_pattern', np.random.uniform(1, 5)))
            ]
        else:
            # Default medical features for non-medical roles
            medical_features = [np.random.uniform(5, 20) for _ in range(5)]
        
        # Technical features (enhanced for technical roles)
        if user_role in ['technician', 'admin']:
            technical_features = [
                float(device_data.get('system_performance', np.random.uniform(80, 95))),
                float(device_data.get('network_latency', np.random.uniform(10, 100))),
                float(device_data.get('device_health_score', np.random.uniform(75, 95))),
                float(device_data.get('maintenance_pattern', np.random.uniform(5, 30))),
                float(device_data.get('firmware_consistency', np.random.uniform(70, 95)))
            ]
        else:
            # Default technical features
            technical_features = [np.random.uniform(70, 90) for _ in range(5)]
        
        # Security features (enhanced for admin role)
        if user_role == 'admin':
            security_features = [
                float(device_data.get('access_pattern_deviation', np.random.uniform(0, 5))),
                float(device_data.get('privilege_escalation_attempts', np.random.uniform(0, 2))),
                float(device_data.get('data_exfiltration_risk', np.random.uniform(0, 3))),
                float(device_data.get('authentication_anomalies', np.random.uniform(0, 2)))
            ]
        else:
            # Default security features
            security_features = [np.random.uniform(0, 2) for _ in range(4)]
        
        return base_features + medical_features + technical_features + security_features

    def _calculate_role_specific_severity(self, anomaly_score: float, user_role: str, 
                                        device_type: str, features: List[float]) -> str:
        """Calculate severity based on role-specific thresholds and device criticality"""
        role_config = self.role_thresholds[user_role]
        critical_devices = ['ECG Monitor', 'Insulin Pump', 'Ventilator']
        is_critical = device_type in critical_devices
        
        # Adjust thresholds for critical devices
        if is_critical:
            critical_threshold = role_config['critical_threshold'] + 0.1
            high_threshold = role_config['high_threshold'] + 0.1
        else:
            critical_threshold = role_config['critical_threshold']
            high_threshold = role_config['high_threshold']
        
        # For RandomForest (admin), anomaly_score is probability
        if user_role == 'admin':
            if anomaly_score > 0.8:
                return 'critical'
            elif anomaly_score > 0.6:
                return 'high'
            elif anomaly_score > 0.4:
                return 'medium'
            else:
                return 'low'
        else:
            # For Isolation Forest (negative scores)
            if anomaly_score < critical_threshold:
                return 'critical'
            elif anomaly_score < high_threshold:
                return 'high'
            elif anomaly_score < -0.1:
                return 'medium'
            else:
                return 'low'

    def _analyze_role_specific_anomaly(self, features: List[float], device_type: str, 
                                     user_role: str, is_anomaly: bool) -> Dict[str, Any]:
        """Provide role-specific anomaly analysis"""
        if not is_anomaly:
            return {
                'status': 'normal',
                'message': f'Device behavior is normal for {user_role} monitoring',
                'role_specific_insights': [],
                'focus_areas': self.role_thresholds[user_role]['focus_areas']
            }
        
        analysis = {
            'status': 'anomaly',
            'role_perspective': user_role,
            'potential_causes': [],
            'affected_systems': [],
            'role_specific_insights': [],
            'immediate_concerns': [],
            'focus_areas': self.role_thresholds[user_role]['focus_areas']
        }
        
        # Role-specific analysis
        if user_role == 'admin':
            analysis.update(self._admin_specific_analysis(features, device_type))
        elif user_role == 'doctor':
            analysis.update(self._doctor_specific_analysis(features, device_type))
        elif user_role == 'nurse':
            analysis.update(self._nurse_specific_analysis(features, device_type))
        elif user_role == 'technician':
            analysis.update(self._technician_specific_analysis(features, device_type))
        
        return analysis

    def _admin_specific_analysis(self, features: List[float], device_type: str) -> Dict[str, Any]:
        """Admin-focused analysis emphasizing security and system-wide impact"""
        base_idx = len(self.base_features)
        medical_idx = base_idx + len(self.medical_features)
        technical_idx = medical_idx + len(self.technical_features)
        
        security_features = features[technical_idx:]
        technical_features = features[medical_idx:technical_idx]
        
        insights = []
        concerns = []
        causes = []
        
        # Security analysis
        if security_features[0] > 10:  # access_pattern_deviation
            insights.append("Unusual access patterns detected - potential unauthorized activity")
            concerns.append("Security breach risk")
            causes.append("Abnormal user access behavior")
        
        if security_features[1] > 3:  # privilege_escalation_attempts
            insights.append("Multiple privilege escalation attempts detected")
            concerns.append("System compromise attempt")
            causes.append("Potential insider threat or external attack")
        
        if security_features[2] > 10:  # data_exfiltration_risk
            insights.append("High risk of data exfiltration detected")
            concerns.append("Data breach imminent")
            causes.append("Suspicious data access patterns")
        
        # System-wide technical analysis
        if technical_features[0] < 50:  # system_performance
            insights.append("System performance critically degraded")
            concerns.append("System-wide service disruption")
            causes.append("Infrastructure failure or resource exhaustion")
        
        return {
            'role_specific_insights': insights,
            'immediate_concerns': concerns,
            'potential_causes': causes,
            'affected_systems': ['Security Infrastructure', 'Network Systems', 'Data Protection']
        }

    def _doctor_specific_analysis(self, features: List[float], device_type: str) -> Dict[str, Any]:
        """Doctor-focused analysis emphasizing patient safety and medical concerns"""
        base_idx = len(self.base_features)
        medical_features = features[base_idx:base_idx + len(self.medical_features)]
        
        insights = []
        concerns = []
        causes = []
        
        # Medical analysis
        if medical_features[1] > 20:  # critical_alert_frequency
            insights.append("Excessive critical alerts may indicate patient deterioration")
            concerns.append("Patient safety at risk")
            causes.append("Device malfunction or patient condition change")
        
        if medical_features[3] > 15:  # vital_signs_anomaly
            insights.append("Significant vital signs anomalies detected")
            concerns.append("Immediate patient assessment required")
            causes.append("Patient health emergency or sensor malfunction")
        
        if medical_features[2] > 50:  # medication_dispense_rate
            insights.append("Unusual medication dispensing pattern")
            concerns.append("Medication error risk")
            causes.append("Dosing system malfunction or unauthorized access")
        
        # Response time critical for patient care
        if features[3] > 200:  # response_time
            insights.append("Device response time critically slow for patient care")
            concerns.append("Delayed medical intervention")
            causes.append("Network congestion or device performance issues")
        
        return {
            'role_specific_insights': insights,
            'immediate_concerns': concerns,
            'potential_causes': causes,
            'affected_systems': ['Patient Monitoring', 'Medical Devices', 'Alert Systems']
        }

    def _nurse_specific_analysis(self, features: List[float], device_type: str) -> Dict[str, Any]:
        """Nurse-focused analysis emphasizing immediate patient care and monitoring"""
        base_idx = len(self.base_features)
        medical_features = features[base_idx:base_idx + len(self.medical_features)]
        
        insights = []
        concerns = []
        causes = []
        
        # Patient monitoring focus
        if medical_features[0] > 100:  # patient_data_access
            insights.append("Unusual patient data access frequency")
            concerns.append("Patient privacy or care coordination issue")
            causes.append("Multiple caregivers accessing records or system error")
        
        if medical_features[4] > 15:  # emergency_access_pattern
            insights.append("High emergency access activity")
            concerns.append("Multiple patient emergencies or false alarms")
            causes.append("Emergency situation or alert system malfunction")
        
        # Device reliability for continuous monitoring
        if features[4] > 10:  # error_rate
            insights.append("High device error rate affecting patient monitoring")
            concerns.append("Monitoring reliability compromised")
            causes.append("Device calibration needed or hardware failure")
        
        # Night shift considerations
        if features[1] in [2, 3, 4, 5] and features[2] > 50:  # access_hour and frequency
            insights.append("Unusual night shift activity detected")
            concerns.append("Emergency situation or unauthorized access")
            causes.append("Patient emergency or security incident")
        
        return {
            'role_specific_insights': insights,
            'immediate_concerns': concerns,
            'potential_causes': causes,
            'affected_systems': ['Patient Monitoring', 'Bedside Devices', 'Alert Systems']
        }

    def _technician_specific_analysis(self, features: List[float], device_type: str) -> Dict[str, Any]:
        """Technician-focused analysis emphasizing technical performance and maintenance"""
        base_idx = len(self.base_features)
        medical_idx = base_idx + len(self.medical_features)
        technical_features = features[medical_idx:medical_idx + len(self.technical_features)]
        
        insights = []
        concerns = []
        causes = []
        
        # Technical performance analysis
        if technical_features[0] < 70:  # system_performance
            insights.append("System performance below acceptable threshold")
            concerns.append("Service degradation affecting patient care")
            causes.append("Hardware aging, resource constraints, or configuration issues")
        
        if technical_features[1] > 500:  # network_latency
            insights.append("Network latency critically high")
            concerns.append("Real-time monitoring compromised")
            causes.append("Network congestion, routing issues, or hardware failure")
        
        if technical_features[2] < 60:  # device_health_score
            insights.append("Device health score indicates imminent failure")
            concerns.append("Device replacement or maintenance required")
            causes.append("Component wear, calibration drift, or environmental factors")
        
        if technical_features[3] > 70:  # maintenance_pattern
            insights.append("Maintenance pattern indicates device stress")
            concerns.append("Increased maintenance requirements")
            causes.append("Heavy usage, environmental conditions, or component aging")
        
        if technical_features[4] < 60:  # firmware_consistency
            insights.append("Firmware inconsistency detected")
            concerns.append("Security vulnerability or functional issues")
            causes.append("Failed updates, version conflicts, or corruption")
        
        return {
            'role_specific_insights': insights,
            'immediate_concerns': concerns,
            'potential_causes': causes,
            'affected_systems': ['Device Hardware', 'Network Infrastructure', 'Maintenance Systems']
        }

    def _get_role_specific_recommendations(self, is_anomaly: bool, severity: str, 
                                         analysis: Dict[str, Any], user_role: str) -> List[str]:
        """Generate role-specific recommendations"""
        if not is_anomaly:
            return [f"Continue standard {user_role} monitoring procedures"]
        
        base_recommendations = []
        
        if user_role == 'admin':
            if severity == 'critical':
                base_recommendations.extend([
                    "IMMEDIATE: Activate incident response protocol",
                    "Isolate affected systems from network",
                    "Conduct forensic analysis of security logs",
                    "Notify security team and management immediately",
                    "Document all actions for compliance reporting"
                ])
            elif severity == 'high':
                base_recommendations.extend([
                    "Review system access logs within 30 minutes",
                    "Verify user authentication and authorization",
                    "Check for signs of lateral movement",
                    "Increase monitoring on affected systems"
                ])
            else:
                base_recommendations.extend([
                    "Schedule detailed security review",
                    "Update monitoring rules if needed",
                    "Review user access permissions"
                ])
        
        elif user_role == 'doctor':
            if severity == 'critical':
                base_recommendations.extend([
                    "IMMEDIATE: Assess patient condition",
                    "Verify device readings with alternative monitoring",
                    "Consider switching to backup monitoring systems",
                    "Document incident in patient record",
                    "Notify attending physician if not primary"
                ])
            elif severity == 'high':
                base_recommendations.extend([
                    "Review patient vital signs trends",
                    "Verify device calibration and function",
                    "Consider additional monitoring if indicated",
                    "Alert nursing staff to monitor closely"
                ])
            else:
                base_recommendations.extend([
                    "Monitor device performance trends",
                    "Schedule device check during rounds",
                    "Review patient care plan if needed"
                ])
        
        elif user_role == 'nurse':
            if severity == 'critical':
                base_recommendations.extend([
                    "IMMEDIATE: Check on patient",
                    "Verify all vital signs manually",
                    "Switch to backup monitoring if available",
                    "Notify physician immediately",
                    "Document all observations and actions"
                ])
            elif severity == 'high':
                base_recommendations.extend([
                    "Increase patient monitoring frequency",
                    "Test device functionality",
                    "Check device connections and placement",
                    "Report to charge nurse and physician"
                ])
            else:
                base_recommendations.extend([
                    "Monitor device during routine checks",
                    "Report device behavior to biomedical engineering",
                    "Continue standard patient care protocols"
                ])
        
        elif user_role == 'technician':
            if severity == 'critical':
                base_recommendations.extend([
                    "IMMEDIATE: Check device physical status",
                    "Run complete diagnostic tests",
                    "Prepare backup device for deployment",
                    "Notify clinical staff of potential device issue",
                    "Escalate to senior technician or vendor support"
                ])
            elif severity == 'high':
                base_recommendations.extend([
                    "Schedule detailed device inspection",
                    "Review maintenance logs and history",
                    "Check network connectivity and performance",
                    "Update device firmware if needed"
                ])
            else:
                base_recommendations.extend([
                    "Add device to preventive maintenance schedule",
                    "Monitor device performance trends",
                    "Review device configuration settings"
                ])
        
        return base_recommendations

    def _calculate_priority_level(self, severity: str, user_role: str) -> str:
        """Calculate priority level based on severity and role"""
        priority_matrix = {
            'admin': {'critical': 'P0', 'high': 'P1', 'medium': 'P2', 'low': 'P3'},
            'doctor': {'critical': 'P0', 'high': 'P0', 'medium': 'P1', 'low': 'P2'},
            'nurse': {'critical': 'P0', 'high': 'P1', 'medium': 'P2', 'low': 'P3'},
            'technician': {'critical': 'P1', 'high': 'P2', 'medium': 'P3', 'low': 'P4'}
        }
        
        return priority_matrix.get(user_role, {}).get(severity, 'P3')

    def _calculate_data_pattern_score(self, data_size: float, access_frequency: float,
                                    hour: int, device_type: str) -> float:
        """Calculate a pattern score based on expected device behavior"""
        score = 1.0
        
        # Time-based adjustments
        if device_type in ['ECG Monitor', 'Insulin Pump']:
            if hour < 6 or hour > 22:
                score *= 0.9
        else:
            if hour < 6 or hour > 22:
                score *= 0.3
        
        # Data size vs frequency correlation
        expected_ratio = data_size / max(access_frequency, 1)
        if expected_ratio > 1000:
            score *= 0.5
        elif expected_ratio < 10:
            score *= 0.7
        
        return max(0.1, min(1.0, score))

    def get_role_model_info(self, user_role: str = None, device_type: str = None) -> Dict[str, Any]:
        """Get information about role-specific trained models"""
        if user_role and device_type:
            model_key = f"{user_role}_{device_type}"
            if model_key in self.role_models:
                model_data = self.role_models[model_key]
                return {
                    'model_exists': True,
                    'user_role': user_role,
                    'device_type': device_type,
                    'model_type': 'RandomForest' if user_role == 'admin' else 'IsolationForest',
                    'feature_count': len(model_data['feature_columns']),
                    'role_thresholds': self.role_thresholds[user_role]
                }
            else:
                return {'model_exists': False, 'message': f'No model for {user_role} - {device_type}'}
        else:
            return {
                'available_role_models': list(self.role_models.keys()),
                'total_role_models': len(self.role_models),
                'supported_roles': list(self.role_thresholds.keys()),
                'role_thresholds': self.role_thresholds,
                'feature_categories': {
                    'base_features': self.base_features,
                    'medical_features': self.medical_features,
                    'technical_features': self.technical_features,
                    'security_features': self.security_features
                }
            }

    def retrain_all_role_models(self) -> Dict[str, Any]:
        """Retrain all role-specific models"""
        device_types = ['ECG Monitor', 'Blood Pressure Monitor', 'Insulin Pump', 
                       'Pulse Oximeter', 'Thermometer']
        user_roles = ['admin', 'doctor', 'nurse', 'technician']
        
        results = {}
        successful_models = 0
        
        for role in user_roles:
            results[role] = {}
            for device_type in device_types:
                try:
                    result = self.train_role_specific_model(device_type, role)
                    results[role][device_type] = result
                    successful_models += 1
                except Exception as e:
                    results[role][device_type] = {
                        'error': str(e),
                        'status': 'failed'
                    }
        
        return {
            'retrain_completed': datetime.utcnow().isoformat(),
            'results': results,
            'successful_models': successful_models,
            'total_attempted': len(user_roles) * len(device_types),
            'success_rate': f"{(successful_models / (len(user_roles) * len(device_types))) * 100:.1f}%"
        }

    # Legacy compatibility methods
    def detect_anomaly(self, device_data: Dict[str, Any]) -> Dict[str, Any]:
        """Legacy method - defaults to admin role for backward compatibility"""
        return self.detect_anomaly_role_based(device_data, 'admin')

    def train_model(self, device_type: str) -> Dict[str, Any]:
        """Legacy method - trains admin model for backward compatibility"""
        return self.train_role_specific_model(device_type, 'admin')

    def get_model_info(self, device_type: str = None) -> Dict[str, Any]:
        """Legacy method - returns role model info"""
        return self.get_role_model_info()


# Global instance for use in Flask app
anomaly_detector = EnhancedHealthcareIoTAnomalyDetector()

def initialize_anomaly_detection():
    """Initialize enhanced anomaly detection models on app startup"""
    device_types = ['ECG Monitor', 'Blood Pressure Monitor', 'Insulin Pump',
                   'Pulse Oximeter', 'Thermometer']
    user_roles = ['admin', 'doctor', 'nurse', 'technician']
    
    print("🤖 Initializing enhanced role-based anomaly detection system...")
    
    # Train models for each role-device combination
    for role in user_roles:
        print(f"📋 Training models for {role} role...")
        for device_type in device_types:
            model_key = f"{role}_{device_type}"
            if model_key not in anomaly_detector.role_models:
                print(f"   🔧 Training {device_type} model for {role}...")
                try:
                    anomaly_detector.train_role_specific_model(device_type, role)
                    print(f"   ✅ {device_type} model for {role} trained successfully")
                except Exception as e:
                    print(f"   ⚠️ Failed to train {device_type} model for {role}: {e}")
    
    print("✅ Enhanced anomaly detection system initialized with role-based models")
    print(f"📊 Total models trained: {len(anomaly_detector.role_models)}")
    print(f"🎯 Supported roles: {', '.join(user_roles)}")
    print(f"🏥 Supported devices: {', '.join(device_types)}")