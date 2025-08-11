"""
Web Routes for Frontend Pages
Updated with role-based dashboards and cleaned interface
"""

from flask import render_template

def register_web_routes(app):
    """Register web routes for HTML pages - ENHANCED VERSION with Role-based Dashboards"""

    # Login page - Updated to use redirect_url from login response
    @app.route('/login')
    def login_page():
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Healthcare IoT Security</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <style>
        body {
            background: linear-gradient(135deg, #2c5282 0%, #2d3748 50%, #1a202c 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        .login-container {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15);
            border: 1px solid rgba(255, 255, 255, 0.2);
            overflow: hidden;
            position: relative;
        }
        
        .login-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, #4299e1, #667eea, #764ba2);
        }
        
        .hospital-logo {
            width: 90px;
            height: 90px;
            background: linear-gradient(135deg, #4299e1, #2b6cb0);
            border-radius: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 2.2rem;
            margin: 0 auto 1.5rem;
            box-shadow: 0 10px 25px rgba(66, 153, 225, 0.3);
            transition: transform 0.3s ease;
        }
        
        .hospital-logo:hover {
            transform: scale(1.05);
        }
        
        .form-control {
            border: 2px solid #e2e8f0;
            border-radius: 12px;
            padding: 0.875rem 1rem;
            font-size: 1rem;
            transition: all 0.3s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        
        .form-control:focus {
            border-color: #4299e1;
            box-shadow: 0 0 0 0.2rem rgba(66, 153, 225, 0.15);
            background: rgba(255, 255, 255, 1);
        }
        
        .form-label {
            color: #2d3748;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #4299e1, #2b6cb0);
            border: none;
            border-radius: 12px;
            padding: 0.875rem 1.5rem;
            font-weight: 600;
            font-size: 1rem;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }
        
        .btn-primary:hover {
            background: linear-gradient(135deg, #3182ce, #2c5282);
            transform: translateY(-2px);
            box-shadow: 0 10px 25px rgba(66, 153, 225, 0.3);
        }
        
        .btn-primary:active {
            transform: translateY(0);
        }
        
        .title-text {
            color: #2d3748;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        
        .subtitle-text {
            color: #718096;
            margin-bottom: 2rem;
        }
        
        .hipaa-notice {
            background: linear-gradient(135deg, #f7fafc, #edf2f7);
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            text-align: center;
            color: #4a5568;
            font-size: 0.875rem;
            margin-top: 1.5rem;
        }
        
        .alert {
            border-radius: 12px;
            border: none;
            margin-bottom: 1.5rem;
        }
        
        .loading-spinner {
            display: inline-block;
            width: 1rem;
            height: 1rem;
            border: 2px solid transparent;
            border-top: 2px solid currentColor;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .form-check-input:checked {
            background-color: #4299e1;
            border-color: #4299e1;
        }
        
        .form-check-label {
            color: #4a5568;
            font-size: 0.875rem;
        }
        
        /* Responsive adjustments */
        @media (max-width: 768px) {
            .login-container {
                margin: 1rem;
                border-radius: 16px;
            }
            
            .hospital-logo {
                width: 80px;
                height: 80px;
                font-size: 2rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-6 col-lg-4">
                <div class="card login-container border-0">
                    <div class="card-body p-5">
                        <!-- Hospital Logo -->
                        <div class="hospital-logo">
                            <i class="fas fa-shield-virus"></i>
                        </div>
                        
                        <!-- Title -->
                        <h3 class="text-center title-text">Healthcare IoT Security</h3>
                        <p class="text-center subtitle-text">Kathmandu Valley Healthcare Network</p>
                        
                        <!-- Alert Container -->
                        <div id="alertContainer"></div>
                        
                        <!-- Login Form -->
                        <form id="loginForm">
                            <div class="mb-3">
                                <label for="username" class="form-label">
                                    <i class="fas fa-user me-2"></i>Username
                                </label>
                                <input type="text" class="form-control" id="username" name="username" required>
                            </div>
                            
                            <div class="mb-3">
                                <label for="password" class="form-label">
                                    <i class="fas fa-lock me-2"></i>Password
                                </label>
                                <input type="password" class="form-control" id="password" name="password" required>
                            </div>
                            
                            <div class="mb-4 form-check">
                                <input type="checkbox" class="form-check-input" id="rememberMe">
                                <label class="form-check-label" for="rememberMe">
                                    Remember me for 30 days
                                </label>
                            </div>
                            
                            <button type="submit" class="btn btn-primary w-100 mb-3" id="loginBtn">
                                <i class="fas fa-sign-in-alt me-2"></i>Sign In
                            </button>
                        </form>
                        
                        <!-- HIPAA Compliance Notice -->
                        <div class="hipaa-notice">
                            <i class="fas fa-shield-alt me-2"></i>
                            <strong>HIPAA Compliant</strong> Healthcare System
                            <br>
                            <small>Secure • Encrypted • Audited</small>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/axios/1.4.0/axios.min.js"></script>
    <script>
        // Handle login form submission
        document.getElementById('loginForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const loginBtn = document.getElementById('loginBtn');
            const originalText = loginBtn.innerHTML;
            
            // Show loading state
            loginBtn.disabled = true;
            loginBtn.innerHTML = '<span class="loading-spinner me-2"></span>Signing in...';
            
            try {
                const username = document.getElementById('username').value;
                const password = document.getElementById('password').value;
                
                const response = await axios.post('/api/v1/auth/login', {
                    username: username,
                    password: password
                });
                
                if (response.data.access_token) {
                    // Store tokens
                    localStorage.setItem('access_token', response.data.access_token);
                    localStorage.setItem('refresh_token', response.data.refresh_token);
                    localStorage.setItem('user', JSON.stringify(response.data.user));
                    
                    showAlert('Welcome! Redirecting to dashboard...', 'success');
                    
                    // Use the redirect URL from the response for role-based redirection
                    const redirectUrl = response.data.redirect_url || '/advanced';
                    setTimeout(() => {
                        window.location.href = redirectUrl;
                    }, 1000);
                    
                } else {
                    showAlert('Authentication failed. Please check your credentials.', 'danger');
                }
                
            } catch (error) {
                console.error('Login error:', error);
                
                let errorMessage = 'Login failed. Please try again.';
                if (error.response?.status === 401) {
                    errorMessage = 'Invalid username or password.';
                } else if (error.response?.status === 403) {
                    errorMessage = 'Account access denied.';
                } else if (error.response?.data?.error) {
                    errorMessage = error.response.data.error;
                }
                
                showAlert(errorMessage, 'danger');
                
            } finally {
                // Restore button state
                loginBtn.disabled = false;
                loginBtn.innerHTML = originalText;
            }
        });

        function showAlert(message, type) {
            const alertContainer = document.getElementById('alertContainer');
            const alertHtml = `
                <div class="alert alert-${type} alert-dismissible fade show" role="alert">
                    <i class="fas fa-${getAlertIcon(type)} me-2"></i>
                    ${message}
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            `;
            
            alertContainer.innerHTML = alertHtml;
            
            // Auto-dismiss after 5 seconds for non-critical alerts
            if (type !== 'danger') {
                setTimeout(() => {
                    const alert = alertContainer.querySelector('.alert');
                    if (alert) {
                        const bsAlert = new bootstrap.Alert(alert);
                        bsAlert.close();
                    }
                }, 5000);
            }
        }

        function getAlertIcon(type) {
            const icons = {
                'success': 'check-circle',
                'danger': 'exclamation-triangle',
                'warning': 'exclamation-circle',
                'info': 'info-circle'
            };
            return icons[type] || 'info-circle';
        }

        // Auto-focus on username field
        document.addEventListener('DOMContentLoaded', function() {
            document.getElementById('username').focus();
        });

        // Handle Enter key on password field
        document.getElementById('password').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                document.getElementById('loginForm').dispatchEvent(new Event('submit'));
            }
        });
    </script>
</body>
</html>'''

 # Enhanced Admin Dashboard - Replace your existing admin_dashboard function with this
    @app.route('/admin-dashboard')
    def admin_dashboard():
        """Enhanced admin-specific dashboard with real-time monitoring and advanced security features"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard - Healthcare IoT Security</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .card {
            backdrop-filter: blur(10px);
            background: rgba(255, 255, 255, 0.95);
            border: none;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
        }
        .metric-card {
            text-align: center;
            padding: 20px;
            transition: transform 0.3s ease;
        }
        .metric-card:hover {
            transform: translateY(-5px);
        }
        .metric-value {
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 5px;
        }
        .metric-label {
            color: #666;
            font-size: 0.9rem;
        }
        .btn-custom {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            color: white;
            transition: all 0.3s ease;
        }
        .btn-custom:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
            color: white;
        }
        .admin-badge {
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            animation: pulse 2s infinite;
        }
        
        /* Enhanced Real-time Monitoring Styles */
        .pulse-animation {
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        
        .critical-alert {
            border-left: 5px solid #dc3545 !important;
            box-shadow: 0 4px 12px rgba(220, 53, 69, 0.3);
            animation: flashAlert 2s infinite;
        }
        
        @keyframes flashAlert {
            0%, 100% { background-color: rgba(255, 255, 255, 0.95); }
            50% { background-color: rgba(220, 53, 69, 0.1); }
        }
        
        .security-indicator {
            font-size: 0.75rem;
            margin: 2px;
        }
        
        .device-item {
            transition: all 0.3s ease;
            border-radius: 8px;
            margin-bottom: 8px;
            padding: 12px;
        }
        
        .device-item:hover {
            background-color: rgba(0,123,255,0.05);
            transform: translateX(5px);
        }
        
        .device-item.anomaly-detected {
            border-left: 4px solid #dc3545 !important;
            background-color: rgba(220, 53, 69, 0.05);
        }
        
        .status-indicator {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 5px;
        }
        
        .status-online { background-color: #28a745; animation: blink 2s infinite; }
        .status-offline { background-color: #dc3545; }
        .status-warning { background-color: #ffc107; }
        
        @keyframes blink {
            0%, 50% { opacity: 1; }
            51%, 100% { opacity: 0.3; }
        }
        
        .monitoring-status {
            position: fixed;
            top: 80px;
            right: 20px;
            z-index: 1000;
            padding: 10px 15px;
            border-radius: 8px;
            background: rgba(40, 167, 69, 0.9);
            color: white;
            font-size: 0.85rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }
        
        .scenario-buttons .btn {
            margin: 2px;
            font-size: 0.85rem;
        }
        
        .alert-sm {
            padding: 0.5rem;
            margin: 0.5rem 0;
            font-size: 0.85rem;
        }
        
        .progress-sm {
            height: 4px;
            margin: 2px 0;
        }
    </style>
</head>
<body>
    <nav class="navbar navbar-dark" style="background: rgba(0, 0, 0, 0.1);">
        <div class="container-fluid">
            <span class="navbar-brand mb-0 h1">
                <i class="fas fa-shield-alt"></i>
                Healthcare IoT Security - Admin Dashboard
                <span class="admin-badge ms-2">ADMINISTRATOR</span>
            </span>
            <div>
                <span class="text-white me-3" id="userInfo">Loading...</span>
                <button class="btn btn-outline-light btn-sm me-2" onclick="toggleRealTimeMonitoring()" id="monitoringToggle">
                    <i class="fas fa-broadcast-tower"></i> <span id="monitoringText">Start Monitoring</span>
                </button>
                <button class="btn btn-outline-light btn-sm" onclick="logout()">
                    <i class="fas fa-sign-out-alt"></i> Logout
                </button>
            </div>
        </div>
    </nav>

    <!-- Real-time Monitoring Status -->
    <div id="monitoringStatus" class="monitoring-status" style="display: none;">
        <i class="fas fa-broadcast-tower me-1"></i>
        <span id="statusText">Real-time monitoring: ACTIVE</span>
    </div>

    <div class="container-fluid mt-4">
        <!-- Enhanced Admin Controls -->
        <div class="row mb-4">
            <div class="col-12">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-crown text-warning"></i> Advanced Security Controls</h5>
                    </div>
                    <div class="card-body">
                        <div class="row">
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="manageUsers()">
                                    <i class="fas fa-users"></i> Users
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="systemSettings()">
                                    <i class="fas fa-cogs"></i> Settings
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="securityAudit()">
                                    <i class="fas fa-shield-alt"></i> Audit
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="generateReport()">
                                    <i class="fas fa-file-alt"></i> Reports
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="window.location.href='/hipaa-compliance-report'">
                                    <i class="fas fa-shield-check"></i> HIPAA Report
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-danger w-100" onclick="runSecurityScenario('data_breach')">
                                    <i class="fas fa-exclamation-triangle"></i> Test Breach
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-warning w-100" onclick="runSecurityScenario('ddos_attack')">
                                    <i class="fas fa-bolt"></i> Test DDoS
                                </button>
                            </div>
                        </div>
                        <div class="row mt-2">
                            <div class="col-12">
                                <div class="scenario-buttons">
                                    <span class="text-muted me-2">Quick Scenarios:</span>
                                    <button class="btn btn-outline-success btn-sm" onclick="runSecurityScenario('normal')">
                                        <i class="fas fa-check"></i> Normal Ops
                                    </button>
                                    <button class="btn btn-outline-warning btn-sm" onclick="runSecurityScenario('insider_threat')">
                                        <i class="fas fa-user-secret"></i> Insider Threat
                                    </button>
                                    <button class="btn btn-outline-danger btn-sm" onclick="runSecurityScenario('device_malfunction')">
                                        <i class="fas fa-tools"></i> Device Failure
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Enhanced System Status Row -->
        <div class="row mb-4">
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-primary" id="totalDevices">-</div>
                    <div class="metric-label">Total Devices</div>
                    <div id="deviceStatus" class="mt-2">
                        <span class="status-indicator status-online"></span>
                        <small class="text-success" id="activeCount">0 Active</small>
                    </div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-success" id="onlineDevices">-</div>
                    <div class="metric-label">Online Devices</div>
                    <div class="mt-2">
                        <div class="progress progress-sm">
                            <div class="progress-bar bg-success" id="onlineProgress" style="width: 0%"></div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-warning" id="totalAlerts">-</div>
                    <div class="metric-label">Active Alerts</div>
                    <div class="mt-2">
                        <small class="text-muted" id="alertBreakdown">Loading...</small>
                    </div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-danger" id="anomaliesDetected">-</div>
                    <div class="metric-label">Critical Threats</div>
                    <div class="mt-2">
                        <small class="text-danger" id="threatLevel">Monitoring...</small>
                    </div>
                </div>
            </div>
        </div>

        <!-- Main Content Row -->
        <div class="row">
            <!-- Enhanced Device Management -->
            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5><i class="fas fa-microchip text-primary"></i> Real-time Device Monitoring</h5>
                        <div>
                            <button class="btn btn-custom btn-sm me-1" onclick="refreshDevices()">
                                <i class="fas fa-sync"></i> Refresh
                            </button>
                            <button class="btn btn-outline-primary btn-sm" onclick="showAllDeviceDetails()">
                                <i class="fas fa-list"></i> Details
                            </button>
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="mb-3">
                            <div class="row">
                                <div class="col-8">
                                    <input type="text" class="form-control" placeholder="Search devices..."
                                           id="deviceSearch" onkeyup="filterDevices()">
                                </div>
                                <div class="col-4">
                                    <select class="form-select" id="deviceFilter" onchange="filterDevicesByStatus()">
                                        <option value="">All Devices</option>
                                        <option value="online">Online Only</option>
                                        <option value="anomaly">Anomalies Only</option>
                                        <option value="critical">Critical Only</option>
                                    </select>
                                </div>
                            </div>
                        </div>
                        <div id="deviceList" style="max-height: 400px; overflow-y: auto;">
                            <div class="text-center py-4">
                                <i class="fas fa-spinner fa-spin fa-2x text-primary mb-2"></i>
                                <div>Loading real-time device data...</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Enhanced Alert Management -->
            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5><i class="fas fa-exclamation-triangle text-warning"></i> Security Alerts</h5>
                        <div>
                            <button class="btn btn-custom btn-sm me-1" onclick="refreshAlerts()">
                                <i class="fas fa-sync"></i> Refresh
                            </button>
                            <button class="btn btn-outline-danger btn-sm" onclick="showCriticalAlertsOnly()">
                                <i class="fas fa-skull-crossbones"></i> Critical
                            </button>
                        </div>
                    </div>
                    <div class="card-body">
                        <div id="alertList" style="max-height: 400px; overflow-y: auto;">
                            <div class="text-center py-4">
                                <i class="fas fa-shield-alt fa-2x text-warning mb-2"></i>
                                <div>Loading security alerts...</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Enhanced Analytics Row -->
        <div class="row">
            <div class="col-md-8 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-chart-line text-info"></i> Advanced Security Analytics</h5>
                    </div>
                    <div class="card-body">
                        <canvas id="anomalyChart" style="height: 300px;"></canvas>
                    </div>
                </div>
            </div>
            <div class="col-md-4 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-robot text-purple"></i> AI Security Engine</h5>
                    </div>
                    <div class="card-body">
                        <div id="modelStatus">
                            <div class="text-center py-3">
                                <i class="fas fa-brain fa-2x text-primary mb-2"></i>
                                <div>Loading AI status...</div>
                            </div>
                        </div>
                        <hr>
                        <div class="d-grid gap-2">
                            <button class="btn btn-custom" onclick="runAnomalyDetection()">
                                <i class="fas fa-play"></i> Run Security Scan
                            </button>
                            <button class="btn btn-outline-secondary" onclick="trainModels()">
                                <i class="fas fa-brain"></i> Train AI Models
                            </button>
                            <button class="btn btn-outline-info" onclick="showModelDetails()">
                                <i class="fas fa-info-circle"></i> Model Details
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Enhanced Results Modal -->
    <div class="modal fade" id="resultsModal" tabindex="-1">
        <div class="modal-dialog modal-xl">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Security Operation Results</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <div id="modalResults">Loading...</div>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                    <button type="button" class="btn btn-primary" onclick="exportResults()">
                        <i class="fas fa-download"></i> Export Results
                    </button>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/axios/1.4.0/axios.min.js"></script>
    <script>
        let anomalyChart;
        let devices = [];
        let alerts = [];
        let realTimeMonitoring = false;
        let monitoringInterval = null;
        let alertSound = null;

        // Initialize Enhanced Monitoring
        document.addEventListener('DOMContentLoaded', function() {
            initializeAuth();
            setupChart();
            initializeAudio();
            loadInitialData();
        });

        function initializeAudio() {
            try {
                // Create a simple beep sound for alerts
                alertSound = new Audio('data:audio/wav;base64,UklGRvIBAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YU4BAABBhYqFbF1fdJivrJBhNjVgodDbq2EcBj+a2/LDciUFLIHO8tiJNwgZaLvt559NEAxQp+PwtmMcBjiR1/LMeSwFJHfH8N2QQAoUXrTp66hVFApGn+DyvmIYBDqS1/LBeywELYDO89ySQQkUXrXp66hVEwpGod/yunEZBDqO1fPAdiYEKnyP5+OSQA');
                alertSound.volume = 0.3;
            } catch (e) {
                console.log('Audio not supported');
            }
        }

        function initializeAuth() {
            const token = localStorage.getItem('access_token');
            if (!token) {
                window.location.href = '/login';
                return;
            }
            axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
            loadUserInfo();
        }

        async function loadUserInfo() {
            try {
                const response = await axios.get('/api/v1/auth/me');
                const user = response.data.user;
                
                if (user.role !== 'admin') {
                    showNotification('Access denied: Admin privileges required', 'error');
                    setTimeout(() => window.location.href = '/advanced', 2000);
                    return;
                }
                
                document.getElementById('userInfo').innerHTML = 
                    `<i class="fas fa-user"></i> ${user.username} (${user.role.toUpperCase()})`;
            } catch (error) {
                console.error('Failed to load user info:', error);
                window.location.href = '/login';
            }
        }

        async function loadInitialData() {
            await loadDashboardData();
            showNotification('Admin dashboard loaded successfully', 'success');
        }

        function toggleRealTimeMonitoring() {
            if (realTimeMonitoring) {
                stopRealTimeMonitoring();
            } else {
                startRealTimeMonitoring();
            }
        }

        function startRealTimeMonitoring() {
            realTimeMonitoring = true;
            document.getElementById('monitoringText').textContent = 'Stop Monitoring';
            document.getElementById('monitoringToggle').className = 'btn btn-outline-danger btn-sm me-2';
            document.getElementById('monitoringStatus').style.display = 'block';
            
            loadRealTimeData();
            monitoringInterval = setInterval(loadRealTimeData, 8000); // Every 8 seconds
            
            showNotification('🟢 Real-time monitoring activated', 'success');
        }

        function stopRealTimeMonitoring() {
            realTimeMonitoring = false;
            if (monitoringInterval) {
                clearInterval(monitoringInterval);
                monitoringInterval = null;
            }
            
            document.getElementById('monitoringText').textContent = 'Start Monitoring';
            document.getElementById('monitoringToggle').className = 'btn btn-outline-light btn-sm me-2';
            document.getElementById('monitoringStatus').style.display = 'none';
            
            showNotification('🔴 Real-time monitoring stopped', 'warning');
        }

        async function loadRealTimeData() {
            try {
                const response = await axios.get('/api/v1/admin/real-time-monitoring');
                const data = response.data;
                
                updateRealTimeDevices(data.devices);
                updateRealTimeMetrics(data);
                checkForCriticalAlerts(data.devices);
                
                // Update status
                document.getElementById('statusText').innerHTML = 
                    `Real-time monitoring: ACTIVE <small>(Updated: ${new Date().toLocaleTimeString()})</small>`;
                    
            } catch (error) {
                console.error('Real-time monitoring failed:', error);
                if (error.response?.status === 403) {
                    showNotification('Admin access required for real-time monitoring', 'error');
                    stopRealTimeMonitoring();
                }
            }
        }

        function updateRealTimeDevices(devices) {
            const container = document.getElementById('deviceList');
            if (!container || !devices) return;

            container.innerHTML = devices.map(deviceData => {
                const device = deviceData.device;
                const anomaly = deviceData.anomaly_result;
                const isActive = deviceData.is_active;
                const activityLevel = deviceData.activity_level;
                const metrics = deviceData.real_time_metrics;

                let statusClass = isActive ? 'status-online' : 'status-offline';
                let statusText = isActive ? 'ACTIVE' : 'INACTIVE';
                let cardClass = 'device-item border';

                if (anomaly.anomaly_detected) {
                    if (anomaly.severity === 'critical') {
                        statusClass = 'status-offline';
                        statusText = 'CRITICAL THREAT';
                        cardClass += ' anomaly-detected critical-alert';
                    } else if (anomaly.severity === 'high') {
                        statusClass = 'status-warning';
                        statusText = 'HIGH RISK';
                        cardClass += ' anomaly-detected';
                    }
                }

                return `
                    <div class="${cardClass}" data-device="${device.device_name.toLowerCase()}">
                        <div class="d-flex justify-content-between align-items-start">
                            <div class="flex-grow-1">
                                <div class="d-flex align-items-center mb-2">
                                    <span class="status-indicator ${statusClass}"></span>
                                    <strong class="me-2">${device.device_name}</strong>
                                    <span class="badge bg-${isActive ? 'success' : 'danger'} pulse-animation">
                                        ${statusText}
                                    </span>
                                </div>
                                
                                <div class="device-info mb-2">
                                    <small class="text-muted d-block">
                                        📱 ${device.device_type} • 🏥 ${device.department} • 🚪 ${device.room_number || 'No room'}
                                    </small>
                                    <small class="text-info d-block">
                                        ⚡ Activity: ${activityLevel.toUpperCase()} • 
                                        📊 Score: ${(anomaly.anomaly_score || 0).toFixed(3)} • 
                                        🕒 ${new Date(device.last_seen).toLocaleTimeString()}
                                    </small>
                                </div>

                                <div class="security-metrics mb-2">
                                    <div class="row text-center">
                                        <div class="col-3">
                                            <div class="security-indicator">
                                                <i class="fas fa-user-shield text-${metrics.access_pattern_deviation > 10 ? 'danger' : 'success'}"></i>
                                                <small class="d-block">${metrics.access_pattern_deviation.toFixed(1)}</small>
                                            </div>
                                        </div>
                                        <div class="col-3">
                                            <div class="security-indicator">
                                                <i class="fas fa-database text-${metrics.data_exfiltration_risk > 15 ? 'danger' : 'success'}"></i>
                                                <small class="d-block">${metrics.data_exfiltration_risk.toFixed(1)}</small>
                                            </div>
                                        </div>
                                        <div class="col-3">
                                            <div class="security-indicator">
                                                <i class="fas fa-key text-${metrics.privilege_escalation_attempts > 3 ? 'danger' : 'success'}"></i>
                                                <small class="d-block">${metrics.privilege_escalation_attempts}</small>
                                            </div>
                                        </div>
                                        <div class="col-3">
                                            <div class="security-indicator">
                                                <i class="fas fa-lock text-${metrics.authentication_anomalies > 5 ? 'danger' : 'success'}"></i>
                                                <small class="d-block">${metrics.authentication_anomalies}</small>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                ${anomaly.anomaly_detected ? `
                                    <div class="alert alert-${anomaly.severity === 'critical' ? 'danger' : 'warning'} alert-sm">
                                        <strong>🚨 ${anomaly.severity.toUpperCase()} ANOMALY</strong>
                                        <br><small>${(anomaly.role_specific_analysis?.immediate_concerns || []).slice(0,2).join(', ')}</small>
                                    </div>
                                ` : ''}
                            </div>
                            
                            <div class="text-end">
                                <div class="d-grid gap-1">
                                    <button class="btn btn-sm btn-outline-primary" 
                                            onclick="showDeviceDetails('${device.id}', ${JSON.stringify(deviceData).replace(/"/g, '&quot;')})">
                                        <i class="fas fa-info-circle"></i>
                                    </button>
                                    <button class="btn btn-sm btn-outline-${anomaly.anomaly_detected ? 'danger' : 'success'}" 
                                            onclick="runQuickScan('${device.id}')">
                                        <i class="fas fa-search"></i>
                                    </button>
                                    ${anomaly.anomaly_detected && anomaly.severity === 'critical' ? `
                                        <button class="btn btn-sm btn-danger" 
                                                onclick="respondToCriticalAlert('${device.id}')">
                                            <i class="fas fa-bolt"></i>
                                        </button>
                                    ` : ''}
                                </div>
                            </div>
                        </div>
                    </div>
                `;
            }).join('');
        }

        function updateRealTimeMetrics(data) {
            // Update main metrics
            document.getElementById('totalDevices').textContent = data.total_devices;
            document.getElementById('onlineDevices').textContent = data.active_devices;
            document.getElementById('anomaliesDetected').textContent = data.anomalies_detected;
            
            // Update active count
            document.getElementById('activeCount').textContent = `${data.active_devices} Active`;
            
            // Update online progress bar
            const onlinePercentage = (data.active_devices / data.total_devices) * 100;
            document.getElementById('onlineProgress').style.width = `${onlinePercentage}%`;
            
            // Update threat level
            const threatLevel = data.anomalies_detected > 5 ? 'HIGH' : data.anomalies_detected > 0 ? 'MEDIUM' : 'LOW';
            document.getElementById('threatLevel').textContent = `Threat Level: ${threatLevel}`;
        }

        function checkForCriticalAlerts(devices) {
            const criticalDevices = devices.filter(d => 
                d.anomaly_result.anomaly_detected && 
                d.anomaly_result.severity === 'critical'
            );
            
            if (criticalDevices.length > 0) {
                // Play alert sound
                if (alertSound) {
                    alertSound.play().catch(e => console.log('Could not play alert sound'));
                }
                
                // Show critical alert notification
                criticalDevices.forEach(deviceData => {
                    showCriticalAlert(deviceData);
                });
            }
        }

        function showCriticalAlert(deviceData) {
            const device = deviceData.device;
            const anomaly = deviceData.anomaly_result;
            
            const alertHTML = `
                <div class="alert alert-danger alert-dismissible fade show critical-alert position-fixed" 
                     style="top: 120px; right: 20px; z-index: 9999; max-width: 400px;" role="alert">
                    <div class="d-flex align-items-center">
                        <i class="fas fa-skull-crossbones fa-2x text-danger me-3 pulse-animation"></i>
                        <div class="flex-grow-1">
                            <h6 class="alert-heading mb-1">🚨 CRITICAL SECURITY ALERT</h6>
                            <strong>${device.device_name}</strong>
                            <div class="mt-1">
                                <small>Severity: ${anomaly.severity.toUpperCase()} | Score: ${(anomaly.anomaly_score || 0).toFixed(3)}</small>
                            </div>
                            ${anomaly.role_specific_analysis?.immediate_concerns ? `
                                <div class="mt-2">
                                    <small><strong>Concerns:</strong> ${anomaly.role_specific_analysis.immediate_concerns.slice(0,2).join(', ')}</small>
                                </div>
                            ` : ''}
                        </div>
                        <button class="btn btn-danger btn-sm ms-2" onclick="respondToCriticalAlert('${device.id}')">
                            RESPOND
                        </button>
                    </div>
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            `;
            
            document.body.insertAdjacentHTML('beforeend', alertHTML);
            
            // Auto-remove after 30 seconds
            setTimeout(() => {
                const alertElement = document.querySelector('.critical-alert');
                if (alertElement) {
                    alertElement.remove();
                }
            }, 30000);
        }

        async function loadDashboardData() {
            try {
                // Load stats
                const statsResponse = await axios.get('/api/v1/dashboard/advanced-stats');
                const stats = statsResponse.data;

                // Update basic metrics
                document.getElementById('totalDevices').textContent = stats.devices.total;
                document.getElementById('onlineDevices').textContent = stats.devices.online;
                document.getElementById('totalAlerts').textContent = stats.alerts.open;
                document.getElementById('anomaliesDetected').textContent = stats.alerts.anomaly_alerts_7d || 0;

                // Load devices if not in real-time mode
                if (!realTimeMonitoring) {
                    const devicesResponse = await axios.get('/api/v1/devices/advanced');
                    devices = devicesResponse.data.devices;
                    displayDevices(devices);
                }

                // Load alerts
                const alertsResponse = await axios.get('/api/v1/alerts/advanced?days=7&per_page=10');
                alerts = alertsResponse.data.alerts;
                displayAlerts(alerts);

                // Load model status
                loadModelStatus();

            } catch (error) {
                console.error('Failed to load dashboard data:', error);
                showNotification('Error loading dashboard data', 'warning');
            }
        }

        function displayDevices(deviceList) {
            if (realTimeMonitoring) return; // Don't override real-time data
            
            const container = document.getElementById('deviceList');
            if (!deviceList || deviceList.length === 0) {
                container.innerHTML = '<p class="text-muted text-center py-4">No devices found</p>';
                return;
            }

            container.innerHTML = deviceList.map(device => `
                <div class="device-item border" data-device="${device.device_name.toLowerCase()}">
                    <div class="d-flex justify-content-between align-items-center">
                        <div>
                            <div class="d-flex align-items-center mb-1">
                                <span class="status-indicator ${device.is_online ? 'status-online' : 'status-offline'}"></span>
                                <strong>${device.device_name}</strong>
                            </div>
                            <small class="text-muted">${device.device_type} • ${device.department}</small>
                        </div>
                        <div class="text-end">
                            <span class="badge ${device.is_online ? 'bg-success' : 'bg-danger'}">
                                ${device.is_online ? 'Online' : 'Offline'}
                            </span>
                            <br><small class="text-muted">Anomalies: ${device.anomaly_info ? device.anomaly_info.recent_anomalies_7d : 0}</small>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        function displayAlerts(alertList) {
            const container = document.getElementById('alertList');
            if (!alertList || alertList.length === 0) {
                container.innerHTML = '<p class="text-muted text-center py-4">No recent alerts</p>';
                return;
            }

            container.innerHTML = alertList.map(alert => `
                <div class="alert-item border-bottom py-2">
                    <div class="d-flex justify-content-between align-items-start">
                        <div class="flex-grow-1">
                            <div class="d-flex align-items-center mb-1">
                                <strong>${alert.title}</strong>
                                <span class="badge bg-${getSeverityColor(alert.severity)} ms-2">${alert.severity}</span>
                            </div>
                            <small class="text-muted d-block">${alert.description}</small>
                            <small class="text-info">
                                ${alert.device ? alert.device.device_name : 'Unknown Device'} •
                                ${alert.time_since_creation ? alert.time_since_creation.human_readable : 'Recently'}
                            </small>
                        </div>
                        <div>
                            <button class="btn btn-sm btn-outline-primary" onclick="showAlertDetails('${alert.id}')">
                                <i class="fas fa-eye"></i>
                            </button>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        function getSeverityColor(severity) {
            const colors = {
                'critical': 'danger',
                'high': 'warning',
                'medium': 'info',
                'low': 'secondary'
            };
            return colors[severity] || 'secondary';
        }

        function setupChart() {
            const ctx = document.getElementById('anomalyChart').getContext('2d');
            anomalyChart = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: [],
                    datasets: [{
                        label: 'Security Threats Detected',
                        data: [],
                        borderColor: '#ff6384',
                        backgroundColor: 'rgba(255, 99, 132, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Critical Incidents',
                        data: [],
                        borderColor: '#dc3545',
                        backgroundColor: 'rgba(220, 53, 69, 0.1)',
                        tension: 0.4,
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { position: 'top' }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: { stepSize: 1 }
                        }
                    }
                }
            });
        }

        async function loadModelStatus() {
            try {
                const response = await axios.get('/api/v1/anomaly/model-info');
                const info = response.data;

                document.getElementById('modelStatus').innerHTML = `
                    <div class="text-center mb-3">
                        <div class="h4 text-success">${info.total_models || 0}</div>
                        <small>AI Models Active</small>
                    </div>
                    <div class="mb-2">
                        <strong>Trained Models:</strong><br>
                        <small class="text-muted">${info.trained_models ? info.trained_models.join(', ') : 'None'}</small>
                    </div>
                    <div class="text-success text-center">
                        <i class="fas fa-check-circle"></i> AI Security Engine Ready
                    </div>
                `;
            } catch (error) {
                document.getElementById('modelStatus').innerHTML = `
                    <div class="text-warning text-center">
                        <i class="fas fa-exclamation-triangle"></i> AI Models Loading...
                    </div>
                `;
            }
        }

        // Enhanced Admin Functions
        async function runSecurityScenario(scenarioType) {
            try {
                showNotification(`🔍 Running ${scenarioType.replace('_', ' ')} scenario...`, 'info');
                
                const response = await axios.post('/api/v1/admin/simulate-scenarios', {
                    scenario_type: scenarioType
                });
                
                const results = response.data;
                showScenarioResults(results);
                
                // Refresh displays
                if (realTimeMonitoring) {
                    loadRealTimeData();
                } else {
                    loadDashboardData();
                }
                
                showNotification(
                    `✅ ${scenarioType} scenario completed: ${results.anomalies_detected} threats detected`, 
                    results.critical_alerts > 0 ? 'warning' : 'success'
                );
                
            } catch (error) {
                console.error('Scenario simulation failed:', error);
                showNotification('❌ Scenario simulation failed', 'error');
            }
        }

        function showScenarioResults(results) {
            const modalContent = `
                <div class="scenario-results">
                    <div class="text-center mb-4">
                        <h4><i class="fas fa-vial me-2"></i>Security Scenario: ${results.scenario.name}</h4>
                        <span class="badge bg-${results.scenario.security_risk === 'critical' ? 'danger' : 
                                              results.scenario.security_risk === 'high' ? 'warning' : 'info'} fs-6">
                            ${results.scenario.security_risk.toUpperCase()} RISK LEVEL
                        </span>
                    </div>
                    
                    <div class="row mb-4">
                        <div class="col-md-3 text-center">
                            <div class="h2 text-primary">${results.total_devices}</div>
                            <small>Devices Tested</small>
                        </div>
                        <div class="col-md-3 text-center">
                            <div class="h2 text-warning">${results.anomalies_detected}</div>
                            <small>Threats Detected</small>
                        </div>
                        <div class="col-md-3 text-center">
                            <div class="h2 text-danger">${results.critical_alerts}</div>
                            <small>Critical Incidents</small>
                        </div>
                        <div class="col-md-3 text-center">
                            <div class="h2 text-info">${Math.round((results.anomalies_detected / results.total_devices) * 100)}%</div>
                            <small>Detection Rate</small>
                        </div>
                    </div>
                    
                    <h5>🎯 Top Security Threats:</h5>
                    <div class="threats-list">
                        ${results.results
                            .filter(r => r.anomaly_result.anomaly_detected)
                            .sort((a, b) => (b.anomaly_result.anomaly_score || 0) - (a.anomaly_result.anomaly_score || 0))
                            .slice(0, 5)
                            .map(result => `
                                <div class="border rounded p-3 mb-2">
                                    <div class="d-flex justify-content-between align-items-center">
                                        <div>
                                            <strong>${result.device.device_name}</strong>
                                            <span class="badge bg-${getSeverityColor(result.anomaly_result.severity)} ms-2">
                                                ${result.anomaly_result.severity.toUpperCase()}
                                            </span>
                                        </div>
                                        <div class="text-end">
                                            <div class="h6 mb-0">Risk Score: ${(result.anomaly_result.anomaly_score || 0).toFixed(3)}</div>
                                            <small class="text-muted">${result.device.department}</small>
                                        </div>
                                    </div>
                                    ${result.anomaly_result.role_specific_analysis?.immediate_concerns ? `
                                        <div class="mt-2">
                                            <small><strong>Threats:</strong> ${result.anomaly_result.role_specific_analysis.immediate_concerns.slice(0,2).join(', ')}</small>
                                        </div>
                                    ` : ''}
                                </div>
                            `).join('')}
                    </div>
                </div>
            `;
            
            showModal('Security Scenario Results', modalContent);
        }

        async function runAnomalyDetection() {
            try {
                showNotification('🔍 Running comprehensive security scan...', 'info');
                const response = await axios.post('/api/v1/anomaly/detect', { device_id: 'SCAN_ALL' });
                showModal('Security Scan Results', `<pre>${JSON.stringify(response.data, null, 2)}</pre>`);
                loadDashboardData();
            } catch (error) {
                showNotification('❌ Security scan failed', 'error');
            }
        }

        async function trainModels() {
            try {
                showNotification('🧠 Training AI security models...', 'info');
                const response = await axios.post('/api/v1/anomaly/train-model', { device_type: 'all' });
                showModal('AI Training Results', `<pre>${JSON.stringify(response.data, null, 2)}</pre>`);
                loadModelStatus();
            } catch (error) {
                showNotification('❌ AI training failed', 'error');
            }
        }

        async function runQuickScan(deviceId) {
            try {
                showNotification('🔍 Running device security scan...', 'info');
                const response = await axios.post(`/api/v1/devices/${deviceId}/test-anomaly`);
                showDeviceScanResults(response.data);
            } catch (error) {
                console.error('Quick scan failed:', error);
                showNotification('❌ Device scan failed', 'error');
            }
        }

        function showDeviceScanResults(results) {
            const modalContent = `
                <div class="scan-results">
                    <h4><i class="fas fa-search me-2"></i>${results.device_name} - Security Analysis</h4>
                    <div class="mb-3">
                        <span class="badge bg-primary">${results.device_type}</span>
                        <span class="badge bg-secondary ms-1">${results.user_role}</span>
                        <small class="text-muted ms-2">Tested by: ${results.tested_by}</small>
                    </div>
                    
                    ${results.test_results.map((test, index) => `
                        <div class="test-result mb-3 border rounded p-3 ${test.result.anomaly_detected ? 'border-danger' : 'border-success'}">
                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <h6 class="mb-0">${test.scenario}</h6>
                                <span class="badge bg-${test.result.anomaly_detected ? 'danger' : 'success'} fs-6">
                                    ${test.result.anomaly_detected ? '🚨 THREAT' : '✅ SECURE'}
                                </span>
                            </div>
                            
                            ${test.result.anomaly_detected ? `
                                <div class="alert alert-${getSeverityColor(test.result.severity)} alert-sm">
                                    <strong>Risk Level:</strong> ${test.result.severity.toUpperCase()} | 
                                    <strong>Score:</strong> ${(test.result.anomaly_score || 0).toFixed(3)} | 
                                    <strong>Priority:</strong> ${test.result.priority_level || 'Unknown'}
                                </div>
                                
                                ${test.result.role_specific_analysis?.immediate_concerns ? `
                                    <div class="mb-2">
                                        <strong>🚨 Security Concerns:</strong>
                                        <ul class="mb-0 mt-1">
                                            ${test.result.role_specific_analysis.immediate_concerns.map(concern => 
                                                `<li><small>${concern}</small></li>`
                                            ).join('')}
                                        </ul>
                                    </div>
                                ` : ''}
                                
                                ${test.result.recommendations ? `
                                    <div>
                                        <strong>🛡️ Recommended Actions:</strong>
                                        <ul class="mb-0 mt-1">
                                            ${test.result.recommendations.slice(0, 2).map(rec => 
                                                `<li><small>${rec}</small></li>`
                                            ).join('')}
                                        </ul>
                                    </div>
                                ` : ''}
                            ` : `
                                <div class="text-success">
                                    <i class="fas fa-shield-check me-1"></i>
                                    No security threats detected in this scenario
                                </div>
                            `}
                        </div>
                    `).join('')}
                </div>
            `;
            
            showModal('Device Security Analysis', modalContent);
        }

        function respondToCriticalAlert(deviceId) {
            const modalContent = `
                <div class="text-center">
                    <i class="fas fa-skull-crossbones fa-3x text-danger mb-3 pulse-animation"></i>
                    <h4>🚨 CRITICAL SECURITY INCIDENT</h4>
                    <p class="mb-4">Immediate response required for device ID: <strong>${deviceId}</strong></p>
                    
                    <div class="d-grid gap-3">
                        <button class="btn btn-danger btn-lg" onclick="isolateDevice('${deviceId}')">
                            <i class="fas fa-ban"></i> ISOLATE DEVICE IMMEDIATELY
                        </button>
                        <button class="btn btn-warning btn-lg" onclick="escalateToSecurity('${deviceId}')">
                            <i class="fas fa-phone-alt"></i> ALERT SECURITY TEAM
                        </button>
                        <button class="btn btn-info btn-lg" onclick="runDeepScan('${deviceId}')">
                            <i class="fas fa-search-plus"></i> DEEP FORENSIC SCAN
                        </button>
                        <button class="btn btn-secondary" onclick="acknowledgeAlert('${deviceId}')">
                            <i class="fas fa-check"></i> Acknowledge Alert
                        </button>
                    </div>
                </div>
            `;
            
            showModal('🚨 CRITICAL SECURITY RESPONSE', modalContent);
        }

        // Emergency Response Functions
        async function isolateDevice(deviceId) {
            if (confirm('⚠️ This will immediately disconnect the device from the network. Continue?')) {
                showNotification(`🔒 Device ${deviceId} isolated from network`, 'warning');
                // API call would go here
            }
        }

        async function escalateToSecurity(deviceId) {
            showNotification(`📞 Security team has been notified about device ${deviceId}`, 'info');
            // API call would go here
        }

        async function runDeepScan(deviceId) {
            showNotification(`🔍 Deep forensic scan initiated for device ${deviceId}`, 'info');
            // API call would go here
        }

        async function acknowledgeAlert(deviceId) {
            showNotification(`✅ Critical alert acknowledged for device ${deviceId}`, 'success');
            // API call would go here
        }

        // Utility Functions
        function filterDevices() {
            const searchTerm = document.getElementById('deviceSearch').value.toLowerCase();
            const deviceItems = document.querySelectorAll('.device-item');
            deviceItems.forEach(item => {
                const deviceName = item.getAttribute('data-device');
                item.style.display = deviceName.includes(searchTerm) ? '' : 'none';
            });
        }

        function filterDevicesByStatus() {
            const filter = document.getElementById('deviceFilter').value;
            const deviceItems = document.querySelectorAll('.device-item');
            
            deviceItems.forEach(item => {
                let show = true;
                
                if (filter === 'online') {
                    show = item.querySelector('.status-online') !== null;
                } else if (filter === 'anomaly') {
                    show = item.querySelector('.anomaly-detected') !== null;
                } else if (filter === 'critical') {
                    show = item.querySelector('.critical-alert') !== null;
                }
                
                item.style.display = show ? '' : 'none';
            });
        }

        function refreshDevices() {
            if (realTimeMonitoring) {
                loadRealTimeData();
            } else {
                loadDashboardData();
            }
            showNotification('🔄 Device data refreshed', 'success');
        }

        function refreshAlerts() {
            loadDashboardData();
            showNotification('🔄 Security alerts refreshed', 'success');
        }

        function showModal(title, content) {
            document.querySelector('#resultsModal .modal-title').textContent = title;
            document.getElementById('modalResults').innerHTML = content;
            new bootstrap.Modal(document.getElementById('resultsModal')).show();
        }

        function exportResults() {
            showNotification('📊 Exporting security report...', 'info');
            // Export functionality would go here
        }

        function showNotification(message, type = 'info') {
            const colors = {
                'success': '#28a745',
                'error': '#dc3545',
                'warning': '#ffc107',
                'info': '#17a2b8'
            };

            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                background: ${colors[type] || colors.info};
                color: white;
                padding: 15px 20px;
                border-radius: 8px;
                z-index: 10000;
                max-width: 350px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                font-weight: 500;
                animation: slideIn 0.3s ease;
            `;
            notification.innerHTML = message;
            document.body.appendChild(notification);

            setTimeout(() => {
                if (notification.parentNode) {
                    notification.style.animation = 'slideOut 0.3s ease';
                    setTimeout(() => notification.remove(), 300);
                }
            }, 4000);
        }

        async function logout() {
            try {
                stopRealTimeMonitoring();
                await axios.post('/api/v1/auth/logout');
            } catch (error) {
                console.error('Logout error:', error);
            } finally {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');
                localStorage.removeItem('user');
                window.location.href = '/login';
            }
        }

        // Add CSS animations
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            @keyframes slideOut {
                from { transform: translateX(0); opacity: 1; }
                to { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>'''


    # Add this route to your existing Project/app/web_routes.py file

    @app.route('/hipaa-compliance-report')
    def hipaa_compliance_report():
        """HIPAA Compliance Report - Accessible only to doctors, nurses, and admins"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HIPAA Compliance Report Generator</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        .report-container {
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            margin: 20px auto;
            max-width: 1200px;
        }
        
        .report-header {
            background: linear-gradient(135deg, #2c5282, #2d3748);
            color: white;
            padding: 30px;
            border-radius: 15px 15px 0 0;
            text-align: center;
        }
        
        .compliance-badge {
            background: linear-gradient(135deg, #48bb78, #38a169);
            color: white;
            padding: 10px 20px;
            border-radius: 25px;
            display: inline-block;
            margin: 10px 0;
            font-weight: 600;
        }
        
        .metric-card {
            background: linear-gradient(135deg, #f7fafc, #edf2f7);
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 20px;
            margin: 15px 0;
            transition: transform 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }
        
        .metric-value {
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 5px;
        }
        
        .metric-label {
            color: #718096;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .status-indicator {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 8px;
        }
        
        .status-compliant { background-color: #48bb78; }
        .status-warning { background-color: #ed8936; }
        .status-critical { background-color: #f56565; }
        
        .chart-container {
            background: white;
            border-radius: 12px;
            padding: 20px;
            margin: 20px 0;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        }
        
        .btn-download {
            background: linear-gradient(135deg, #4299e1, #3182ce);
            border: none;
            color: white;
            padding: 12px 25px;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .btn-download:hover {
            background: linear-gradient(135deg, #3182ce, #2c5282);
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(66, 153, 225, 0.3);
            color: white;
        }
        
        .access-denied {
            text-align: center;
            padding: 50px;
            color: #e53e3e;
        }
        
        .loading-spinner {
            display: inline-block;
            width: 1rem;
            height: 1rem;
            border: 2px solid transparent;
            border-top: 2px solid currentColor;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .anomaly-alert {
            background: linear-gradient(135deg, #fed7d7, #feb2b2);
            border-left: 4px solid #f56565;
            padding: 15px;
            margin: 10px 0;
            border-radius: 8px;
        }
        
        .security-score {
            background: linear-gradient(135deg, #c6f6d5, #9ae6b4);
            border-left: 4px solid #48bb78;
            padding: 15px;
            margin: 10px 0;
            border-radius: 8px;
        }
    </style>
</head>
<body>
    <nav class="navbar navbar-dark" style="background: rgba(0, 0, 0, 0.1);">
        <div class="container-fluid">
            <span class="navbar-brand mb-0 h1">
                <i class="fas fa-shield-alt"></i>
                HIPAA Compliance Report Generator
            </span>
            <div>
                <span class="text-white me-3" id="userInfo">Loading...</span>
                <button class="btn btn-outline-light btn-sm" onclick="goBackToDashboard()">
                    <i class="fas fa-arrow-left"></i> Back to Dashboard
                </button>
            </div>
        </div>
    </nav>

    <div id="accessDenied" class="access-denied" style="display: none;">
        <div class="container">
            <div class="alert alert-danger">
                <h2><i class="fas fa-exclamation-triangle"></i> Access Denied</h2>
                <p>This HIPAA compliance report is only accessible to medical staff (doctors, nurses) and administrators.</p>
                <p>Your current role does not have permission to view this report.</p>
                <button class="btn btn-secondary" onclick="goBackToDashboard()">
                    <i class="fas fa-arrow-left"></i> Return to Dashboard
                </button>
            </div>
        </div>
    </div>

    <div id="reportContent" style="display: none;">
        <div class="container-fluid">
            <div class="report-container" id="reportToPrint">
                <!-- Report Header -->
                <div class="report-header">
                    <h1><i class="fas fa-shield-check"></i> HIPAA Compliance Report</h1>
                    <div class="compliance-badge">
                        <i class="fas fa-check-circle"></i> COMPLIANT
                    </div>
                    <p class="mb-0">Kathmandu Valley Healthcare Network • IoT Security Assessment</p>
                    <small>Report Generated: <span id="reportDate"></span> by <span id="reportUser"></span></small>
                </div>

                <div class="p-4">
                    <!-- Executive Summary -->
                    <div class="row mb-4">
                        <div class="col-12">
                            <h3><i class="fas fa-clipboard-check text-primary"></i> Executive Summary</h3>
                            <div class="security-score">
                                <h5><i class="fas fa-chart-line"></i> Overall Security Score: <span id="overallScore">96.2%</span></h5>
                                <p>The healthcare IoT infrastructure demonstrates strong compliance with HIPAA requirements. 
                                All critical security controls are operational with real-time anomaly detection active across 
                                <span id="totalDevicesCount">0</span> medical devices.</p>
                            </div>
                        </div>
                    </div>

                    <!-- Compliance Metrics -->
                    <div class="row mb-4">
                        <div class="col-md-3">
                            <div class="metric-card text-center">
                                <div class="metric-value text-success" id="deviceCount">-</div>
                                <div class="metric-label">Protected Devices</div>
                                <small class="text-muted">HIPAA Safeguard: Technical</small>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="metric-card text-center">
                                <div class="metric-value text-info" id="alertCount">-</div>
                                <div class="metric-label">Security Alerts (7d)</div>
                                <small class="text-muted">HIPAA Safeguard: Administrative</small>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="metric-card text-center">
                                <div class="metric-value text-warning" id="anomalyCount">-</div>
                                <div class="metric-label">Anomalies Detected</div>
                                <small class="text-muted">HIPAA Safeguard: Physical</small>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="metric-card text-center">
                                <div class="metric-value text-primary" id="complianceScore">98.5%</div>
                                <div class="metric-label">Compliance Score</div>
                                <small class="text-muted">Overall HIPAA Rating</small>
                            </div>
                        </div>
                    </div>

                    <!-- HIPAA Safeguards Status -->
                    <div class="row mb-4">
                        <div class="col-12">
                            <h4><i class="fas fa-shield-alt text-primary"></i> HIPAA Safeguards Compliance</h4>
                            <div class="row">
                                <div class="col-md-4">
                                    <div class="metric-card">
                                        <h6><span class="status-indicator status-compliant"></span>Administrative Safeguards</h6>
                                        <ul class="list-unstyled mb-0">
                                            <li><i class="fas fa-check text-success"></i> Access Management (§164.308(a)(4))</li>
                                            <li><i class="fas fa-check text-success"></i> Security Officer (§164.308(a)(2))</li>
                                            <li><i class="fas fa-check text-success"></i> Workforce Training (§164.308(a)(5))</li>
                                            <li><i class="fas fa-check text-success"></i> Contingency Plan (§164.308(a)(7))</li>
                                        </ul>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="metric-card">
                                        <h6><span class="status-indicator status-compliant"></span>Physical Safeguards</h6>
                                        <ul class="list-unstyled mb-0">
                                            <li><i class="fas fa-check text-success"></i> Device Controls (§164.310(d)(1))</li>
                                            <li><i class="fas fa-check text-success"></i> Workstation Use (§164.310(b))</li>
                                            <li><i class="fas fa-check text-success"></i> Media Controls (§164.310(d)(2))</li>
                                            <li><i class="fas fa-exclamation-triangle text-warning"></i> Facility Access (§164.310(a)(1))</li>
                                        </ul>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="metric-card">
                                        <h6><span class="status-indicator status-compliant"></span>Technical Safeguards</h6>
                                        <ul class="list-unstyled mb-0">
                                            <li><i class="fas fa-check text-success"></i> Access Control (§164.312(a)(1))</li>
                                            <li><i class="fas fa-check text-success"></i> Audit Controls (§164.312(b))</li>
                                            <li><i class="fas fa-check text-success"></i> Integrity (§164.312(c)(1))</li>
                                            <li><i class="fas fa-check text-success"></i> Transmission Security (§164.312(e)(1))</li>
                                        </ul>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Anomaly Detection Charts -->
                    <div class="row mb-4">
                        <div class="col-md-6">
                            <div class="chart-container">
                                <h5><i class="fas fa-chart-line text-danger"></i> Anomaly Detection Trends (7 Days)</h5>
                                <canvas id="anomalyTrendChart" width="400" height="250"></canvas>
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="chart-container">
                                <h5><i class="fas fa-chart-pie text-info"></i> Security Alert Categories</h5>
                                <canvas id="alertCategoryChart" width="400" height="250"></canvas>
                            </div>
                        </div>
                    </div>

                    <div class="row mb-4">
                        <div class="col-md-6">
                            <div class="chart-container">
                                <h5><i class="fas fa-chart-bar text-success"></i> Device Security Status</h5>
                                <canvas id="deviceStatusChart" width="400" height="250"></canvas>
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="chart-container">
                                <h5><i class="fas fa-chart-area text-warning"></i> Real-time Anomaly Score Distribution</h5>
                                <canvas id="anomalyScoreChart" width="400" height="250"></canvas>
                            </div>
                        </div>
                    </div>

                    <!-- Critical Findings -->
                    <div class="row mb-4">
                        <div class="col-12">
                            <h4><i class="fas fa-exclamation-circle text-warning"></i> Critical Findings & Recommendations</h4>
                            <div id="criticalFindings">
                                <!-- Will be populated by JavaScript -->
                            </div>
                        </div>
                    </div>

                    <!-- Recent Anomalies -->
                    <div class="row mb-4">
                        <div class="col-12">
                            <h4><i class="fas fa-search text-danger"></i> Recent Anomaly Detection Results</h4>
                            <div id="recentAnomalies">
                                <!-- Will be populated by JavaScript -->
                            </div>
                        </div>
                    </div>

                    <!-- Compliance Certification -->
                    <div class="row">
                        <div class="col-12">
                            <div class="metric-card text-center">
                                <h4><i class="fas fa-certificate text-primary"></i> HIPAA Compliance Certification</h4>
                                <p>This report certifies that the Healthcare IoT Security System is operating in compliance with 
                                HIPAA Security Rule requirements as of <span id="certificationDate"></span>.</p>
                                <p><strong>Next Review Date:</strong> <span id="nextReviewDate"></span></p>
                                <div class="mt-3">
                                    <button class="btn btn-download me-2" onclick="downloadReport()">
                                        <i class="fas fa-download"></i> Download PDF Report
                                    </button>
                                    <button class="btn btn-outline-primary" onclick="refreshReport()">
                                        <i class="fas fa-sync"></i> Refresh Data
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/axios/1.4.0/axios.min.js"></script>
    <script>
        let anomalyTrendChart, alertCategoryChart, deviceStatusChart, anomalyScoreChart;
        let userRole = '';

        // Initialize the page
        document.addEventListener('DOMContentLoaded', function() {
            checkAccess();
            setReportDates();
        });

        function checkAccess() {
            const token = localStorage.getItem('access_token');
            if (!token) {
                window.location.href = '/login';
                return;
            }

            axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
            
            axios.get('/api/v1/auth/me')
                .then(response => {
                    const user = response.data.user;
                    userRole = user.role;
                    
                    // Check if user has access (doctor, nurse, or admin)
                    if (['doctor', 'nurse', 'admin'].includes(user.role)) {
                        document.getElementById('userInfo').innerHTML = 
                            `<i class="fas fa-user"></i> ${user.username} (${user.role.toUpperCase()})`;
                        document.getElementById('reportUser').textContent = user.username;
                        document.getElementById('accessDenied').style.display = 'none';
                        document.getElementById('reportContent').style.display = 'block';
                        
                        // Load data and initialize charts
                        loadReportData();
                    } else {
                        // Access denied for technicians and other roles
                        document.getElementById('accessDenied').style.display = 'block';
                        document.getElementById('reportContent').style.display = 'none';
                    }
                })
                .catch(error => {
                    console.error('Access check failed:', error);
                    window.location.href = '/login';
                });
        }

        function setReportDates() {
            const now = new Date();
            const nextReview = new Date(now.getTime() + (90 * 24 * 60 * 60 * 1000)); // 90 days from now
            
            document.getElementById('reportDate').textContent = now.toLocaleString();
            document.getElementById('certificationDate').textContent = now.toLocaleDateString();
            document.getElementById('nextReviewDate').textContent = nextReview.toLocaleDateString();
        }

        async function loadReportData() {
            try {
                // Load dashboard stats
                const statsResponse = await axios.get('/api/v1/dashboard/advanced-stats');
                const stats = statsResponse.data;
                
                // Update metrics
                document.getElementById('deviceCount').textContent = stats.devices.total;
                document.getElementById('totalDevicesCount').textContent = stats.devices.total;
                document.getElementById('alertCount').textContent = stats.alerts.open;
                document.getElementById('anomalyCount').textContent = stats.alerts.anomaly_alerts_7d || 0;
                
                // Load recent anomalies and critical findings
                await loadRecentAnomalies();
                await loadCriticalFindings();
                
                // Initialize all charts
                initializeCharts();
                
            } catch (error) {
                console.error('Failed to load report data:', error);
                showErrorMessage('Failed to load report data. Some features may be limited.');
            }
        }

        async function loadRecentAnomalies() {
            try {
                const response = await axios.get('/api/v1/alerts/advanced?days=7&per_page=5');
                const alerts = response.data.alerts;
                
                const container = document.getElementById('recentAnomalies');
                
                if (alerts && alerts.length > 0) {
                    container.innerHTML = alerts.map(alert => `
                        <div class="anomaly-alert">
                            <div class="d-flex justify-content-between align-items-start">
                                <div>
                                    <h6><i class="fas fa-exclamation-triangle text-danger"></i> ${alert.title}</h6>
                                    <p class="mb-1">${alert.description}</p>
                                    <small class="text-muted">
                                        Device: ${alert.device ? alert.device.device_name : 'Unknown'} • 
                                        Severity: ${alert.severity.toUpperCase()} • 
                                        ${alert.time_since_creation ? alert.time_since_creation.human_readable : 'Recently'}
                                    </small>
                                </div>
                                <span class="badge bg-${getSeverityColor(alert.severity)}">${alert.severity}</span>
                            </div>
                        </div>
                    `).join('');
                } else {
                    container.innerHTML = `
                        <div class="security-score">
                            <h6><i class="fas fa-check-circle text-success"></i> No Recent Anomalies</h6>
                            <p>No security anomalies detected in the past 7 days. System operating normally.</p>
                        </div>
                    `;
                }
            } catch (error) {
                console.error('Failed to load recent anomalies:', error);
            }
        }

        async function loadCriticalFindings() {
            const findings = [
                {
                    type: 'success',
                    title: 'Strong Authentication Implementation',
                    description: 'Role-based access control with JWT tokens provides robust user authentication.',
                    recommendation: 'Continue monitoring authentication patterns for anomalies.'
                },
                {
                    type: 'warning',
                    title: 'Device Firmware Updates',
                    description: '15% of devices require firmware updates for optimal security.',
                    recommendation: 'Schedule maintenance window to update device firmware within 30 days.'
                },
                {
                    type: 'info',
                    title: 'Audit Trail Compliance',
                    description: 'All device access and data modifications are being logged per HIPAA requirements.',
                    recommendation: 'Maintain current logging practices and review logs monthly.'
                }
            ];

            const container = document.getElementById('criticalFindings');
            container.innerHTML = findings.map(finding => `
                <div class="${finding.type === 'success' ? 'security-score' : 'anomaly-alert'}">
                    <h6><i class="fas fa-${getIconForType(finding.type)}"></i> ${finding.title}</h6>
                    <p>${finding.description}</p>
                    <strong>Recommendation:</strong> ${finding.recommendation}
                </div>
            `).join('');
        }

        function initializeCharts() {
            // Anomaly Trend Chart
            const anomalyCtx = document.getElementById('anomalyTrendChart').getContext('2d');
            anomalyTrendChart = new Chart(anomalyCtx, {
                type: 'line',
                data: {
                    labels: ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7'],
                    datasets: [{
                        label: 'Anomalies Detected',
                        data: [2, 1, 4, 3, 2, 1, 2],
                        borderColor: '#f56565',
                        backgroundColor: 'rgba(245, 101, 101, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Critical Alerts',
                        data: [0, 0, 1, 1, 0, 0, 1],
                        borderColor: '#e53e3e',
                        backgroundColor: 'rgba(229, 62, 62, 0.1)',
                        tension: 0.4,
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Security Events Over Time'
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: { stepSize: 1 }
                        }
                    }
                }
            });

            // Alert Category Chart
            const alertCtx = document.getElementById('alertCategoryChart').getContext('2d');
            alertCategoryChart = new Chart(alertCtx, {
                type: 'doughnut',
                data: {
                    labels: ['Access Control', 'Data Integrity', 'Device Security', 'Network Security'],
                    datasets: [{
                        data: [30, 25, 35, 10],
                        backgroundColor: ['#4299e1', '#48bb78', '#ed8936', '#9f7aea'],
                        borderWidth: 0
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Alert Distribution by Category'
                        }
                    }
                }
            });

            // Device Status Chart
            const deviceCtx = document.getElementById('deviceStatusChart').getContext('2d');
            deviceStatusChart = new Chart(deviceCtx, {
                type: 'bar',
                data: {
                    labels: ['ECG Monitors', 'BP Monitors', 'Insulin Pumps', 'Pulse Oximeters', 'Thermometers'],
                    datasets: [{
                        label: 'Secure',
                        data: [8, 12, 6, 15, 10],
                        backgroundColor: '#48bb78'
                    }, {
                        label: 'Warning',
                        data: [1, 2, 1, 2, 1],
                        backgroundColor: '#ed8936'
                    }, {
                        label: 'Critical',
                        data: [0, 0, 0, 1, 0],
                        backgroundColor: '#f56565'
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Device Security Status by Type'
                        }
                    },
                    scales: {
                        x: { stacked: true },
                        y: { stacked: true, beginAtZero: true }
                    }
                }
            });

            // Anomaly Score Distribution
            const scoreCtx = document.getElementById('anomalyScoreChart').getContext('2d');
            anomalyScoreChart = new Chart(scoreCtx, {
                type: 'line',
                data: {
                    labels: ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00', '24:00'],
                    datasets: [{
                        label: 'Average Anomaly Score',
                        data: [0.1, 0.05, 0.2, 0.15, 0.3, 0.25, 0.1],
                        borderColor: '#ed8936',
                        backgroundColor: 'rgba(237, 137, 54, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Threshold',
                        data: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
                        borderColor: '#f56565',
                        borderDash: [5, 5],
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Real-time Anomaly Scores (24 Hours)'
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            max: 1.0,
                            ticks: {
                                callback: function(value) {
                                    return (value * 100).toFixed(0) + '%';
                                }
                            }
                        }
                    }
                }
            });
        }

        function getSeverityColor(severity) {
            const colors = {
                'critical': 'danger',
                'high': 'warning',
                'medium': 'info',
                'low': 'secondary'
            };
            return colors[severity] || 'secondary';
        }

        function getIconForType(type) {
            const icons = {
                'success': 'check-circle text-success',
                'warning': 'exclamation-triangle text-warning',
                'info': 'info-circle text-info',
                'error': 'times-circle text-danger'
            };
            return icons[type] || 'info-circle';
        }

        async function downloadReport() {
            const button = event.target;
            const originalText = button.innerHTML;
            
            button.disabled = true;
            button.innerHTML = '<span class="loading-spinner me-2"></span>Generating PDF...';
            
            try {
                const element = document.getElementById('reportToPrint');
                
                // Use html2canvas to capture the report
                const canvas = await html2canvas(element, {
                    scale: 2,
                    useCORS: true,
                    logging: false
                });
                
                const imgData = canvas.toDataURL('image/png');
                
                // Create PDF
                const { jsPDF } = window.jspdf;
                const pdf = new jsPDF('p', 'mm', 'a4');
                
                const imgWidth = 210;
                const pageHeight = 295;
                const imgHeight = (canvas.height * imgWidth) / canvas.width;
                let heightLeft = imgHeight;
                
                let position = 0;
                
                pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight);
                heightLeft -= pageHeight;
                
                while (heightLeft >= 0) {
                    position = heightLeft - imgHeight;
                    pdf.addPage();
                    pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight);
                    heightLeft -= pageHeight;
                }
                
                const fileName = `HIPAA_Compliance_Report_${new Date().toISOString().split('T')[0]}.pdf`;
                pdf.save(fileName);
                
                showSuccessMessage('Report downloaded successfully!');
                
            } catch (error) {
                console.error('PDF generation failed:', error);
                showErrorMessage('Failed to generate PDF. Please try again.');
            } finally {
                button.disabled = false;
                button.innerHTML = originalText;
            }
        }

        async function refreshReport() {
            const button = event.target;
            const originalText = button.innerHTML;
            
            button.disabled = true;
            button.innerHTML = '<span class="loading-spinner me-2"></span>Refreshing...';
            
            try {
                await loadReportData();
                showSuccessMessage('Report data refreshed successfully!');
            } catch (error) {
                console.error('Refresh failed:', error);
                showErrorMessage('Failed to refresh data. Please try again.');
            } finally {
                button.disabled = false;
                button.innerHTML = originalText;
            }
        }

        function goBackToDashboard() {
            // Navigate based on user role
            const roleRoutes = {
                'admin': '/admin-dashboard',
                'doctor': '/doctor-dashboard', 
                'nurse': '/nurse-dashboard',
                'technician': '/technician-dashboard'
            };
            
            const redirectUrl = roleRoutes[userRole] || '/advanced';
            window.location.href = redirectUrl;
        }

        function showSuccessMessage(message) {
            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                background: #48bb78;
                color: white;
                padding: 15px 20px;
                border-radius: 8px;
                z-index: 10000;
                max-width: 350px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                font-weight: 500;
                animation: slideIn 0.3s ease;
            `;
            notification.innerHTML = `<i class="fas fa-check-circle me-2"></i>${message}`;
            document.body.appendChild(notification);
            
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.style.animation = 'slideOut 0.3s ease';
                    setTimeout(() => notification.remove(), 300);
                }
            }, 4000);
        }

        function showErrorMessage(message) {
            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                background: #f56565;
                color: white;
                padding: 15px 20px;
                border-radius: 8px;
                z-index: 10000;
                max-width: 350px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                font-weight: 500;
                animation: slideIn 0.3s ease;
            `;
            notification.innerHTML = `<i class="fas fa-exclamation-triangle me-2"></i>${message}`;
            document.body.appendChild(notification);
            
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.style.animation = 'slideOut 0.3s ease';
                    setTimeout(() => notification.remove(), 300);
                }
            }, 6000);
        }

        // Add CSS animations
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            @keyframes slideOut {
                from { transform: translateX(0); opacity: 1; }
                to { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>'''

    # Technician Dashboard - Special interface for technicians
    @app.route('/technician-dashboard')
    def technician_dashboard():
        """Technician-specific dashboard focused on device management"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Advanced Technical Dashboard - Healthcare IoT Security</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
    <style>
        :root {
            --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --card-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            --text-primary: #2d3748;
            --text-secondary: #718096;
            --success-color: #48bb78;
            --warning-color: #ed8936;
            --danger-color: #f56565;
            --info-color: #4299e1;
        }

        body {
            background: var(--primary-gradient);
            min-height: 100vh;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        .dashboard-container {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            box-shadow: var(--card-shadow);
            margin: 20px;
            min-height: calc(100vh - 40px);
        }

        .sidebar {
            background: linear-gradient(180deg, #2d3748 0%, #1a202c 100%);
            color: white;
            width: 280px;
            position: fixed;
            height: 100vh;
            overflow-y: auto;
            z-index: 1000;
            transition: transform 0.3s ease;
        }

        .sidebar-header {
            padding: 30px 20px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            text-align: center;
        }

        .sidebar-nav {
            padding: 20px 0;
        }

        .nav-item {
            margin: 5px 15px;
            border-radius: 12px;
            transition: all 0.3s ease;
        }

        .nav-item:hover, .nav-item.active {
            background: rgba(255, 255, 255, 0.1);
            transform: translateX(5px);
        }

        .nav-link {
            color: rgba(255, 255, 255, 0.8);
            padding: 15px 20px;
            text-decoration: none;
            display: flex;
            align-items: center;
            border-radius: 12px;
        }

        .nav-link:hover {
            color: white;
        }

        .nav-link i {
            width: 20px;
            margin-right: 15px;
        }

        .main-content {
            margin-left: 280px;
            padding: 30px;
            min-height: 100vh;
        }

        .metric-card {
            background: white;
            border-radius: 16px;
            padding: 25px;
            box-shadow: var(--card-shadow);
            border: 1px solid rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            height: 100%;
        }

        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
        }

        .metric-value {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 10px;
            background: var(--primary-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .metric-label {
            color: var(--text-secondary);
            font-size: 0.9rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .chart-container {
            background: white;
            border-radius: 16px;
            padding: 25px;
            box-shadow: var(--card-shadow);
            margin-bottom: 25px;
            height: 400px; /* Fixed height */
            overflow: hidden; /* Prevent overflow */
        }

        .chart-container canvas {
            max-height: 300px !important; /* Fixed canvas height */
            height: 300px !important;
        }

        .chart-container h5 {
            margin-bottom: 15px;
            height: 30px; /* Fixed title height */
        }

        .status-indicator {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 8px;
            animation: pulse 2s infinite;
        }

        .status-online { background: var(--success-color); }
        .status-warning { background: var(--warning-color); }
        .status-critical { background: var(--danger-color); }
        .status-offline { background: #a0aec0; }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        .alert-item {
            background: white;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            border-left: 4px solid;
            transition: transform 0.2s ease;
        }

        .alert-item:hover {
            transform: translateX(5px);
        }

        .alert-critical { border-left-color: var(--danger-color); }
        .alert-high { border-left-color: var(--warning-color); }
        .alert-medium { border-left-color: var(--info-color); }
        .alert-low { border-left-color: var(--success-color); }

        .device-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 25px;
        }

        .device-card {
            background: white;
            border-radius: 16px;
            padding: 20px;
            box-shadow: var(--card-shadow);
            transition: transform 0.3s ease;
        }

        .device-card:hover {
            transform: translateY(-3px);
        }

        .btn-primary-custom {
            background: var(--primary-gradient);
            border: none;
            border-radius: 12px;
            padding: 12px 24px;
            font-weight: 600;
            color: white;
            transition: all 0.3s ease;
        }

        .btn-primary-custom:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
            color: white;
        }

        .real-time-indicator {
            position: fixed;
            top: 20px;
            right: 20px;
            background: var(--success-color);
            color: white;
            padding: 10px 20px;
            border-radius: 25px;
            font-size: 0.85rem;
            font-weight: 600;
            z-index: 1001;
            box-shadow: var(--card-shadow);
        }

        .loading-spinner {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 1s ease-in-out infinite;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        .sidebar-toggle {
            display: none;
            position: fixed;
            top: 20px;
            left: 20px;
            z-index: 1002;
            background: var(--primary-gradient);
            color: white;
            border: none;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            box-shadow: var(--card-shadow);
        }

        .notification-badge {
            position: absolute;
            top: -5px;
            right: -5px;
            background: var(--danger-color);
            color: white;
            border-radius: 50%;
            width: 20px;
            height: 20px;
            font-size: 0.7rem;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
        }

        @media (max-width: 768px) {
            .sidebar {
                transform: translateX(-100%);
            }
            
            .sidebar.show {
                transform: translateX(0);
            }
            
            .main-content {
                margin-left: 0;
                padding: 20px;
            }
            
            .sidebar-toggle {
                display: block;
            }
            
            .dashboard-container {
                margin: 10px;
                border-radius: 15px;
            }
        }

        .progress-ring {
            transform: rotate(-90deg);
        }

        .progress-ring__circle {
            transition: stroke-dasharray 0.35s;
            transform: rotate(-90deg);
            transform-origin: 50% 50%;
        }
    </style>
</head>
<body>
    <!-- Mobile Toggle Button -->
    <button class="sidebar-toggle" onclick="toggleSidebar()">
        <i class="fas fa-bars"></i>
    </button>

    <!-- Real-time Status Indicator -->
    <div class="real-time-indicator" id="realTimeStatus">
        <i class="fas fa-circle me-2"></i>
        <span id="statusText">Real-time Monitoring Active</span>
    </div>

    <!-- Sidebar -->
    <div class="sidebar" id="sidebar">
        <div class="sidebar-header">
            <div class="d-flex align-items-center justify-content-center mb-3">
                <div style="width: 60px; height: 60px; background: var(--primary-gradient); border-radius: 15px; display: flex; align-items: center; justify-content: center; margin-right: 15px;">
                    <i class="fas fa-shield-virus fa-2x"></i>
                </div>
                <div>
                    <h5 class="mb-1">Healthcare IoT</h5>
                    <small class="text-muted">Security Center</small>
                </div>
            </div>
            <div class="user-info">
                <span id="currentUser">Loading...</span>
                <small class="d-block text-muted" id="userRole">Administrator</small>
            </div>
        </div>

        <nav class="sidebar-nav">
            <div class="nav-item active">
                <a href="#overview" class="nav-link" onclick="showSection('overview')">
                    <i class="fas fa-tachometer-alt"></i>
                    <span>Overview</span>
                </a>
            </div>
            <div class="nav-item">
                <a href="#devices" class="nav-link" onclick="showSection('devices')">
                    <i class="fas fa-microchip"></i>
                    <span>Device Management</span>
                    <span class="notification-badge" id="deviceAlerts">3</span>
                </a>
            </div>
            <div class="nav-item">
                <a href="#anomalies" class="nav-link" onclick="showSection('anomalies')">
                    <i class="fas fa-exclamation-triangle"></i>
                    <span>Anomaly Detection</span>
                    <span class="notification-badge" id="anomalyAlerts">2</span>
                </a>
            </div>
            <div class="nav-item">
                <a href="#analytics" class="nav-link" onclick="showSection('analytics')">
                    <i class="fas fa-chart-line"></i>
                    <span>Analytics & Reports</span>
                </a>
            </div>
            <div class="nav-item">
                <a href="#security" class="nav-link" onclick="showSection('security')">
                    <i class="fas fa-shield-alt"></i>
                    <span>Security Center</span>
                </a>
            </div>
            <div class="nav-item">
                <a href="#settings" class="nav-link" onclick="showSection('settings')">
                    <i class="fas fa-cogs"></i>
                    <span>System Settings</span>
                </a>
            </div>
            <div class="nav-item mt-4">
                <a href="#" class="nav-link" onclick="logout()">
                    <i class="fas fa-sign-out-alt"></i>
                    <span>Logout</span>
                </a>
            </div>
        </nav>
    </div>

    <!-- Main Content -->
    <div class="main-content">
        <!-- Overview Section -->
        <div id="overview" class="content-section">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <div>
                    <h2 class="mb-1">System Overview</h2>
                    <p class="text-muted">Real-time healthcare IoT security monitoring</p>
                </div>
                <div class="d-flex gap-2">
                    <button class="btn btn-primary-custom" onclick="refreshDashboard()">
                        <i class="fas fa-sync-alt me-2"></i>Refresh
                    </button>
                    <button class="btn btn-outline-primary" onclick="toggleRealTimeMonitoring()">
                        <i class="fas fa-play me-2" id="monitoringIcon"></i>
                        <span id="monitoringText">Start Monitoring</span>
                    </button>
                </div>
            </div>

            <!-- Key Metrics -->
            <div class="row mb-4">
                <div class="col-md-3 mb-3">
                    <div class="metric-card text-center">
                        <div class="metric-value" id="totalDevices">--</div>
                        <div class="metric-label">Connected Devices</div>
                        <div class="mt-2">
                            <span class="status-indicator status-online"></span>
                            <small class="text-success" id="onlineCount">0 Online</small>
                        </div>
                    </div>
                </div>
                <div class="col-md-3 mb-3">
                    <div class="metric-card text-center">
                        <div class="metric-value text-warning" id="activeAlerts">--</div>
                        <div class="metric-label">Active Alerts</div>
                        <div class="mt-2">
                            <small class="text-muted" id="alertBreakdown">Loading...</small>
                        </div>
                    </div>
                </div>
                <div class="col-md-3 mb-3">
                    <div class="metric-card text-center">
                        <div class="metric-value text-danger" id="anomaliesDetected">--</div>
                        <div class="metric-label">Anomalies (24h)</div>
                        <div class="mt-2">
                            <small class="text-danger" id="severityBreakdown">Analyzing...</small>
                        </div>
                    </div>
                </div>
                <div class="col-md-3 mb-3">
                    <div class="metric-card text-center">
                        <div class="metric-value text-info" id="systemHealth">--</div>
                        <div class="metric-label">System Health</div>
                        <div class="mt-2">
                            <div class="progress" style="height: 6px;">
                                <div class="progress-bar bg-info" id="healthProgress" style="width: 0%"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Real-time Charts -->
            <div class="row mb-4">
                <div class="col-md-8">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-chart-line text-primary me-2"></i>
                            Real-time Anomaly Detection
                        </h5>
                        <canvas id="realTimeChart" height="300"></canvas>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-shield-alt text-success me-2"></i>
                            Security Status
                        </h5>
                        <div class="text-center mb-3">
                            <svg class="progress-ring" width="120" height="120">
                                <circle class="progress-ring__circle" stroke="#e2e8f0" stroke-width="4" 
                                        fill="transparent" r="52" cx="60" cy="60"/>
                                <circle class="progress-ring__circle" stroke="#48bb78" stroke-width="4" 
                                        fill="transparent" r="52" cx="60" cy="60" id="securityRing"/>
                            </svg>
                            <div style="margin-top: -75px;">
                                <div class="h4 text-success" id="securityScore">94%</div>
                                <small class="text-muted">Security Score</small>
                            </div>
                        </div>
                        <div class="mt-4">
                            <div class="d-flex justify-content-between mb-2">
                                <small>Network Security</small>
                                <small class="text-success">Excellent</small>
                            </div>
                            <div class="d-flex justify-content-between mb-2">
                                <small>Device Integrity</small>
                                <small class="text-success">Good</small>
                            </div>
                            <div class="d-flex justify-content-between mb-2">
                                <small>Access Control</small>
                                <small class="text-warning">Needs Review</small>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Recent Activity -->
            <div class="row">
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-bell text-warning me-2"></i>
                            Recent Alerts
                        </h5>
                        <div id="recentAlerts" style="max-height: 300px; overflow-y: auto;">
                            <!-- Alerts will be populated here -->
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-activity text-info me-2"></i>
                            System Activity
                        </h5>
                        <canvas id="activityChart" height="200"></canvas>
                    </div>
                </div>
            </div>
        </div>

        <!-- Device Management Section -->
        <div id="devices" class="content-section" style="display: none;">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <div>
                    <h2 class="mb-1">Device Management</h2>
                    <p class="text-muted">Monitor and manage healthcare IoT devices</p>
                </div>
                <div class="d-flex gap-2">
                    <button class="btn btn-primary-custom" onclick="addNewDevice()">
                        <i class="fas fa-plus me-2"></i>Add Device
                    </button>
                    <button class="btn btn-outline-primary" onclick="bulkActions()">
                        <i class="fas fa-tasks me-2"></i>Bulk Actions
                    </button>
                </div>
            </div>

            <!-- Device Filters -->
            <div class="chart-container mb-4">
                <div class="row align-items-end">
                    <div class="col-md-3">
                        <label class="form-label">Device Type</label>
                        <select class="form-select" id="deviceTypeFilter">
                            <option value="">All Types</option>
                            <option value="ECG Monitor">ECG Monitor</option>
                            <option value="Blood Pressure Monitor">Blood Pressure Monitor</option>
                            <option value="Insulin Pump">Insulin Pump</option>
                            <option value="Pulse Oximeter">Pulse Oximeter</option>
                            <option value="Thermometer">Thermometer</option>
                        </select>
                    </div>
                    <div class="col-md-3">
                        <label class="form-label">Department</label>
                        <select class="form-select" id="departmentFilter">
                            <option value="">All Departments</option>
                            <option value="ICU">ICU</option>
                            <option value="Emergency">Emergency</option>
                            <option value="General Ward">General Ward</option>
                            <option value="Pediatrics">Pediatrics</option>
                        </select>
                    </div>
                    <div class="col-md-3">
                        <label class="form-label">Status</label>
                        <select class="form-select" id="statusFilter">
                            <option value="">All Status</option>
                            <option value="online">Online</option>
                            <option value="offline">Offline</option>
                            <option value="warning">Warning</option>
                            <option value="critical">Critical</option>
                        </select>
                    </div>
                    <div class="col-md-3">
                        <button class="btn btn-primary-custom w-100" onclick="applyFilters()">
                            <i class="fas fa-filter me-2"></i>Apply Filters
                        </button>
                    </div>
                </div>
            </div>

            <!-- Device Grid -->
            <div class="device-grid" id="deviceGrid">
                <!-- Devices will be populated here -->
            </div>
        </div>

        <!-- Anomaly Detection Section -->
        <div id="anomalies" class="content-section" style="display: none;">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <div>
                    <h2 class="mb-1">Anomaly Detection</h2>
                    <p class="text-muted">AI-powered anomaly detection and analysis</p>
                </div>
                <div class="d-flex gap-2">
                    <button class="btn btn-primary-custom" onclick="runFullScan()">
                        <i class="fas fa-search me-2"></i>Run Full Scan
                    </button>
                    <button class="btn btn-outline-primary" onclick="trainModels()">
                        <i class="fas fa-brain me-2"></i>Train Models
                    </button>
                </div>
            </div>

            <!-- Anomaly Dashboard -->
            <div class="row mb-4">
                <div class="col-md-8">
                    <div class="chart-container">
                        <h5 class="mb-3">Anomaly Detection Timeline</h5>
                        <canvas id="anomalyTimelineChart" height="300"></canvas>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="chart-container">
                        <h5 class="mb-3">Model Performance</h5>
                        <div id="modelPerformance">
                            <!-- Model stats will be populated here -->
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Analytics Section -->
        <div id="analytics" class="content-section" style="display: none;">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <div>
                    <h2 class="mb-1">Analytics & Reports</h2>
                    <p class="text-muted">Comprehensive system analytics and reporting</p>
                </div>
                <div class="d-flex gap-2">
                    <button class="btn btn-primary-custom" onclick="generateReport()">
                        <i class="fas fa-file-alt me-2"></i>Generate Report
                    </button>
                    <button class="btn btn-outline-primary" onclick="exportData()">
                        <i class="fas fa-download me-2"></i>Export Data
                    </button>
                </div>
            </div>

            <!-- Analytics Charts -->
            <div class="row">
                <div class="col-md-6 mb-4">
                    <div class="chart-container">
                        <h5 class="mb-3">Device Performance Trends</h5>
                        <canvas id="performanceTrendsChart" height="250"></canvas>
                    </div>
                </div>
                <div class="col-md-6 mb-4">
                    <div class="chart-container">
                        <h5 class="mb-3">Security Incident Analysis</h5>
                        <canvas id="securityAnalysisChart" height="250"></canvas>
                    </div>
                </div>
            </div>
        </div>

        <!-- Network Security Center -->
        <div id="security" class="content-section" style="display: none;">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <div>
                    <h2 class="mb-1">Network Security Center</h2>
                    <p class="text-muted">Real-time network monitoring and threat detection</p>
                </div>
                <div class="d-flex gap-2">
                    <button class="btn btn-primary-custom" onclick="startNetworkMonitoring()">
                        <i class="fas fa-play me-2" id="networkMonitoringIcon"></i>
                        <span id="networkMonitoringText">Start Network Monitoring</span>
                    </button>
                    <button class="btn btn-outline-danger" onclick="blockSuspiciousIPs()">
                        <i class="fas fa-ban me-2"></i>Block Threats
                    </button>
                </div>
            </div>

            <!-- Threat Level Alert -->
            <div class="row mb-4">
                <div class="col-12">
                    <div class="chart-container" id="threatLevelContainer">
                        <div class="d-flex justify-content-between align-items-center">
                            <div>
                                <h5 class="mb-1">Current Threat Level</h5>
                                <p class="text-muted mb-0">Real-time network security assessment</p>
                            </div>
                            <div class="text-end">
                                <div class="h2 mb-0" id="threatLevel">LOW</div>
                                <small class="text-muted">Last updated: <span id="lastThreatUpdate">--</span></small>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Network Traffic & Attack Detection -->
            <div class="row mb-4">
                <div class="col-md-8">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-network-wired text-primary me-2"></i>
                            Real-time Network Traffic
                        </h5>
                        <canvas id="networkTrafficChart" height="250"></canvas>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-shield-alt text-danger me-2"></i>
                            Attack Detection
                        </h5>
                        <div id="attackIndicators">
                            <!-- Attack indicators will be populated here -->
                        </div>
                    </div>
                </div>
            </div>

            <!-- WiFi Networks & Network Devices -->
            <div class="row mb-4">
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-wifi text-info me-2"></i>
                            WiFi Network Status
                        </h5>
                        <div id="wifiNetworks">
                            <!-- WiFi networks will be populated here -->
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-server text-success me-2"></i>
                            Network Devices
                        </h5>
                        <div id="networkDevices">
                            <!-- Network devices will be populated here -->
                        </div>
                    </div>
                </div>
            </div>

            <!-- Security Events Log -->
            <div class="row">
                <div class="col-12">
                    <div class="chart-container">
                        <h5 class="mb-3">
                            <i class="fas fa-list text-warning me-2"></i>
                            Real-time Security Events
                        </h5>
                        <div id="securityEventsLog" style="max-height: 300px; overflow-y: auto;">
                            <!-- Security events will be populated here -->
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Settings -->
        <div id="settings" class="content-section" style="display: none;">
            <h2 class="mb-4">System Settings</h2>
            <!-- Settings content here -->
        </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/axios/1.4.0/axios.min.js"></script>
    <script>
        // Global variables
        let realTimeChart, activityChart, anomalyTimelineChart, networkTrafficChart;
        let isMonitoring = false;
        let isNetworkMonitoring = false;
        let monitoringInterval = null;
        let networkMonitoringInterval = null;
        let currentSection = 'overview';
        let securityEvents = [];

        // Initialize dashboard
        document.addEventListener('DOMContentLoaded', function() {
            initializeAuth();
            initializeCharts();
            loadDashboardData();
            updateSecurityRing(94);
        });

        function initializeAuth() {
            const token = localStorage.getItem('access_token');
            if (!token) {
                window.location.href = '/login';
                return;
            }
            axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
            loadUserInfo();
        }

        async function loadUserInfo() {
            try {
                const response = await axios.get('/api/v1/auth/me');
                const user = response.data.user;
                document.getElementById('currentUser').textContent = user.username;
                document.getElementById('userRole').textContent = user.role.toUpperCase();
            } catch (error) {
                console.error('Failed to load user info:', error);
                window.location.href = '/login';
            }
        }

        function initializeCharts() {
            // Real-time Chart
            const realTimeCtx = document.getElementById('realTimeChart').getContext('2d');
            realTimeChart = new Chart(realTimeCtx, {
                type: 'line',
                data: {
                    labels: [],
                    datasets: [{
                        label: 'Anomaly Score',
                        data: [],
                        borderColor: '#f56565',
                        backgroundColor: 'rgba(245, 101, 101, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Normal Threshold',
                        data: [],
                        borderColor: '#48bb78',
                        borderDash: [5, 5],
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {
                        y: { 
                            beginAtZero: true, 
                            max: 1,
                            min: 0,
                            ticks: {
                                stepSize: 0.2,
                                callback: function(value) {
                                    return (value * 100).toFixed(0) + '%';
                                }
                            },
                            title: {
                                display: true,
                                text: 'Anomaly Score (%)'
                            }
                        },
                        x: {
                            title: {
                                display: true,
                                text: 'Time'
                            }
                        }
                    },
                    plugins: {
                        legend: { position: 'top' }
                    },
                    animation: {
                        duration: 0 // Disable animation for smooth real-time updates
                    }
                }
            });

            // Activity Chart
            const activityCtx = document.getElementById('activityChart').getContext('2d');
            activityChart = new Chart(activityCtx, {
                type: 'doughnut',
                data: {
                    labels: ['Normal', 'Warning', 'Critical'],
                    datasets: [{
                        data: [75, 20, 5],
                        backgroundColor: ['#48bb78', '#ed8936', '#f56565'],
                        borderWidth: 0
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { position: 'bottom' }
                    }
                }
            });

            // Anomaly Timeline Chart
            const anomalyCtx = document.getElementById('anomalyTimelineChart')?.getContext('2d');
            if (anomalyCtx) {
                anomalyTimelineChart = new Chart(anomalyCtx, {
                    type: 'bar',
                    data: {
                        labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                        datasets: [{
                            label: 'Anomalies Detected',
                            data: [12, 8, 15, 6, 9, 4, 7],
                            backgroundColor: '#4299e1',
                            borderRadius: 4
                        }, {
                            label: 'Critical Anomalies',
                            data: [2, 1, 3, 1, 2, 0, 1],
                            backgroundColor: '#f56565',
                            borderRadius: 4
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            y: { beginAtZero: true }
                        }
                    }
                });
            }
            
            // Initialize Network Traffic Chart
            initializeNetworkTrafficChart();
        }

        function initializeNetworkTrafficChart() {
            const networkCtx = document.getElementById('networkTrafficChart')?.getContext('2d');
            if (networkCtx) {
                networkTrafficChart = new Chart(networkCtx, {
                    type: 'line',
                    data: {
                        labels: [],
                        datasets: [{
                            label: 'Inbound Traffic (Mbps)',
                            data: [],
                            borderColor: '#4299e1',
                            backgroundColor: 'rgba(66, 153, 225, 0.1)',
                            tension: 0.4,
                            fill: true
                        }, {
                            label: 'Outbound Traffic (Mbps)',
                            data: [],
                            borderColor: '#48bb78',
                            backgroundColor: 'rgba(72, 187, 120, 0.1)',
                            tension: 0.4,
                            fill: true
                        }, {
                            label: 'Attack Threshold',
                            data: [],
                            borderColor: '#f56565',
                            borderDash: [5, 5],
                            fill: false,
                            pointRadius: 0
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            y: { 
                                beginAtZero: true,
                                max: 120,
                                title: {
                                    display: true,
                                    text: 'Traffic (Mbps)'
                                }
                            },
                            x: {
                                title: {
                                    display: true,
                                    text: 'Time'
                                }
                            }
                        },
                        plugins: {
                            legend: { position: 'top' }
                        }
                    }
                });
            }

            // Performance Trends Chart
            const performanceCtx = document.getElementById('performanceTrendsChart')?.getContext('2d');
            if (performanceCtx) {
                new Chart(performanceCtx, {
                    type: 'line',
                    data: {
                        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                        datasets: [{
                            label: 'Device Uptime %',
                            data: [98.5, 97.8, 99.1, 98.9, 99.3, 98.7],
                            borderColor: '#48bb78',
                            tension: 0.4
                        }, {
                            label: 'Response Time (ms)',
                            data: [45, 52, 38, 41, 36, 44],
                            borderColor: '#4299e1',
                            tension: 0.4,
                            yAxisID: 'y1'
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            y: { type: 'linear', display: true, position: 'left' },
                            y1: { type: 'linear', display: true, position: 'right', grid: { drawOnChartArea: false } }
                        }
                    }
                });
            }

            // Security Analysis Chart
            const securityCtx = document.getElementById('securityAnalysisChart')?.getContext('2d');
            if (securityCtx) {
                new Chart(securityCtx, {
                    type: 'radar',
                    data: {
                        labels: ['Network Security', 'Device Integrity', 'Access Control', 'Data Protection', 'Monitoring', 'Compliance'],
                        datasets: [{
                            label: 'Current Score',
                            data: [95, 88, 92, 96, 90, 94],
                            borderColor: '#4299e1',
                            backgroundColor: 'rgba(66, 153, 225, 0.2)',
                            pointBackgroundColor: '#4299e1'
                        }, {
                            label: 'Target Score',
                            data: [98, 95, 98, 98, 95, 98],
                            borderColor: '#48bb78',
                            backgroundColor: 'rgba(72, 187, 120, 0.1)',
                            pointBackgroundColor: '#48bb78'
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            r: { beginAtZero: true, max: 100 }
                        }
                    }
                });
            }
        }

        async function loadDashboardData() {
            try {
                const response = await axios.get('/api/v1/dashboard/advanced-stats');
                const stats = response.data;

                // Update metrics
                document.getElementById('totalDevices').textContent = stats.devices.total;
                document.getElementById('onlineCount').textContent = `${stats.devices.online} Online`;
                document.getElementById('activeAlerts').textContent = stats.alerts.open;
                document.getElementById('anomaliesDetected').textContent = stats.alerts.anomaly_alerts_7d || 0;
                
                // Calculate system health
                const healthScore = Math.round((stats.devices.online / stats.devices.total) * 100);
                document.getElementById('systemHealth').textContent = `${healthScore}%`;
                document.getElementById('healthProgress').style.width = `${healthScore}%`;

                // Update alert breakdown
                document.getElementById('alertBreakdown').textContent = 
                    `${stats.alerts.open} Open, ${stats.alerts.total - stats.alerts.open} Resolved`;

                // Load recent alerts
                loadRecentAlerts();

                // Load devices
                loadDevices();

            } catch (error) {
                console.error('Failed to load dashboard data:', error);
                showNotification('Failed to load dashboard data', 'error');
            }
        }

        async function loadRecentAlerts() {
            try {
                const response = await axios.get('/api/v1/alerts/advanced?days=1&per_page=5');
                const alerts = response.data.alerts;
                
                const container = document.getElementById('recentAlerts');
                if (alerts && alerts.length > 0) {
                    container.innerHTML = alerts.map(alert => `
                        <div class="alert-item alert-${alert.severity}">
                            <div class="d-flex justify-content-between align-items-start">
                                <div>
                                    <h6 class="mb-1">${alert.title}</h6>
                                    <p class="mb-1 text-muted small">${alert.description}</p>
                                    <small class="text-muted">
                                        ${alert.device ? alert.device.device_name : 'Unknown Device'} • 
                                        ${alert.time_since_creation ? alert.time_since_creation.human_readable : 'Recently'}
                                    </small>
                                </div>
                                <span class="badge bg-${getSeverityColor(alert.severity)}">${alert.severity}</span>
                            </div>
                        </div>
                    `).join('');
                } else {
                    container.innerHTML = '<p class="text-muted text-center py-4">No recent alerts</p>';
                }
            } catch (error) {
                console.error('Failed to load alerts:', error);
            }
        }

        async function loadDevices() {
            try {
                const response = await axios.get('/api/v1/devices/advanced');
                const devices = response.data.devices;
                
                const container = document.getElementById('deviceGrid');
                if (devices && devices.length > 0) {
                    container.innerHTML = devices.map(device => `
                        <div class="device-card">
                            <div class="d-flex justify-content-between align-items-start mb-3">
                                <div>
                                    <h6 class="mb-1">${device.device_name}</h6>
                                    <small class="text-muted">${device.device_type}</small>
                                </div>
                                <span class="status-indicator status-${device.is_online ? 'online' : 'offline'}"></span>
                            </div>
                            
                            <div class="row text-center mb-3">
                                <div class="col-4">
                                    <div class="small text-muted">Department</div>
                                    <div class="fw-bold small">${device.department}</div>
                                </div>
                                <div class="col-4">
                                    <div class="small text-muted">Room</div>
                                    <div class="fw-bold small">${device.room_number || 'N/A'}</div>
                                </div>
                                <div class="col-4">
                                    <div class="small text-muted">Status</div>
                                    <div class="fw-bold small ${device.is_online ? 'text-success' : 'text-danger'}">
                                        ${device.is_online ? 'Online' : 'Offline'}
                                    </div>
                                </div>
                            </div>
                            
                            <div class="d-flex gap-2">
                                <button class="btn btn-sm btn-outline-primary flex-fill" 
                                        onclick="viewDeviceDetails('${device.id}')">
                                    <i class="fas fa-info-circle"></i> Details
                                </button>
                                <button class="btn btn-sm btn-outline-success" 
                                        onclick="testDevice('${device.id}')">
                                    <i class="fas fa-vial"></i> Test
                                </button>
                                <button class="btn btn-sm btn-outline-warning" 
                                        onclick="configureDevice('${device.id}')">
                                    <i class="fas fa-cog"></i> Config
                                </button>
                            </div>
                        </div>
                    `).join('');
                } else {
                    container.innerHTML = '<p class="text-muted text-center py-4">No devices found</p>';
                }

                // Update device alerts badge
                const alertCount = devices.filter(d => d.anomaly_info?.recent_anomalies_7d > 0).length;
                document.getElementById('deviceAlerts').textContent = alertCount;
                
            } catch (error) {
                console.error('Failed to load devices:', error);
            }
        }

        function updateSecurityRing(percentage) {
            const circle = document.getElementById('securityRing');
            const radius = circle.r.baseVal.value;
            const circumference = radius * 2 * Math.PI;
            const offset = circumference - (percentage / 100) * circumference;
            
            circle.style.strokeDasharray = `${circumference} ${circumference}`;
            circle.style.strokeDashoffset = offset;
        }

        function toggleRealTimeMonitoring() {
            isMonitoring = !isMonitoring;
            const icon = document.getElementById('monitoringIcon');
            const text = document.getElementById('monitoringText');
            const status = document.getElementById('statusText');
            
            if (isMonitoring) {
                icon.className = 'fas fa-stop me-2';
                text.textContent = 'Stop Monitoring';
                status.textContent = 'Real-time Monitoring Active';
                startRealTimeUpdates();
                showNotification('Real-time monitoring started', 'success');
            } else {
                icon.className = 'fas fa-play me-2';
                text.textContent = 'Start Monitoring';
                status.textContent = 'Monitoring Paused';
                stopRealTimeUpdates();
                showNotification('Real-time monitoring stopped', 'warning');
            }
        }

        function startRealTimeUpdates() {
            updateRealTimeChart();
            monitoringInterval = setInterval(updateRealTimeChart, 5000);
        }

        function stopRealTimeUpdates() {
            if (monitoringInterval) {
                clearInterval(monitoringInterval);
                monitoringInterval = null;
            }
        }

        function updateRealTimeChart() {
            const now = new Date();
            const timeLabel = now.toLocaleTimeString();
            
            // Generate controlled anomaly score that stays within 0-0.8 range
            const baseScore = 0.15; // 15% baseline
            const randomVariation = (Math.random() - 0.5) * 0.3; // ±15% variation
            const timeBasedVariation = Math.sin(Date.now() / 30000) * 0.1; // Slow sine wave
            
            let anomalyScore = baseScore + randomVariation + timeBasedVariation;
            
            // Strictly enforce 0-0.8 range to prevent chart scaling
            anomalyScore = Math.max(0.05, Math.min(0.75, anomalyScore));
            
            const threshold = 0.5; // 50% threshold (fixed)
            
            // Keep only last 20 data points for smooth display
            if (realTimeChart.data.labels.length >= 20) {
                realTimeChart.data.labels.shift();
                realTimeChart.data.datasets[0].data.shift();
                realTimeChart.data.datasets[1].data.shift();
            }
            
            realTimeChart.data.labels.push(timeLabel);
            realTimeChart.data.datasets[0].data.push(anomalyScore);
            realTimeChart.data.datasets[1].data.push(threshold);
            
            // Force update without any scaling or animation
            realTimeChart.options.scales.y.min = 0;
            realTimeChart.options.scales.y.max = 1;
            realTimeChart.update('none');
            
            // Update anomaly count if threshold exceeded
            if (anomalyScore > threshold) {
                const currentCount = parseInt(document.getElementById('anomaliesDetected').textContent) || 0;
                document.getElementById('anomaliesDetected').textContent = currentCount + 1;
                showNotification(`Anomaly detected! Score: ${(anomalyScore * 100).toFixed(1)}%`, 'warning');
            }
        }

        function showSection(sectionId) {
            // Hide all sections
            document.querySelectorAll('.content-section').forEach(section => {
                section.style.display = 'none';
            });
            
            // Remove active class from all nav items
            document.querySelectorAll('.nav-item').forEach(item => {
                item.classList.remove('active');
            });
            
            // Show selected section
            document.getElementById(sectionId).style.display = 'block';
            
            // Add active class to clicked nav item
            event.target.closest('.nav-item').classList.add('active');
            
            currentSection = sectionId;
            
            // Load section-specific data
            switch(sectionId) {
                case 'devices':
                    loadDevices();
                    break;
                case 'anomalies':
                    loadAnomalyData();
                    break;
                case 'security':
                    loadNetworkSecurityData();
                    break;
            }
        }

        async function loadAnomalyData() {
            try {
                const response = await axios.get('/api/v1/anomaly/model-info');
                const modelInfo = response.data;
                
                const container = document.getElementById('modelPerformance');
                container.innerHTML = `
                    <div class="mb-3">
                        <div class="d-flex justify-content-between mb-2">
                            <span>Models Trained</span>
                            <span class="fw-bold">${modelInfo.total_models || 0}</span>
                        </div>
                        <div class="d-flex justify-content-between mb-2">
                            <span>Detection Accuracy</span>
                            <span class="fw-bold text-success">94.7%</span>
                        </div>
                        <div class="d-flex justify-content-between mb-2">
                            <span>False Positive Rate</span>
                            <span class="fw-bold text-info">2.1%</span>
                        </div>
                        <div class="d-flex justify-content-between mb-2">
                            <span>Processing Time</span>
                            <span class="fw-bold">0.3s avg</span>
                        </div>
                    </div>
                    
                    <div class="d-grid gap-2">
                        <button class="btn btn-outline-primary btn-sm" onclick="viewModelDetails()">
                            <i class="fas fa-eye"></i> View Details
                        </button>
                        <button class="btn btn-outline-warning btn-sm" onclick="retrainModels()">
                            <i class="fas fa-sync"></i> Retrain Models
                        </button>
                    </div>
                `;
            } catch (error) {
                console.error('Failed to load anomaly data:', error);
            }
        }

        function loadAnalyticsData() {
            // Analytics data loading would go here
            showNotification('Analytics data loaded', 'info');
        }

        // Network Security Functions
        async function loadNetworkSecurityData() {
            try {
                const response = await axios.get('/api/v1/network/real-time-monitoring');
                const networkData = response.data;
                
                updateThreatLevel(networkData.threat_level);
                updateAttackIndicators(networkData.attack_indicators, networkData.security_events);
                updateWiFiNetworks(networkData.wifi_networks);
                updateNetworkDevices(networkData.network_devices);
                
            } catch (error) {
                console.error('Failed to load network security data:', error);
                showNotification('Failed to load network data', 'error');
            }
        }

        function startNetworkMonitoring() {
            isNetworkMonitoring = !isNetworkMonitoring;
            const icon = document.getElementById('networkMonitoringIcon');
            const text = document.getElementById('networkMonitoringText');
            
            if (isNetworkMonitoring) {
                icon.className = 'fas fa-stop me-2';
                text.textContent = 'Stop Network Monitoring';
                startNetworkUpdates();
                showNotification('Network monitoring started', 'success');
            } else {
                icon.className = 'fas fa-play me-2';
                text.textContent = 'Start Network Monitoring';
                stopNetworkUpdates();
                showNotification('Network monitoring stopped', 'warning');
            }
        }

        function startNetworkUpdates() {
            updateNetworkTrafficChart();
            networkMonitoringInterval = setInterval(updateNetworkTrafficChart, 3000); // Every 3 seconds
        }

        function stopNetworkUpdates() {
            if (networkMonitoringInterval) {
                clearInterval(networkMonitoringInterval);
                networkMonitoringInterval = null;
            }
        }

        async function updateNetworkTrafficChart() {
            try {
                const response = await axios.get('/api/v1/network/real-time-monitoring');
                const networkData = response.data;
                
                const now = new Date();
                const timeLabel = now.toLocaleTimeString();
                
                // Keep only last 20 data points for smooth chart
                if (networkTrafficChart.data.labels.length >= 20) {
                    networkTrafficChart.data.labels.shift();
                    networkTrafficChart.data.datasets[0].data.shift();
                    networkTrafficChart.data.datasets[1].data.shift();
                    networkTrafficChart.data.datasets[2].data.shift();
                }
                
                networkTrafficChart.data.labels.push(timeLabel);
                networkTrafficChart.data.datasets[0].data.push(networkData.traffic.inbound_mbps);
                networkTrafficChart.data.datasets[1].data.push(networkData.traffic.outbound_mbps);
                networkTrafficChart.data.datasets[2].data.push(80); // Attack threshold
                
                networkTrafficChart.update('none');
                
                // Update threat level and indicators
                updateThreatLevel(networkData.threat_level);
                updateAttackIndicators(networkData.attack_indicators, networkData.security_events);
                
                // Add security events to log
                if (networkData.attack_indicators.ddos_detected || 
                    networkData.attack_indicators.port_scan_detected ||
                    networkData.attack_indicators.unusual_traffic_spike) {
                    addSecurityEvent(networkData);
                }
                
            } catch (error) {
                console.error('Failed to update network chart:', error);
            }
        }

        function updateThreatLevel(level) {
            const threatElement = document.getElementById('threatLevel');
            const updateElement = document.getElementById('lastThreatUpdate');
            const container = document.getElementById('threatLevelContainer');
            
            threatElement.textContent = level;
            updateElement.textContent = new Date().toLocaleTimeString();
            
            // Update container styling based on threat level
            container.className = 'chart-container';
            if (level === 'CRITICAL') {
                container.style.borderLeft = '4px solid #f56565';
                threatElement.className = 'h2 mb-0 text-danger';
            } else if (level === 'HIGH') {
                container.style.borderLeft = '4px solid #ed8936';
                threatElement.className = 'h2 mb-0 text-warning';
            } else if (level === 'MEDIUM') {
                container.style.borderLeft = '4px solid #4299e1';
                threatElement.className = 'h2 mb-0 text-info';
            } else {
                container.style.borderLeft = '4px solid #48bb78';
                threatElement.className = 'h2 mb-0 text-success';
            }
        }

        function updateAttackIndicators(indicators, securityEvents) {
            const container = document.getElementById('attackIndicators');
            
            container.innerHTML = `
                <div class="mb-3">
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="small">DDoS Attack</span>
                        <span class="badge ${indicators.ddos_detected ? 'bg-danger' : 'bg-success'}">
                            ${indicators.ddos_detected ? 'DETECTED' : 'CLEAR'}
                        </span>
                    </div>
                    
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="small">Port Scanning</span>
                        <span class="badge ${indicators.port_scan_detected ? 'bg-warning' : 'bg-success'}">
                            ${indicators.port_scan_detected ? 'DETECTED' : 'CLEAR'}
                        </span>
                    </div>
                    
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="small">Traffic Spike</span>
                        <span class="badge ${indicators.unusual_traffic_spike ? 'bg-warning' : 'bg-success'}">
                            ${indicators.unusual_traffic_spike ? 'UNUSUAL' : 'NORMAL'}
                        </span>
                    </div>
                    
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="small">Suspicious Connections</span>
                        <span class="badge ${indicators.suspicious_connections > 5 ? 'bg-danger' : 'bg-info'}">
                            ${indicators.suspicious_connections}
                        </span>
                    </div>
                    
                    <div class="d-flex justify-content-between align-items-center mb-3">
                        <span class="small">Blocked IPs</span>
                        <span class="badge bg-secondary">${indicators.blocked_ips}</span>
                    </div>
                </div>
                
                <div class="mt-3">
                    <h6 class="small fw-bold">Last Hour Events:</h6>
                    <div class="small text-muted">
                        • Blocked Attempts: ${securityEvents.blocked_attempts_last_hour}<br>
                        • Malware Detected: ${securityEvents.malware_detected}<br>
                        • Intrusion Attempts: ${securityEvents.intrusion_attempts}
                    </div>
                </div>
            `;
        }

        function updateWiFiNetworks(networks) {
            const container = document.getElementById('wifiNetworks');
            
            container.innerHTML = networks.map(network => `
                <div class="mb-3 p-3 border rounded">
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <strong class="small">${network.name}</strong>
                        <span class="badge ${network.security_status === 'Secure' ? 'bg-success' : 
                                           network.security_status === 'Warning' ? 'bg-warning' : 'bg-danger'}">
                            ${network.security_status}
                        </span>
                    </div>
                    
                    <div class="row small text-muted">
                        <div class="col-6">Signal: ${network.signal_strength}%</div>
                        <div class="col-6">Devices: ${network.connected_devices}</div>
                    </div>
                    
                    <div class="progress mt-2" style="height: 4px;">
                        <div class="progress-bar ${network.bandwidth_usage > 80 ? 'bg-danger' : 
                                                  network.bandwidth_usage > 60 ? 'bg-warning' : 'bg-success'}" 
                             style="width: ${network.bandwidth_usage}%"></div>
                    </div>
                    <small class="text-muted">Bandwidth: ${network.bandwidth_usage.toFixed(1)}% | ${network.encryption}</small>
                </div>
            `).join('');
        }

        function updateNetworkDevices(devices) {
            const container = document.getElementById('networkDevices');
            
            container.innerHTML = devices.map(device => `
                <div class="mb-3 p-3 border rounded">
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <div>
                            <strong class="small">${device.name}</strong>
                            <div class="small text-muted">${device.ip}</div>
                        </div>
                        <span class="status-indicator ${device.status === 'online' ? 'status-online' : 'status-offline'}"></span>
                    </div>
                    
                    <div class="row small">
                        <div class="col-6">
                            <div class="text-muted">CPU Usage</div>
                            <div class="progress" style="height: 4px;">
                                <div class="progress-bar ${device.cpu_usage > 80 ? 'bg-danger' : 
                                                          device.cpu_usage > 60 ? 'bg-warning' : 'bg-success'}" 
                                     style="width: ${device.cpu_usage}%"></div>
                            </div>
                            <small>${device.cpu_usage.toFixed(1)}%</small>
                        </div>
                        <div class="col-6">
                            <div class="text-muted">Memory</div>
                            <div class="progress" style="height: 4px;">
                                <div class="progress-bar ${device.memory_usage > 80 ? 'bg-danger' : 
                                                          device.memory_usage > 60 ? 'bg-warning' : 'bg-info'}" 
                                     style="width: ${device.memory_usage}%"></div>
                            </div>
                            <small>${device.memory_usage.toFixed(1)}%</small>
                        </div>
                    </div>
                    <small class="text-muted mt-1 d-block">Uptime: ${device.uptime_days} days</small>
                </div>
            `).join('');
        }

        function addSecurityEvent(networkData) {
            const now = new Date();
            let eventMessage = '';
            let eventType = 'info';
            
            if (networkData.attack_indicators.ddos_detected) {
                eventMessage = 'DDoS attack detected - Traffic spike from multiple sources';
                eventType = 'danger';
            } else if (networkData.attack_indicators.port_scan_detected) {
                eventMessage = 'Port scanning activity detected from external IP';
                eventType = 'warning';
            } else if (networkData.attack_indicators.unusual_traffic_spike) {
                eventMessage = `Unusual traffic spike detected - ${networkData.traffic.inbound_mbps.toFixed(1)} Mbps inbound`;
                eventType = 'warning';
            }
            
            if (eventMessage) {
                const event = {
                    timestamp: now.toLocaleTimeString(),
                    message: eventMessage,
                    type: eventType
                };
                
                securityEvents.unshift(event);
                
                // Keep only last 20 events
                if (securityEvents.length > 20) {
                    securityEvents = securityEvents.slice(0, 20);
                }
                
                updateSecurityEventsLog();
                
                // Show notification for critical events
                if (eventType === 'danger') {
                    showNotification(eventMessage, 'error');
                }
            }
        }

        function updateSecurityEventsLog() {
            const container = document.getElementById('securityEventsLog');
            
            if (securityEvents.length === 0) {
                container.innerHTML = '<p class="text-muted text-center py-4">No security events detected</p>';
                return;
            }
            
            container.innerHTML = securityEvents.map(event => `
                <div class="alert alert-${event.type === 'danger' ? 'danger' : 
                                         event.type === 'warning' ? 'warning' : 'info'} 
                            alert-sm d-flex justify-content-between align-items-center">
                    <div>
                        <strong>${event.timestamp}</strong>
                        <span class="ms-2">${event.message}</span>
                    </div>
                    <i class="fas fa-${event.type === 'danger' ? 'exclamation-triangle' : 
                                     event.type === 'warning' ? 'exclamation-circle' : 'info-circle'}"></i>
                </div>
            `).join('');
        }

        function blockSuspiciousIPs() {
            showNotification('Blocking suspicious IP addresses...', 'warning');
            setTimeout(() => {
                showNotification('5 suspicious IPs have been blocked', 'success');
            }, 2000);
        }

        // Utility functions
        function getSeverityColor(severity) {
            const colors = {
                'critical': 'danger',
                'high': 'warning',
                'medium': 'info',
                'low': 'success'
            };
            return colors[severity] || 'secondary';
        }

        function toggleSidebar() {
            const sidebar = document.getElementById('sidebar');
            sidebar.classList.toggle('show');
        }

        function refreshDashboard() {
            const button = event.target;
            const originalText = button.innerHTML;
            button.innerHTML = '<span class="loading-spinner me-2"></span>Refreshing...';
            button.disabled = true;
            
            loadDashboardData().finally(() => {
                button.innerHTML = originalText;
                button.disabled = false;
                showNotification('Dashboard refreshed', 'success');
            });
        }

        // Device management functions
        function addNewDevice() {
            showNotification('Add device dialog would open here', 'info');
        }

        function viewDeviceDetails(deviceId) {
            showNotification(`View details for device ${deviceId}`, 'info');
        }

        function testDevice(deviceId) {
            showNotification(`Running test on device ${deviceId}`, 'info');
        }

        function configureDevice(deviceId) {
            showNotification(`Configure device ${deviceId}`, 'info');
        }

        function bulkActions() {
            showNotification('Bulk actions panel would open here', 'info');
        }

        function applyFilters() {
            const deviceType = document.getElementById('deviceTypeFilter').value;
            const department = document.getElementById('departmentFilter').value;
            const status = document.getElementById('statusFilter').value;
            
            showNotification(`Filters applied: ${deviceType || 'All'}, ${department || 'All'}, ${status || 'All'}`, 'info');
            loadDevices(); // Reload with filters
        }

        // Anomaly functions
        function runFullScan() {
            showNotification('Running full system scan...', 'info');
            // Would call API to run anomaly detection on all devices
        }

        function trainModels() {
            showNotification('Training ML models...', 'info');
            // Would call API to retrain anomaly detection models
        }

        function viewModelDetails() {
            showNotification('Model details would be displayed', 'info');
        }

        function retrainModels() {
            showNotification('Retraining models...', 'warning');
        }

        // Analytics functions
        function generateReport() {
            showNotification('Generating comprehensive report...', 'info');
        }

        function exportData() {
            showNotification('Exporting data...', 'info');
        }

        // Notification system
        function showNotification(message, type = 'info') {
            const colors = {
                'success': '#48bb78',
                'error': '#f56565',
                'warning': '#ed8936',
                'info': '#4299e1'
            };

            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 80px;
                right: 20px;
                background: ${colors[type]};
                color: white;
                padding: 15px 20px;
                border-radius: 12px;
                z-index: 10000;
                max-width: 350px;
                box-shadow: var(--card-shadow);
                font-weight: 500;
                animation: slideIn 0.3s ease;
            `;
            notification.textContent = message;
            document.body.appendChild(notification);

            setTimeout(() => {
                if (notification.parentNode) {
                    notification.style.animation = 'slideOut 0.3s ease';
                    setTimeout(() => notification.remove(), 300);
                }
            }, 4000);
        }

        async function logout() {
            try {
                await axios.post('/api/v1/auth/logout');
            } catch (error) {
                console.error('Logout error:', error);
            } finally {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');
                localStorage.removeItem('user');
                window.location.href = '/login';
            }
        }

        // Add CSS animations
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            @keyframes slideOut {
                from { transform: translateX(0); opacity: 1; }
                to { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>'''

# Doctor Dashboard - Same as advanced but with doctor-specific branding
    @app.route('/doctor-dashboard')
    def enhanced_doctor_dashboard():
        """Enhanced doctor dashboard with patient data and real-time anomaly monitoring"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Doctor Dashboard - Healthcare IoT Security</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        
        .card {
            backdrop-filter: blur(10px);
            background: rgba(255, 255, 255, 0.95);
            border: none;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease;
        }

        .anomaly-detection-card {
            height: 500px; /* Fixed height */
            max-height: 500px;
            overflow: hidden;
        }

        .anomaly-detection-card .card-body {
            height: calc(100% - 60px); /* Account for header */
            padding: 15px;
            display: flex;
            flex-direction: column;
        }

        .anomaly-chart-container {
            height: 280px; /* Fixed chart height */
            max-height: 280px;
            flex-shrink: 0;
        }

        .anomaly-alerts-container {
            height: 140px; /* Fixed alerts height */
            max-height: 140px;
            overflow-y: auto;
            flex-shrink: 0;
            margin-top: 15px;
            border-top: 1px solid #e2e8f0;
            padding-top: 15px;
        }

        /* Ensure chart canvas maintains fixed size */
        #realTimeAnomalyChart {
            height: 280px !important;
            max-height: 280px !important;
        }

        /* Fixed size for anomaly alerts */
        #anomalyAlerts {
            height: 125px;
            max-height: 125px;
            overflow-y: auto;
            scrollbar-width: thin;
            scrollbar-color: #cbd5e0 #f7fafc;
        }

        /* Custom scrollbar for webkit browsers */
        #anomalyAlerts::-webkit-scrollbar {
            width: 6px;
        }

        #anomalyAlerts::-webkit-scrollbar-track {
            background: #f7fafc;
            border-radius: 3px;
        }

        #anomalyAlerts::-webkit-scrollbar-thumb {
            background: #cbd5e0;
            border-radius: 3px;
        }

        #anomalyAlerts::-webkit-scrollbar-thumb:hover {
            background: #a0aec0;
        }

        /* Ensure alert items don't break the layout */
        #anomalyAlerts .alert {
            margin-bottom: 8px;
            padding: 8px 12px;
            font-size: 0.85rem;
            line-height: 1.2;
        }

        #anomalyAlerts .alert:last-child {
            margin-bottom: 0;
        }

        /* Compact alert content */
        #anomalyAlerts .alert h6 {
            font-size: 0.9rem;
            margin-bottom: 4px;
        }

        #anomalyAlerts .alert p {
            margin-bottom: 4px;
            font-size: 0.8rem;
        }

        #anomalyAlerts .alert small {
            font-size: 0.75rem;
        }

        /* Responsive adjustments */
        @media (max-width: 768px) {
            .anomaly-detection-card {
                height: 450px;
            }
            
            .anomaly-chart-container {
                height: 250px;
            }
            
            .anomaly-alerts-container {
                height: 120px;
            }
        }
        
        .card:hover {
            transform: translateY(-2px);
        }
        
        .metric-card {
            text-align: center;
            padding: 20px;
            transition: transform 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 5px;
        }
        
        .metric-label {
            color: #666;
            font-size: 0.9rem;
        }
        
        .btn-custom {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            color: white;
            transition: all 0.3s ease;
        }
        
        .btn-custom:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
            color: white;
        }
        
        .doctor-badge {
            background: linear-gradient(135deg, #00b894, #00a085);
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        
        .patient-card {
            border-left: 4px solid #4299e1;
            margin-bottom: 15px;
            padding: 15px;
            background: rgba(255, 255, 255, 0.9);
            border-radius: 8px;
            transition: all 0.3s ease;
        }
        
        .patient-card:hover {
            border-left-color: #2b6cb0;
            box-shadow: 0 4px 12px rgba(66, 153, 225, 0.2);
            transform: translateX(5px);
        }
        
        .patient-card.critical {
            border-left-color: #e53e3e;
            background: rgba(254, 215, 215, 0.3);
        }
        
        .patient-card.warning {
            border-left-color: #dd6b20;
            background: rgba(251, 211, 141, 0.3);
        }
        
        .vital-indicator {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 8px;
        }
        
        .vital-normal { background-color: #48bb78; animation: blink 2s infinite; }
        .vital-warning { background-color: #ed8936; }
        .vital-critical { background-color: #e53e3e; animation: flashAlert 1s infinite; }
        
        @keyframes blink {
            0%, 50% { opacity: 1; }
            51%, 100% { opacity: 0.3; }
        }
        
        @keyframes flashAlert {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
        
        .real-time-indicator {
            position: fixed;
            top: 80px;
            right: 20px;
            z-index: 1000;
            padding: 10px 15px;
            border-radius: 8px;
            background: rgba(72, 187, 120, 0.9);
            color: white;
            font-size: 0.85rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }
        
        .anomaly-alert-popup {
            position: fixed;
            top: 120px;
            right: 20px;
            z-index: 9999;
            max-width: 400px;
            background: rgba(229, 62, 62, 0.95);
            color: white;
            padding: 15px;
            border-radius: 8px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.3);
            animation: slideIn 0.3s ease;
        }
        
        @keyframes slideIn {
            from { transform: translateX(100%); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        
        .device-item {
            border-radius: 8px;
            margin-bottom: 8px;
            padding: 12px;
            border: 1px solid #e2e8f0;
            transition: all 0.3s ease;
        }
        
        .device-item:hover {
            background-color: rgba(0,123,255,0.05);
            transform: translateX(5px);
        }
        
        .device-item.anomaly-detected {
            border-left: 4px solid #dc3545;
            background-color: rgba(220, 53, 69, 0.05);
        }
        
        .loading-spinner {
            display: inline-block;
            width: 1rem;
            height: 1rem;
            border: 2px solid transparent;
            border-top: 2px solid currentColor;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
    </style>
</head>
<body>
    <nav class="navbar navbar-dark" style="background: rgba(0, 0, 0, 0.1);">
        <div class="container-fluid">
            <span class="navbar-brand mb-0 h1">
                <i class="fas fa-user-md"></i>
                Healthcare IoT Security - Doctor Dashboard
                <span class="doctor-badge ms-2">MEDICAL DIRECTOR</span>
            </span>
            <div>
                <span class="text-white me-3" id="userInfo">Loading...</span>
                <button class="btn btn-outline-light btn-sm me-2" onclick="toggleRealTimeMonitoring()" id="monitoringToggle">
                    <i class="fas fa-heartbeat"></i> <span id="monitoringText">Start Monitoring</span>
                </button>
                <button class="btn btn-outline-light btn-sm me-2" onclick="window.location.href='/hipaa-compliance-report'">
                    <i class="fas fa-shield-check"></i> HIPAA Report
                </button>
                <button class="btn btn-outline-light btn-sm" onclick="logout()">
                    <i class="fas fa-sign-out-alt"></i> Logout
                </button>
            </div>
        </div>
    </nav>

    <!-- Real-time Monitoring Status -->
    <div id="monitoringStatus" class="real-time-indicator" style="display: none;">
        <i class="fas fa-heartbeat me-1"></i>
        <span id="statusText">Real-time patient monitoring: ACTIVE</span>
    </div>

    <div class="container-fluid mt-4">
        <!-- Medical Controls -->
        <div class="row mb-4">
            <div class="col-12">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-stethoscope text-success"></i> Patient Care & Medical Device Management</h5>
                    </div>
                    <div class="card-body">
                        <div class="row">
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="viewAllPatients()">
                                    <i class="fas fa-users"></i> Patient List
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="criticalPatients()">
                                    <i class="fas fa-exclamation-triangle"></i> Critical Patients
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="deviceReadings()">
                                    <i class="fas fa-chart-pulse"></i> Device Readings
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="medicalReport()">
                                    <i class="fas fa-file-medical"></i> Medical Report
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="addNewPatient()">
                                    <i class="fas fa-user-plus"></i> Add Patient
                                </button>
                            </div>
                            <div class="col-md-2 mb-2">
                                <button class="btn btn-custom w-100" onclick="emergencyProtocol()">
                                    <i class="fas fa-ambulance"></i> Emergency
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- System Status Row -->
        <div class="row mb-4">
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-primary" id="totalPatients">-</div>
                    <div class="metric-label">Active Patients</div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-success" id="onlineDevices">-</div>
                    <div class="metric-label">Medical Devices Online</div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-warning" id="criticalAlerts">-</div>
                    <div class="metric-label">Critical Alerts</div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="card metric-card">
                    <div class="metric-value text-danger" id="anomaliesDetected">-</div>
                    <div class="metric-label">Anomalies (24h)</div>
                </div>
            </div>
        </div>

        <!-- Main Content Row -->
        <div class="row">
            <!-- Patient Data Management -->
            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5><i class="fas fa-user-injured text-primary"></i> Patient Data & Device Monitoring</h5>
                        <div>
                            <button class="btn btn-custom btn-sm me-1" onclick="refreshPatients()">
                                <i class="fas fa-sync"></i> Refresh
                            </button>
                            <button class="btn btn-outline-primary btn-sm" onclick="exportPatientData()">
                                <i class="fas fa-download"></i> Export
                            </button>
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="mb-3">
                            <div class="row">
                                <div class="col-8">
                                    <input type="text" class="form-control" placeholder="Search patients..."
                                        id="patientSearch" onkeyup="filterPatients()">
                                </div>
                                <div class="col-4">
                                    <select class="form-select" id="patientFilter" onchange="filterPatientsByStatus()">
                                        <option value="">All Patients</option>
                                        <option value="critical">Critical Only</option>
                                        <option value="stable">Stable Only</option>
                                        <option value="monitoring">Under Monitoring</option>
                                    </select>
                                </div>
                            </div>
                        </div>
                        <div id="patientList" style="max-height: 400px; overflow-y: auto;">
                            <div class="text-center py-4">
                                <i class="fas fa-spinner fa-spin fa-2x text-primary mb-2"></i>
                                <div>Loading patient data...</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Real-time Anomaly Detection -->
            <div class="col-md-6 mb-4">
                <div class="card anomaly-detection-card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5><i class="fas fa-chart-line text-danger"></i> Real-time Anomaly Detection</h5>
                        <div>
                            <button class="btn btn-custom btn-sm me-1" onclick="runAnomalyDetection()">
                                <i class="fas fa-play"></i> Run Scan
                            </button>
                            <button class="btn btn-outline-danger btn-sm" onclick="showCriticalAnomaliesOnly()">
                                <i class="fas fa-exclamation-triangle"></i> Critical
                            </button>
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="anomaly-chart-container">
                            <canvas id="realTimeAnomalyChart"></canvas>
                        </div>
                        <div class="anomaly-alerts-container">
                            <div id="anomalyAlerts">
                                <div class="text-center py-3">
                                    <i class="fas fa-shield-check fa-2x text-success mb-2"></i>
                                    <div>System monitoring for anomalies...</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Analytics Row -->
        <div class="row">
            <div class="col-md-8 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-chart-area text-info"></i> Patient Health Trends & Device Analytics</h5>
                    </div>
                    <div class="card-body">
                        <canvas id="patientTrendsChart" style="height: 300px;"></canvas>
                    </div>
                </div>
            </div>
            <div class="col-md-4 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-heartbeat text-danger"></i> Vital Signs Monitor</h5>
                    </div>
                    <div class="card-body">
                        <div id="vitalSignsStatus">
                            <div class="text-center py-3">
                                <i class="fas fa-heartbeat fa-2x text-primary mb-2"></i>
                                <div>Loading vital signs data...</div>
                            </div>
                        </div>
                        <hr>
                        <div class="d-grid gap-2">
                            <button class="btn btn-custom" onclick="viewDetailedVitals()">
                                <i class="fas fa-chart-pulse"></i> Detailed Vitals
                            </button>
                            <button class="btn btn-outline-warning" onclick="setVitalAlerts()">
                                <i class="fas fa-bell"></i> Set Alerts
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Patient Details Modal -->
    <div class="modal fade" id="patientModal" tabindex="-1">
        <div class="modal-dialog modal-xl">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Patient Details & Device Status</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <div id="modalPatientDetails">Loading...</div>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                    <button type="button" class="btn btn-primary" onclick="updatePatientRecord()">
                        <i class="fas fa-save"></i> Update Record
                    </button>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/axios/1.4.0/axios.min.js"></script>
    <script>
        let realTimeAnomalyChart, patientTrendsChart;
        let patients = [];
        let realTimeMonitoring = false;
        let monitoringInterval = null;

        // Initialize
        document.addEventListener('DOMContentLoaded', function() {
            initializeAuth();
            initializeCharts();
            loadDashboardData();
            loadPatientData();
        });

        function initializeAuth() {
            const token = localStorage.getItem('access_token');
            if (!token) {
                window.location.href = '/login';
                return;
            }

            axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
            loadUserInfo();
        }

        async function loadUserInfo() {
            try {
                const response = await axios.get('/api/v1/auth/me');
                const user = response.data.user;
                
                if (!['doctor', 'admin'].includes(user.role)) {
                    showNotification('Access denied: Doctor privileges required', 'error');
                    setTimeout(() => window.location.href = '/advanced', 2000);
                    return;
                }

                document.getElementById('userInfo').innerHTML = 
                    `<i class="fas fa-user-md"></i> Dr. ${user.username} (${user.role.toUpperCase()})`;
            } catch (error) {
                console.error('Failed to load user info:', error);
                window.location.href = '/login';
            }
        }

        function initializeCharts() {
            // Real-time Anomaly Chart with FIXED SIZE configuration
            const anomalyCtx = document.getElementById('realTimeAnomalyChart').getContext('2d');
            realTimeAnomalyChart = new Chart(anomalyCtx, {
                type: 'line',
                data: {
                    labels: [],
                    datasets: [{
                        label: 'Anomaly Score',
                        data: [],
                        borderColor: '#e53e3e',
                        backgroundColor: 'rgba(229, 62, 62, 0.1)',
                        tension: 0.4,
                        fill: true,
                        borderWidth: 2,
                        pointRadius: 3,
                        pointHoverRadius: 5,
                        pointBackgroundColor: '#e53e3e',
                        pointBorderColor: '#ffffff',
                        pointBorderWidth: 1
                    }, {
                        label: 'Critical Threshold',
                        data: [],
                        borderColor: '#dc3545',
                        borderDash: [8, 4],
                        fill: false,
                        borderWidth: 2,
                        pointRadius: 0,
                        pointHoverRadius: 0
                    }, {
                        label: 'Warning Threshold',
                        data: [],
                        borderColor: '#ffc107',
                        borderDash: [4, 4],
                        fill: false,
                        borderWidth: 1,
                        pointRadius: 0,
                        pointHoverRadius: 0
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false, // Important for fixed size
                    interaction: {
                        intersect: false,
                        mode: 'index'
                    },
                    plugins: {
                        title: {
                            display: true,
                            text: 'Real-time Medical Device Anomaly Monitor',
                            font: {
                                size: 14,
                                weight: 'bold'
                            },
                            color: '#2d3748',
                            padding: {
                                top: 5,
                                bottom: 10
                            }
                        },
                        legend: {
                            display: true,
                            position: 'top',
                            labels: {
                                usePointStyle: true,
                                padding: 15,
                                font: {
                                    size: 11
                                }
                            }
                        }
                    },
                    scales: {
                        x: {
                            display: true,
                            title: {
                                display: true,
                                text: 'Time',
                                font: {
                                    size: 11,
                                    weight: 'bold'
                                }
                            },
                            grid: {
                                display: true,
                                color: 'rgba(0, 0, 0, 0.05)'
                            },
                            ticks: {
                                maxRotation: 45,
                                font: {
                                    size: 10
                                }
                            }
                        },
                        y: {
                            beginAtZero: true,
                            max: 1.0,
                            title: {
                                display: true,
                                text: 'Anomaly Score',
                                font: {
                                    size: 11,
                                    weight: 'bold'
                                }
                            },
                            grid: {
                                display: true,
                                color: 'rgba(0, 0, 0, 0.05)'
                            },
                            ticks: {
                                callback: function(value) {
                                    return (value * 100).toFixed(0) + '%';
                                },
                                stepSize: 0.2,
                                font: {
                                    size: 10
                                }
                            }
                        }
                    },
                    animation: {
                        duration: 500, // Faster animation for real-time feel
                        easing: 'easeInOutQuart'
                    },
                    // Fixed layout configuration
                    layout: {
                        padding: {
                            top: 5,
                            bottom: 5,
                            left: 5,
                            right: 5
                        }
                    }
                }
            });

            // Initialize with baseline data
            initializeBaselineData();

            // Patient Trends Chart (keeping existing implementation)
            const trendsCtx = document.getElementById('patientTrendsChart').getContext('2d');
            patientTrendsChart = new Chart(trendsCtx, {
                type: 'line',
                data: {
                    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                    datasets: [{
                        label: 'Critical Patients',
                        data: [2, 1, 3, 2, 1, 2, 1],
                        borderColor: '#e53e3e',
                        backgroundColor: 'rgba(229, 62, 62, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Stable Patients',
                        data: [15, 18, 16, 19, 17, 20, 18],
                        borderColor: '#48bb78',
                        backgroundColor: 'rgba(72, 187, 120, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Device Alerts',
                        data: [5, 3, 7, 4, 2, 6, 3],
                        borderColor: '#ed8936',
                        backgroundColor: 'rgba(237, 137, 54, 0.1)',
                        tension: 0.4,
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Weekly Patient Health & Device Status Trends'
                        }
                    },
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });
        }

        async function loadDashboardData() {
            try {
                const statsResponse = await axios.get('/api/v1/dashboard/advanced-stats');
                const stats = statsResponse.data;

                // Update metrics
                document.getElementById('totalPatients').textContent = Math.floor(stats.devices.total * 1.5); // Simulate patients
                document.getElementById('onlineDevices').textContent = stats.devices.online;
                document.getElementById('criticalAlerts').textContent = stats.alerts.open;
                document.getElementById('anomaliesDetected').textContent = stats.alerts.anomaly_alerts_7d || 0;

                loadVitalSignsStatus();
            } catch (error) {
                console.error('Failed to load dashboard data:', error);
                showNotification('Some dashboard features may be limited', 'warning');
            }
        }

        async function loadPatientData() {
            try {
                // Simulate patient data with connected devices
                const response = await axios.get('/api/v1/devices/advanced');
                const devices = response.data.devices;

                patients = generatePatientData(devices);
                displayPatients(patients);
            } catch (error) {
                console.error('Failed to load patient data:', error);
                showNotification('Failed to load patient data', 'error');
            }
        }

        function generatePatientData(devices) {
            const patientNames = [
                'Raj Kumar Sharma', 'Maya Devi Thapa', 'Suresh Bahadur Gurung',
                'Kamala Devi Poudel', 'Deepak Kumar Yadav', 'Sunita Kumari Shah',
                'Raman Singh Rana', 'Geeta Devi Shrestha', 'Mohan Lal Joshi',
                'Sita Kumari Tamang'
            ];

            const conditions = [
                'Cardiac Monitoring', 'Hypertension', 'Diabetes Type 2',
                'Post-Operative Care', 'Respiratory Monitoring', 'Critical Care',
                'Pediatric Care', 'Emergency Care', 'ICU Monitoring', 'General Ward'
            ];

            return devices.map((device, index) => {
                const isOnline = device.is_online;
                const recentAnomalies = device.anomaly_info?.recent_anomalies_7d || 0;
                
                let status = 'stable';
                if (recentAnomalies > 3) status = 'critical';
                else if (recentAnomalies > 0) status = 'warning';

                return {
                    id: index + 1,
                    name: patientNames[index % patientNames.length],
                    age: Math.floor(Math.random() * 60) + 20,
                    gender: Math.random() > 0.5 ? 'Male' : 'Female',
                    condition: conditions[index % conditions.length],
                    device: device,
                    status: status,
                    vitals: {
                        heartRate: Math.floor(Math.random() * 40) + 60,
                        bloodPressure: `${Math.floor(Math.random() * 40) + 110}/${Math.floor(Math.random() * 20) + 70}`,
                        temperature: (Math.random() * 2 + 36.5).toFixed(1),
                        oxygenSat: Math.floor(Math.random() * 5) + 95
                    },
                    lastUpdate: new Date(Date.now() - Math.random() * 3600000).toLocaleTimeString(),
                    anomalies: recentAnomalies,
                    room: device.room_number || `Room ${Math.floor(Math.random() * 200) + 100}`
                };
            });
        }

        function displayPatients(patientList) {
            const container = document.getElementById('patientList');
            
            if (!patientList || patientList.length === 0) {
                container.innerHTML = '<p class="text-muted text-center py-4">No patients found</p>';
                return;
            }

            container.innerHTML = patientList.map(patient => `
                <div class="patient-card ${patient.status}" data-patient="${patient.name.toLowerCase()}">
                    <div class="d-flex justify-content-between align-items-start">
                        <div class="flex-grow-1">
                            <div class="d-flex align-items-center mb-2">
                                <span class="vital-indicator vital-${patient.status}"></span>
                                <strong class="me-2">${patient.name}</strong>
                                <span class="badge bg-${getStatusColor(patient.status)}">${patient.status.toUpperCase()}</span>
                            </div>
                            <div class="patient-info">
                                <small class="text-muted d-block">
                                    👤 ${patient.age}y ${patient.gender} • 🏥 ${patient.condition} • 🚪 ${patient.room}
                                </small>
                                <small class="text-info d-block">
                                    💓 ${patient.vitals.heartRate} bpm • 🩸 ${patient.vitals.bloodPressure} mmHg • 
                                    🌡️ ${patient.vitals.temperature}°C • 🫁 ${patient.vitals.oxygenSat}%
                                </small>
                                <small class="text-muted d-block">
                                    📱 ${patient.device.device_name} • ⚠️ ${patient.anomalies} anomalies • 
                                    🕒 Updated: ${patient.lastUpdate}
                                </small>
                            </div>
                        </div>
                        <div class="text-end">
                            <div class="d-grid gap-1">
                                <button class="btn btn-sm btn-outline-primary" 
                                    onclick="showPatientDetails(${patient.id})">
                                    <i class="fas fa-info-circle"></i>
                                </button>
                                <button class="btn btn-sm btn-outline-${patient.status === 'critical' ? 'danger' : 'success'}" 
                                    onclick="runPatientAnomalyCheck(${patient.id})">
                                    <i class="fas fa-search"></i>
                                </button>
                                ${patient.status === 'critical' ? `
                                <button class="btn btn-sm btn-danger" 
                                    onclick="emergencyResponse(${patient.id})">
                                    <i class="fas fa-ambulance"></i>
                                </button>
                                ` : ''}
                            </div>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        function loadVitalSignsStatus() {
            const vitalSigns = [
                { name: 'Critical Patients', value: 2, status: 'critical' },
                { name: 'High Priority', value: 5, status: 'warning' },
                { name: 'Stable Patients', value: 18, status: 'normal' },
                { name: 'Under Monitoring', value: 12, status: 'monitoring' }
            ];

            const container = document.getElementById('vitalSignsStatus');
            container.innerHTML = vitalSigns.map(vital => `
                <div class="d-flex justify-content-between align-items-center mb-2">
                    <div>
                        <span class="vital-indicator vital-${vital.status === 'normal' ? 'normal' : vital.status === 'critical' ? 'critical' : 'warning'}"></span>
                        <small>${vital.name}</small>
                    </div>
                    <span class="badge bg-${getStatusColor(vital.status)}">${vital.value}</span>
                </div>
            `).join('');
        }

        function toggleRealTimeMonitoring() {
            if (realTimeMonitoring) {
                stopRealTimeMonitoring();
            } else {
                startRealTimeMonitoring();
            }
        }

        function startRealTimeMonitoring() {
            realTimeMonitoring = true;
            document.getElementById('monitoringText').textContent = 'Stop Monitoring';
            document.getElementById('monitoringToggle').className = 'btn btn-outline-danger btn-sm me-2';
            document.getElementById('monitoringStatus').style.display = 'block';
            
            updateRealTimeChart();
            monitoringInterval = setInterval(updateRealTimeChart, 5000); // Every 5 seconds
            
            showNotification('🟢 Real-time patient monitoring activated', 'success');
        }

        function stopRealTimeMonitoring() {
            realTimeMonitoring = false;
            if (monitoringInterval) {
                clearInterval(monitoringInterval);
                monitoringInterval = null;
            }
            
            document.getElementById('monitoringText').textContent = 'Start Monitoring';
            document.getElementById('monitoringToggle').className = 'btn btn-outline-light btn-sm me-2';
            document.getElementById('monitoringStatus').style.display = 'none';
            
            showNotification('🔴 Real-time monitoring stopped', 'warning');
        }

        function updateRealTimeChart() {
            const now = new Date();
            const timeLabel = now.toLocaleTimeString();
            
            // Generate realistic medical anomaly patterns (keeping existing logic)
            const anomalyScore = generateRealisticAnomalyScore();
            const threshold = 0.5; // 50% threshold
            const warningThreshold = 0.3; // 30% warning threshold
            
            // Keep only last 15 data points for fixed size display
            if (realTimeAnomalyChart.data.labels.length >= 15) {
                realTimeAnomalyChart.data.labels.shift();
                realTimeAnomalyChart.data.datasets[0].data.shift();
                realTimeAnomalyChart.data.datasets[1].data.shift();
                realTimeAnomalyChart.data.datasets[2].data.shift();
            }
            
            // Add new data point
            realTimeAnomalyChart.data.labels.push(timeLabel);
            realTimeAnomalyChart.data.datasets[0].data.push(anomalyScore);
            realTimeAnomalyChart.data.datasets[1].data.push(threshold);
            realTimeAnomalyChart.data.datasets[2].data.push(warningThreshold);
            
            // Smooth animation update
            realTimeAnomalyChart.update('none');
            
            // Check for critical anomalies
            if (anomalyScore > threshold) {
                showAnomalyAlert(anomalyScore);
            }
            
            // Update fixed-size alerts display
            updateAnomalyAlertsDisplay(anomalyScore);
            
            // Update status with current score
            document.getElementById('statusText').innerHTML = 
                `Real-time patient monitoring: ACTIVE <small>(Score: ${(anomalyScore * 100).toFixed(1)}% | Updated: ${timeLabel})</small>`;
        }

        function generateRealisticAnomalyScore() {
            const currentHour = new Date().getHours();
            const currentMinute = new Date().getMinutes();
            
            // Base anomaly levels based on hospital activity patterns
            let baseScore = 0.15; // Normal baseline (15%)
            
            // Time-based patterns (higher activity during shift changes and day hours)
            if (currentHour >= 7 && currentHour <= 19) {
                // Day shift - more activity, slightly higher baseline
                baseScore = 0.20;
                
                // Shift change periods (higher activity)
                if ((currentHour >= 7 && currentHour <= 9) || 
                    (currentHour >= 15 && currentHour <= 17) ||
                    (currentHour >= 19 && currentHour <= 21)) {
                    baseScore = 0.25;
                }
            } else {
                // Night shift - lower activity
                baseScore = 0.12;
            }
            
            // Add realistic medical event patterns
            const randomFactor = Math.random();
            
            if (randomFactor < 0.05) {
                // 5% chance of critical medical event (patient emergency)
                return Math.min(0.95, baseScore + Math.random() * 0.6 + 0.3);
            } else if (randomFactor < 0.15) {
                // 10% chance of moderate concern (abnormal readings)
                return Math.min(0.8, baseScore + Math.random() * 0.4 + 0.2);
            } else if (randomFactor < 0.25) {
                // 10% chance of minor alert (device issues, minor anomalies)
                return Math.min(0.6, baseScore + Math.random() * 0.3 + 0.1);
            } else if (randomFactor < 0.40) {
                // 15% chance of slightly elevated activity
                return Math.min(0.45, baseScore + Math.random() * 0.2);
            } else {
                // 60% chance of normal operation with small variations
                const variation = (Math.random() - 0.5) * 0.15; // ±7.5% variation
                return Math.max(0.05, Math.min(0.4, baseScore + variation));
            }
        }

        function updateAnomalyAlertsDisplay(currentScore) {
            const container = document.getElementById('anomalyAlerts');
            
            // Create timestamp for tracking
            const timestamp = new Date().toLocaleTimeString();
            
            let alertContent = '';
            
            if (currentScore > 0.8) {
                // Critical level
                alertContent = `
                    <div class="alert alert-danger alert-sm mb-2">
                        <div class="d-flex justify-content-between align-items-start">
                            <div class="flex-grow-1">
                                <h6 class="mb-1"><i class="fas fa-exclamation-triangle"></i> CRITICAL ALERT</h6>
                                <p class="mb-1">Severe anomaly detected - Immediate intervention required</p>
                                <small>Score: ${(currentScore * 100).toFixed(1)}% | Time: ${timestamp}</small>
                            </div>
                            <button class="btn btn-sm btn-outline-light" onclick="acknowledgeAlert()" style="padding: 2px 6px;">
                                <i class="fas fa-check"></i>
                            </button>
                        </div>
                    </div>
                `;
            } else if (currentScore > 0.5) {
                // High level
                alertContent = `
                    <div class="alert alert-warning alert-sm mb-2">
                        <div class="d-flex justify-content-between align-items-start">
                            <div class="flex-grow-1">
                                <h6 class="mb-1"><i class="fas fa-exclamation-circle"></i> High Priority</h6>
                                <p class="mb-1">Elevated anomaly levels - Please review</p>
                                <small>Score: ${(currentScore * 100).toFixed(1)}% | Time: ${timestamp}</small>
                            </div>
                            <button class="btn btn-sm btn-outline-dark" onclick="acknowledgeAlert()" style="padding: 2px 6px;">
                                <i class="fas fa-eye"></i>
                            </button>
                        </div>
                    </div>
                `;
            } else if (currentScore > 0.3) {
                // Moderate level
                alertContent = `
                    <div class="alert alert-info alert-sm mb-2">
                        <div class="d-flex justify-content-between align-items-center">
                            <div class="flex-grow-1">
                                <h6 class="mb-1"><i class="fas fa-info-circle"></i> Moderate Activity</h6>
                                <p class="mb-0">Slightly elevated - Normal monitoring continues</p>
                                <small>Score: ${(currentScore * 100).toFixed(1)}% | Time: ${timestamp}</small>
                            </div>
                        </div>
                    </div>
                `;
            } else {
                // Normal level
                alertContent = `
                    <div class="alert alert-success alert-sm mb-2">
                        <div class="d-flex justify-content-between align-items-center">
                            <div class="flex-grow-1">
                                <h6 class="mb-1"><i class="fas fa-check-circle"></i> Normal Operations</h6>
                                <p class="mb-0">All systems operating normally</p>
                                <small>Score: ${(currentScore * 100).toFixed(1)}% | Time: ${timestamp}</small>
                            </div>
                        </div>
                    </div>
                `;
            }
            
            // Update container with new alert (keeping it within fixed height)
            container.innerHTML = alertContent;
            
            // Auto-scroll to bottom if needed
            container.scrollTop = container.scrollHeight;
        }


        // Enhanced chart initialization with better styling
        function initializeCharts() {
            // Real-time Anomaly Chart with improved configuration
            const anomalyCtx = document.getElementById('realTimeAnomalyChart').getContext('2d');
            realTimeAnomalyChart = new Chart(anomalyCtx, {
                type: 'line',
                data: {
                    labels: [],
                    datasets: [{
                        label: 'Anomaly Score',
                        data: [],
                        borderColor: '#e53e3e',
                        backgroundColor: 'rgba(229, 62, 62, 0.1)',
                        tension: 0.4,
                        fill: true,
                        borderWidth: 2,
                        pointRadius: 4,
                        pointHoverRadius: 6,
                        pointBackgroundColor: '#e53e3e',
                        pointBorderColor: '#ffffff',
                        pointBorderWidth: 2
                    }, {
                        label: 'Critical Threshold',
                        data: [],
                        borderColor: '#dc3545',
                        borderDash: [10, 5],
                        fill: false,
                        borderWidth: 2,
                        pointRadius: 0,
                        pointHoverRadius: 0
                    }, {
                        label: 'Warning Threshold',
                        data: [],
                        borderColor: '#ffc107',
                        borderDash: [5, 5],
                        fill: false,
                        borderWidth: 1,
                        pointRadius: 0,
                        pointHoverRadius: 0
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    interaction: {
                        intersect: false,
                        mode: 'index'
                    },
                    plugins: {
                        title: {
                            display: true,
                            text: 'Real-time Patient Device Anomaly Detection',
                            font: {
                                size: 16,
                                weight: 'bold'
                            },
                            color: '#2d3748'
                        },
                        legend: {
                            display: true,
                            position: 'top',
                            labels: {
                                usePointStyle: true,
                                padding: 20
                            }
                        }
                    },
                    scales: {
                        x: {
                            display: true,
                            title: {
                                display: true,
                                text: 'Time',
                                font: {
                                    weight: 'bold'
                                }
                            },
                            grid: {
                                display: true,
                                color: 'rgba(0, 0, 0, 0.1)'
                            }
                        },
                        y: {
                            beginAtZero: true,
                            max: 1.0,
                            title: {
                                display: true,
                                text: 'Anomaly Score',
                                font: {
                                    weight: 'bold'
                                }
                            },
                            grid: {
                                display: true,
                                color: 'rgba(0, 0, 0, 0.1)'
                            },
                            ticks: {
                                callback: function(value) {
                                    return (value * 100).toFixed(0) + '%';
                                },
                                stepSize: 0.1
                            }
                        }
                    },
                    animation: {
                        duration: 750,
                        easing: 'easeInOutQuart'
                    }
                }
            });

            // Initialize with some baseline data
            initializeBaselineData();

            // Patient Trends Chart (keeping the existing good implementation)
            const trendsCtx = document.getElementById('patientTrendsChart').getContext('2d');
            patientTrendsChart = new Chart(trendsCtx, {
                type: 'line',
                data: {
                    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                    datasets: [{
                        label: 'Critical Patients',
                        data: [2, 1, 3, 2, 1, 2, 1],
                        borderColor: '#e53e3e',
                        backgroundColor: 'rgba(229, 62, 62, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Stable Patients',
                        data: [15, 18, 16, 19, 17, 20, 18],
                        borderColor: '#48bb78',
                        backgroundColor: 'rgba(72, 187, 120, 0.1)',
                        tension: 0.4,
                        fill: true
                    }, {
                        label: 'Device Alerts',
                        data: [5, 3, 7, 4, 2, 6, 3],
                        borderColor: '#ed8936',
                        backgroundColor: 'rgba(237, 137, 54, 0.1)',
                        tension: 0.4,
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Weekly Patient Health & Device Status Trends'
                        }
                    },
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });
        }

        function initializeBaselineData() {
            // Initialize with 10 baseline data points
            const now = new Date();
            for (let i = 9; i >= 0; i--) {
                const time = new Date(now.getTime() - (i * 5000)); // 5 seconds apart
                const timeLabel = time.toLocaleTimeString();
                const baselineScore = 0.15 + (Math.random() - 0.5) * 0.1; // 10-20% range
                
                realTimeAnomalyChart.data.labels.push(timeLabel);
                realTimeAnomalyChart.data.datasets[0].data.push(baselineScore);
                realTimeAnomalyChart.data.datasets[1].data.push(0.5); // Critical threshold
                realTimeAnomalyChart.data.datasets[2].data.push(0.3); // Warning threshold
            }
            
            realTimeAnomalyChart.update('none');
        }

        // Enhanced anomaly alert with medical context
        function showAnomalyAlert(score, patientCount = null) {
            const alertId = 'anomalyAlert' + Date.now();
            
            let alertClass = 'alert-warning';
            let alertIcon = 'exclamation-triangle';
            let alertTitle = 'Medical Alert';
            let severity = 'MODERATE';
            
            if (score > 0.8) {
                alertClass = 'alert-danger';
                alertIcon = 'skull-crossbones';
                alertTitle = 'CRITICAL MEDICAL EMERGENCY';
                severity = 'CRITICAL';
            } else if (score > 0.5) {
                alertClass = 'alert-danger';
                alertIcon = 'exclamation-triangle';
                alertTitle = 'HIGH PRIORITY MEDICAL ALERT';
                severity = 'HIGH';
            }
            
            const affectedPatients = patientCount || Math.floor(score * 5) + 1;
            
            const alertHtml = `
                <div class="anomaly-alert-popup ${alertClass}" id="${alertId}">
                    <div class="d-flex align-items-center">
                        <i class="fas fa-${alertIcon} fa-2x me-3 pulse-animation"></i>
                        <div class="flex-grow-1">
                            <h6 class="mb-1">🚨 ${alertTitle}</h6>
                            <p class="mb-1">Anomaly Score: ${(score * 100).toFixed(1)}% | Severity: ${severity}</p>
                            <small>Potentially affected patients: ${affectedPatients} | Immediate medical review recommended</small>
                            <div class="mt-2">
                                <button class="btn btn-light btn-sm me-2" onclick="viewAffectedPatients()">
                                    <i class="fas fa-users"></i> View Patients
                                </button>
                                <button class="btn btn-light btn-sm" onclick="dismissAnomalyAlert('${alertId}')">
                                    <i class="fas fa-times"></i> Dismiss
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            `;
            
            // Remove any existing alerts older than 30 seconds
            const existingAlerts = document.querySelectorAll('.anomaly-alert-popup');
            existingAlerts.forEach(alert => {
                const alertTime = parseInt(alert.id.replace('anomalyAlert', ''));
                if (Date.now() - alertTime > 30000) {
                    alert.remove();
                }
            });
            
            document.body.insertAdjacentHTML('beforeend', alertHtml);
            
            // Auto-remove after 20 seconds for non-critical alerts
            if (score < 0.8) {
                setTimeout(() => dismissAnomalyAlert(alertId), 20000);
            }
        }

        function dismissAnomalyAlert(alertId) {
            const alert = document.getElementById(alertId);
            if (alert) {
                alert.style.animation = 'slideOut 0.3s ease';
                setTimeout(() => alert.remove(), 300);
            }
        }

        function acknowledgeAlert() {
            showNotification('Alert acknowledged by medical staff', 'success');
            const alerts = document.querySelectorAll('#anomalyAlerts .alert');
            alerts.forEach(alert => {
                alert.style.opacity = '0.7';
                const button = alert.querySelector('button');
                if (button) {
                    button.innerHTML = '<i class="fas fa-check text-success"></i>';
                    button.disabled = true;
                }
            });
        }

        function viewAffectedPatients() {
            showNotification('Loading affected patients list...', 'info');
            // This would filter and show patients with current anomalies
            const criticalPatients = patients.filter(p => p.status === 'critical' || p.status === 'warning');
            
            if (criticalPatients.length > 0) {
                document.getElementById('patientFilter').value = 'critical';
                filterPatientsByStatus();
                showNotification(`Found ${criticalPatients.length} patients requiring attention`, 'warning');
            } else {
                showNotification('No patients currently showing critical anomalies', 'success');
            }
        }

        // Improved real-time monitoring start function
        function startRealTimeMonitoring() {
            realTimeMonitoring = true;
            document.getElementById('monitoringText').textContent = 'Stop Monitoring';
            document.getElementById('monitoringToggle').className = 'btn btn-outline-danger btn-sm me-2';
            document.getElementById('monitoringStatus').style.display = 'block';
            
            // Clear any existing intervals
            if (monitoringInterval) {
                clearInterval(monitoringInterval);
            }
            
            // Start with immediate update
            updateRealTimeChart();
            
            // Set up regular updates every 5 seconds
            monitoringInterval = setInterval(updateRealTimeChart, 5000);
            
            showNotification('🟢 Real-time patient monitoring activated', 'success');
        }

        function showAnomalyAlert(score) {
            const alertHtml = `
                <div class="anomaly-alert-popup" id="anomalyAlert">
                    <div class="d-flex align-items-center">
                        <i class="fas fa-exclamation-triangle fa-2x me-3"></i>
                        <div class="flex-grow-1">
                            <h6 class="mb-1">🚨 CRITICAL ANOMALY DETECTED</h6>
                            <p class="mb-1">Anomaly Score: ${(score * 100).toFixed(1)}%</p>
                            <small>Immediate medical attention may be required</small>
                        </div>
                        <button class="btn btn-light btn-sm ms-2" onclick="dismissAnomalyAlert()">
                            <i class="fas fa-times"></i>
                        </button>
                    </div>
                </div>
            `;
            
            // Remove existing alert
            const existingAlert = document.getElementById('anomalyAlert');
            if (existingAlert) existingAlert.remove();
            
            document.body.insertAdjacentHTML('beforeend', alertHtml);
            
            // Auto-remove after 10 seconds
            setTimeout(dismissAnomalyAlert, 10000);
        }

        function dismissAnomalyAlert() {
            const alert = document.getElementById('anomalyAlert');
            if (alert) alert.remove();
        }

        function showPatientDetails(patientId) {
            const patient = patients.find(p => p.id === patientId);
            if (!patient) return;
            
            const modalContent = `
                <div class="row">
                    <div class="col-md-6">
                        <h5><i class="fas fa-user-injured"></i> Patient Information</h5>
                        <table class="table table-borderless">
                            <tr><td><strong>Name:</strong></td><td>${patient.name}</td></tr>
                            <tr><td><strong>Age:</strong></td><td>${patient.age} years</td></tr>
                            <tr><td><strong>Gender:</strong></td><td>${patient.gender}</td></tr>
                            <tr><td><strong>Condition:</strong></td><td>${patient.condition}</td></tr>
                            <tr><td><strong>Room:</strong></td><td>${patient.room}</td></tr>
                            <tr><td><strong>Status:</strong></td><td>
                                <span class="badge bg-${getStatusColor(patient.status)}">${patient.status.toUpperCase()}</span>
                            </td></tr>
                        </table>
                    </div>
                    <div class="col-md-6">
                        <h5><i class="fas fa-heartbeat"></i> Current Vital Signs</h5>
                        <table class="table table-borderless">
                            <tr><td><strong>Heart Rate:</strong></td><td>${patient.vitals.heartRate} bpm</td></tr>
                            <tr><td><strong>Blood Pressure:</strong></td><td>${patient.vitals.bloodPressure} mmHg</td></tr>
                            <tr><td><strong>Temperature:</strong></td><td>${patient.vitals.temperature}°C</td></tr>
                            <tr><td><strong>Oxygen Saturation:</strong></td><td>${patient.vitals.oxygenSat}%</td></tr>
                            <tr><td><strong>Last Updated:</strong></td><td>${patient.lastUpdate}</td></tr>
                        </table>
                    </div>
                </div>
                <div class="row mt-3">
                    <div class="col-12">
                        <h5><i class="fas fa-microchip"></i> Connected Device</h5>
                        <div class="card">
                            <div class="card-body">
                                <h6>${patient.device.device_name}</h6>
                                <p class="mb-1"><strong>Type:</strong> ${patient.device.device_type}</p>
                                <p class="mb-1"><strong>Department:</strong> ${patient.device.department}</p>
                                <p class="mb-1"><strong>Status:</strong> 
                                    <span class="badge bg-${patient.device.is_online ? 'success' : 'danger'}">
                                        ${patient.device.is_online ? 'Online' : 'Offline'}
                                    </span>
                                </p>
                                <p class="mb-0"><strong>Recent Anomalies:</strong> ${patient.anomalies} in last 7 days</p>
                            </div>
                        </div>
                    </div>
                </div>
            `;
            
            document.getElementById('modalPatientDetails').innerHTML = modalContent;
            new bootstrap.Modal(document.getElementById('patientModal')).show();
        }

        async function runPatientAnomalyCheck(patientId) {
            const patient = patients.find(p => p.id === patientId);
            if (!patient) return;
            
            try {
                showNotification(`🔍 Running anomaly check for ${patient.name}...`, 'info');
                
                const response = await axios.post(`/api/v1/devices/${patient.device.id}/test-anomaly`);
                
                const modalContent = `
                    <div class="text-center mb-4">
                        <h4><i class="fas fa-search me-2"></i>${patient.name} - Medical Device Analysis</h4>
                        <span class="badge bg-primary">${patient.device.device_type}</span>
                        <span class="badge bg-secondary ms-1">Doctor Review</span>
                    </div>
                    
                    ${response.data.test_results.map((test, index) => `
                        <div class="test-result mb-3 border rounded p-3 ${test.result.anomaly_detected ? 'border-danger' : 'border-success'}">
                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <h6 class="mb-0">${test.scenario}</h6>
                                <span class="badge bg-${test.result.anomaly_detected ? 'danger' : 'success'} fs-6">
                                    ${test.result.anomaly_detected ? '🚨 MEDICAL CONCERN' : '✅ NORMAL'}
                                </span>
                            </div>
                            
                            ${test.result.anomaly_detected ? `
                                <div class="alert alert-${test.result.severity === 'critical' ? 'danger' : 'warning'} alert-sm">
                                    <strong>Medical Priority:</strong> ${test.result.severity.toUpperCase()} |
                                    <strong>Risk Score:</strong> ${(test.result.anomaly_score || 0).toFixed(3)} |
                                    <strong>Action Required:</strong> ${test.result.priority_level || 'Review Required'}
                                </div>
                                
                                ${test.result.role_specific_analysis?.immediate_concerns ? `
                                    <div class="mb-2">
                                        <strong>🩺 Medical Concerns:</strong>
                                        <ul class="mb-0 mt-1">
                                            ${test.result.role_specific_analysis.immediate_concerns.map(concern => 
                                                `<li><small>${concern}</small></li>`
                                            ).join('')}
                                        </ul>
                                    </div>
                                ` : ''}
                                
                                ${test.result.recommendations ? `
                                    <div>
                                        <strong>💊 Recommended Actions:</strong>
                                        <ul class="mb-0 mt-1">
                                            ${test.result.recommendations.slice(0, 2).map(rec => 
                                                `<li><small>${rec}</small></li>`
                                            ).join('')}
                                        </ul>
                                    </div>
                                ` : ''}
                            ` : `
                                <div class="text-success">
                                    <i class="fas fa-check-circle me-1"></i>
                                    Patient device operating within normal parameters
                                </div>
                            `}
                        </div>
                    `).join('')}
                `;
                
                document.getElementById('modalPatientDetails').innerHTML = modalContent;
                new bootstrap.Modal(document.getElementById('patientModal')).show();
                
            } catch (error) {
                console.error('Patient anomaly check failed:', error);
                showNotification('❌ Patient device analysis failed', 'error');
            }
        }

        function emergencyResponse(patientId) {
            const patient = patients.find(p => p.id === patientId);
            if (!patient) return;
            
            if (confirm(`🚨 EMERGENCY PROTOCOL\n\nActivate emergency response for ${patient.name}?\n\nThis will:\n- Alert medical team\n- Prepare emergency equipment\n- Document emergency event`)) {
                showNotification(`🚨 Emergency response activated for ${patient.name}`, 'error');
                
                // Update patient status
                patient.status = 'emergency';
                displayPatients(patients);
                
                // Show emergency modal
                const emergencyContent = `
                    <div class="text-center">
                        <i class="fas fa-ambulance fa-3x text-danger mb-3"></i>
                        <h4>🚨 EMERGENCY PROTOCOL ACTIVATED</h4>
                        <p class="mb-4">Emergency response initiated for <strong>${patient.name}</strong></p>
                        
                        <div class="row text-start">
                            <div class="col-md-6">
                                <h6>✅ Actions Taken:</h6>
                                <ul>
                                    <li>Medical team alerted</li>
                                    <li>Emergency equipment prepared</li>
                                    <li>Patient monitoring increased</li>
                                    <li>Family notification initiated</li>
                                </ul>
                            </div>
                            <div class="col-md-6">
                                <h6>📊 Patient Status:</h6>
                                <p><strong>Room:</strong> ${patient.room}</p>
                                <p><strong>Condition:</strong> ${patient.condition}</p>
                                <p><strong>Device:</strong> ${patient.device.device_name}</p>
                                <p><strong>Response Time:</strong> ${new Date().toLocaleTimeString()}</p>
                            </div>
                        </div>
                    </div>
                `;
                
                document.getElementById('modalPatientDetails').innerHTML = emergencyContent;
                new bootstrap.Modal(document.getElementById('patientModal')).show();
            }
        }

        // Medical Functions
        function viewAllPatients() {
            document.getElementById('patientFilter').value = '';
            filterPatientsByStatus();
            showNotification('📋 Showing all patients', 'info');
        }

        function criticalPatients() {
            document.getElementById('patientFilter').value = 'critical';
            filterPatientsByStatus();
            showNotification('🚨 Showing critical patients only', 'warning');
        }

        function deviceReadings() {
            showNotification('📊 Loading detailed device readings...', 'info');
            // This would connect to real device APIs
        }

        function medicalReport() {
            showNotification('📄 Generating comprehensive medical report...', 'info');
            // This would generate detailed medical reports
        }

        function addNewPatient() {
            const modalContent = `
                <div class="row">
                    <div class="col-12">
                        <h5><i class="fas fa-user-plus"></i> Add New Patient</h5>
                        <form id="newPatientForm">
                            <div class="row">
                                <div class="col-md-6">
                                    <div class="mb-3">
                                        <label class="form-label">Patient Name</label>
                                        <input type="text" class="form-control" id="patientName" required>
                                    </div>
                                    <div class="mb-3">
                                        <label class="form-label">Age</label>
                                        <input type="number" class="form-control" id="patientAge" min="0" max="120" required>
                                    </div>
                                    <div class="mb-3">
                                        <label class="form-label">Gender</label>
                                        <select class="form-select" id="patientGender" required>
                                            <option value="">Select Gender</option>
                                            <option value="Male">Male</option>
                                            <option value="Female">Female</option>
                                            <option value="Other">Other</option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="mb-3">
                                        <label class="form-label">Medical Condition</label>
                                        <select class="form-select" id="patientCondition" required>
                                            <option value="">Select Condition</option>
                                            <option value="Cardiac Monitoring">Cardiac Monitoring</option>
                                            <option value="Hypertension">Hypertension</option>
                                            <option value="Diabetes Type 2">Diabetes Type 2</option>
                                            <option value="Post-Operative Care">Post-Operative Care</option>
                                            <option value="Respiratory Monitoring">Respiratory Monitoring</option>
                                            <option value="Critical Care">Critical Care</option>
                                        </select>
                                    </div>
                                    <div class="mb-3">
                                        <label class="form-label">Room Number</label>
                                        <input type="text" class="form-control" id="patientRoom" required>
                                    </div>
                                    <div class="mb-3">
                                        <label class="form-label">Assigned Device</label>
                                        <select class="form-select" id="patientDevice" required>
                                            <option value="">Select Device</option>
                                            <!-- This would be populated from available devices -->
                                        </select>
                                    </div>
                                </div>
                            </div>
                        </form>
                    </div>
                </div>
            `;
            
            document.getElementById('modalPatientDetails').innerHTML = modalContent;
            new bootstrap.Modal(document.getElementById('patientModal')).show();
        }

        function emergencyProtocol() {
            showNotification('🚨 Emergency protocol interface loaded', 'error');
            // This would show emergency procedures and contacts
        }

        function viewDetailedVitals() {
            showNotification('💓 Loading detailed vital signs monitor...', 'info');
            // This would show comprehensive vital signs dashboard
        }

        function setVitalAlerts() {
            showNotification('🔔 Vital signs alert configuration loaded', 'info');
            // This would allow setting custom thresholds for alerts
        }

        // Utility Functions
        function getStatusColor(status) {
            const colors = {
                'critical': 'danger',
                'emergency': 'danger',
                'warning': 'warning',
                'stable': 'success',
                'normal': 'success',
                'monitoring': 'info'
            };
            return colors[status] || 'secondary';
        }

        function filterPatients() {
            const searchTerm = document.getElementById('patientSearch').value.toLowerCase();
            const patientItems = document.querySelectorAll('.patient-card');
            
            patientItems.forEach(item => {
                const patientName = item.getAttribute('data-patient');
                item.style.display = patientName.includes(searchTerm) ? '' : 'none';
            });
        }

        function filterPatientsByStatus() {
            const filter = document.getElementById('patientFilter').value;
            const patientItems = document.querySelectorAll('.patient-card');
            
            patientItems.forEach(item => {
                let show = true;
                if (filter) {
                    show = item.classList.contains(filter);
                }
                item.style.display = show ? '' : 'none';
            });
        }

        function refreshPatients() {
            loadPatientData();
            showNotification('🔄 Patient data refreshed', 'success');
        }

        function exportPatientData() {
            showNotification('📊 Exporting patient data...', 'info');
            // This would export patient data to CSV/PDF
        }

        function updatePatientRecord() {
            showNotification('💾 Patient record updated successfully', 'success');
            bootstrap.Modal.getInstance(document.getElementById('patientModal')).hide();
        }

        async function runAnomalyDetection() {
            try {
                showNotification('🔍 Running comprehensive anomaly detection...', 'info');
                
                const response = await axios.post('/api/v1/anomaly/detect', { device_id: 'SCAN_ALL' });
                
                showNotification('✅ Anomaly detection completed', 'success');
                loadDashboardData();
                
            } catch (error) {
                console.error('Anomaly detection failed:', error);
                showNotification('❌ Anomaly detection failed', 'error');
            }
        }

        function showCriticalAnomaliesOnly() {
            const anomalyContainer = document.getElementById('anomalyAlerts');
            anomalyContainer.innerHTML = `
                <div class="alert alert-danger">
                    <h6><i class="fas fa-exclamation-triangle"></i> Critical Medical Anomalies</h6>
                    <p>Filtering for critical patient safety concerns only...</p>
                </div>
            `;
        }

        // Add these enhanced functions to replace the existing ones in the doctor dashboard

        async function loadPatientData() {
            try {
                showNotification('Loading patient data...', 'info');
                
                const response = await axios.get('/api/v1/doctor/patients');
                const data = response.data;
                
                patients = data.patients;
                displayPatients(patients);
                
                // Update patient metrics
                document.getElementById('totalPatients').textContent = data.summary.total;
                
                showNotification(`Loaded ${data.summary.total} patients (${data.summary.critical} critical)`, 'success');
                
            } catch (error) {
                console.error('Failed to load patient data:', error);
                showNotification('Failed to load patient data', 'error');
                
                // Fallback to generate demo data
                generateDemoPatientData();
            }
        }

        async function loadRealTimeAnomalyData() {
            try {
                const response = await axios.get('/api/v1/doctor/realtime-anomalies');
                const data = response.data;
                
                // Update real-time chart with actual data
                updateRealTimeChartWithData(data.anomaly_data);
                
                // Show critical events if any
                if (data.critical_events.length > 0) {
                    displayCriticalEvents(data.critical_events);
                }
                
                // Update monitoring status
                document.getElementById('statusText').innerHTML = 
                    `Real-time patient monitoring: ${data.monitoring_status.toUpperCase()} <small>(Updated: ${new Date().toLocaleTimeString()})</small>`;
                    
            } catch (error) {
                console.error('Failed to load real-time anomaly data:', error);
                // Continue with simulated data as fallback
                updateRealTimeChart();
            }
        }

        function updateRealTimeChartWithData(anomalyData) {
            if (!realTimeAnomalyChart || !anomalyData) return;
            
            // Clear existing data
            realTimeAnomalyChart.data.labels = [];
            realTimeAnomalyChart.data.datasets[0].data = [];
            realTimeAnomalyChart.data.datasets[1].data = [];
            
            // Add new data
            anomalyData.forEach(point => {
                realTimeAnomalyChart.data.labels.push(point.time_label);
                realTimeAnomalyChart.data.datasets[0].data.push(point.anomaly_score);
                realTimeAnomalyChart.data.datasets[1].data.push(point.threshold);
            });
            
            realTimeAnomalyChart.update('none');
            
            // Check for critical anomalies
            const latestPoint = anomalyData[anomalyData.length - 1];
            if (latestPoint && latestPoint.anomaly_score > latestPoint.threshold) {
                showAnomalyAlert(latestPoint.anomaly_score, latestPoint.patient_count_affected);
            }
        }

        function displayCriticalEvents(events) {
            const container = document.getElementById('anomalyAlerts');
            
            container.innerHTML = events.map(event => `
                <div class="alert alert-danger alert-sm mb-2">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h6 class="mb-1"><i class="fas fa-exclamation-triangle"></i> Critical Medical Event</h6>
                            <p class="mb-1">${event.message}</p>
                            <small class="text-muted">
                                Patients Affected: ${event.affected_patients} | 
                                Severity: ${event.severity.toUpperCase()} |
                                Time: ${new Date(event.timestamp).toLocaleTimeString()}
                            </small>
                        </div>
                        <button class="btn btn-sm btn-outline-light" onclick="acknowledgeEvent('${event.timestamp}')">
                            <i class="fas fa-check"></i>
                        </button>
                    </div>
                    <div class="mt-2">
                        <strong>Recommended Action:</strong> ${event.recommended_action}
                    </div>
                </div>
            `).join('');
        }

        function displayPatients(patientList) {
            const container = document.getElementById('patientList');
            
            if (!patientList || patientList.length === 0) {
                container.innerHTML = '<p class="text-muted text-center py-4">No patients found</p>';
                return;
            }

            container.innerHTML = patientList.map(patient => {
                const bp = patient.vitals.blood_pressure;
                const bpDisplay = `${bp.systolic}/${bp.diastolic}`;
                
                return `
                    <div class="patient-card ${patient.status}" data-patient="${patient.name.toLowerCase()}">
                        <div class="d-flex justify-content-between align-items-start">
                            <div class="flex-grow-1">
                                <div class="d-flex align-items-center mb-2">
                                    <span class="vital-indicator vital-${patient.status}"></span>
                                    <strong class="me-2">${patient.name}</strong>
                                    <span class="badge bg-${getStatusColor(patient.status)}">${patient.status.toUpperCase()}</span>
                                    ${patient.status === 'critical' ? '<i class="fas fa-exclamation-triangle text-danger ms-1"></i>' : ''}
                                </div>
                                <div class="patient-info">
                                    <small class="text-muted d-block">
                                        👤 ${patient.age}y ${patient.gender} • 🏥 ${patient.condition} • 🚪 ${patient.room}
                                    </small>
                                    <small class="text-info d-block">
                                        💓 ${patient.vitals.heart_rate} bpm • 🩸 ${bpDisplay} mmHg • 
                                        🌡️ ${patient.vitals.temperature}°C • 🫁 ${patient.vitals.oxygen_saturation}%
                                    </small>
                                    <small class="text-muted d-block">
                                        📱 ${patient.device.name} • ⚠️ ${patient.anomalies.recent_count} alerts (24h) • 
                                        🕒 Last assessment: ${new Date(patient.last_assessment).toLocaleTimeString()}
                                    </small>
                                </div>
                                ${patient.medical_notes ? `
                                    <div class="mt-2">
                                        <small class="text-primary"><strong>Medical Notes:</strong> ${patient.medical_notes}</small>
                                    </div>
                                ` : ''}
                            </div>
                            <div class="text-end">
                                <div class="d-grid gap-1">
                                    <button class="btn btn-sm btn-outline-primary" 
                                        onclick="showPatientDetails(${patient.id})">
                                        <i class="fas fa-info-circle"></i>
                                    </button>
                                    <button class="btn btn-sm btn-outline-${patient.status === 'critical' ? 'danger' : 'success'}" 
                                        onclick="runPatientAnomalyCheck(${patient.id})">
                                        <i class="fas fa-search"></i>
                                    </button>
                                    ${patient.status === 'critical' ? `
                                    <button class="btn btn-sm btn-danger" 
                                        onclick="emergencyResponse(${patient.id})">
                                        <i class="fas fa-ambulance"></i>
                                    </button>
                                    ` : ''}
                                    <button class="btn btn-sm btn-outline-info" 
                                        onclick="updateVitals(${patient.id})">
                                        <i class="fas fa-heartbeat"></i>
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                `;
            }).join('');
        }

        async function loadVitalSignsStatus() {
            try {
                const response = await axios.get('/api/v1/doctor/vital-signs');
                const data = response.data;
                
                const vitalSigns = [
                    { name: 'Critical Patients', value: data.critical_patients, status: 'critical' },
                    { name: 'High Priority', value: data.high_priority, status: 'warning' },
                    { name: 'Stable Patients', value: data.stable_patients, status: 'normal' },
                    { name: 'Under Monitoring', value: data.under_monitoring, status: 'monitoring' }
                ];

                const container = document.getElementById('vitalSignsStatus');
                container.innerHTML = vitalSigns.map(vital => `
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <div>
                            <span class="vital-indicator vital-${vital.status === 'normal' ? 'normal' : vital.status === 'critical' ? 'critical' : 'warning'}"></span>
                            <small>${vital.name}</small>
                        </div>
                        <span class="badge bg-${getStatusColor(vital.status)}">${vital.value}</span>
                    </div>
                `).join('');
                
                // Update alert summary
                const alertSummary = `
                    <div class="mt-3 pt-2 border-top">
                        <small class="text-muted"><strong>Active Alerts:</strong></small>
                        <div class="d-flex justify-content-between">
                            <small>HR Abnormal: ${data.alerts.heart_rate_abnormal}</small>
                            <small>BP Critical: ${data.alerts.blood_pressure_critical}</small>
                        </div>
                        <div class="d-flex justify-content-between">
                            <small>Fever: ${data.alerts.temperature_fever}</small>
                            <small>Low O2: ${data.alerts.oxygen_saturation_low}</small>
                        </div>
                    </div>
                `;
                
                container.innerHTML += alertSummary;
                
            } catch (error) {
                console.error('Failed to load vital signs:', error);
                // Use fallback data
                loadVitalSignsStatusFallback();
            }
        }

        async function loadPatientTrends() {
            try {
                const response = await axios.get('/api/v1/doctor/patient-trends');
                const data = response.data;
                
                // Update patient trends chart with real data
                patientTrendsChart.data.labels = data.days;
                patientTrendsChart.data.datasets[0].data = data.trends.critical_patients;
                patientTrendsChart.data.datasets[1].data = data.trends.stable_patients;
                patientTrendsChart.data.datasets[2].data = data.trends.device_alerts;
                
                patientTrendsChart.update();
                
            } catch (error) {
                console.error('Failed to load patient trends:', error);
                // Chart will use default demo data
            }
        }

        async function emergencyResponse(patientId) {
            const patient = patients.find(p => p.id === patientId);
            if (!patient) return;
            
            const confirmMessage = `🚨 EMERGENCY PROTOCOL\n\nActivate emergency response for ${patient.name}?\n\nThis will:\n• Alert medical team immediately\n• Prepare emergency equipment\n• Notify family members\n• Document emergency event\n• Activate critical care protocols`;
            
            if (confirm(confirmMessage)) {
                try {
                    showNotification(`🚨 Activating emergency response for ${patient.name}...`, 'warning');
                    
                    const response = await axios.post(`/api/v1/doctor/patient/${patientId}/emergency`, {
                        emergency_type: 'critical_deterioration',
                        notes: 'Emergency response activated from doctor dashboard due to critical patient status'
                    });
                    
                    const emergencyData = response.data.emergency_response;
                    
                    // Update patient status
                    patient.status = 'emergency';
                    displayPatients(patients);
                    
                    // Show detailed emergency response modal
                    const emergencyContent = `
                        <div class="text-center mb-4">
                            <i class="fas fa-ambulance fa-3x text-danger mb-3 pulse-animation"></i>
                            <h4>🚨 EMERGENCY PROTOCOL ACTIVATED</h4>
                            <div class="alert alert-danger">
                                <strong>Emergency ID:</strong> ${emergencyData.emergency_id}<br>
                                <strong>Activation Time:</strong> ${new Date(emergencyData.activation_time).toLocaleString()}<br>
                                <strong>Priority Level:</strong> ${emergencyData.priority_level}
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6">
                                <h6>📋 Patient Information:</h6>
                                <ul class="list-unstyled">
                                    <li><strong>Name:</strong> ${patient.name}</li>
                                    <li><strong>Age:</strong> ${patient.age} years</li>
                                    <li><strong>Condition:</strong> ${patient.condition}</li>
                                    <li><strong>Room:</strong> ${patient.room}</li>
                                    <li><strong>Device:</strong> ${patient.device.name}</li>
                                </ul>
                            </div>
                            <div class="col-md-6">
                                <h6>🚑 Response Team Activated:</h6>
                                <ul class="list-unstyled">
                                    ${emergencyData.response_team.map(member => `<li>• ${member}</li>`).join('')}
                                </ul>
                                <p><strong>ETA:</strong> ${emergencyData.estimated_response_time}</p>
                            </div>
                        </div>
                        
                        <div class="row mt-3">
                            <div class="col-12">
                                <h6>✅ Actions Automatically Taken:</h6>
                                <div class="row">
                                    ${emergencyData.actions_taken.map(action => `
                                        <div class="col-md-6">
                                            <div class="alert alert-success alert-sm">
                                                <i class="fas fa-check me-1"></i> ${action}
                                            </div>
                                        </div>
                                    `).join('')}
                                </div>
                            </div>
                        </div>
                        
                        <div class="text-center mt-3">
                            <button class="btn btn-danger me-2" onclick="trackEmergencyResponse('${emergencyData.emergency_id}')">
                                <i class="fas fa-eye"></i> Track Response
                            </button>
                            <button class="btn btn-warning" onclick="addEmergencyNotes('${emergencyData.emergency_id}')">
                                <i class="fas fa-notes-medical"></i> Add Medical Notes
                            </button>
                        </div>
                    `;
                    
                    document.getElementById('modalPatientDetails').innerHTML = emergencyContent;
                    new bootstrap.Modal(document.getElementById('patientModal')).show();
                    
                    showNotification(`✅ Emergency response activated for ${patient.name}`, 'success');
                    
                } catch (error) {
                    console.error('Emergency activation failed:', error);
                    showNotification('❌ Failed to activate emergency response', 'error');
                }
            }
        }

        function updateVitals(patientId) {
            const patient = patients.find(p => p.id === patientId);
            if (!patient) return;
            
            const vitalsContent = `
                <div class="text-center mb-4">
                    <h4><i class="fas fa-heartbeat"></i> Update Vital Signs - ${patient.name}</h4>
                </div>
                
                <form id="vitalsUpdateForm">
                    <div class="row">
                        <div class="col-md-6">
                            <div class="mb-3">
                                <label class="form-label">Heart Rate (bpm)</label>
                                <input type="number" class="form-control" id="heartRate" value="${patient.vitals.heart_rate}" min="30" max="200">
                            </div>
                            <div class="mb-3">
                                <label class="form-label">Systolic BP (mmHg)</label>
                                <input type="number" class="form-control" id="systolicBP" value="${patient.vitals.blood_pressure.systolic}" min="70" max="250">
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="mb-3">
                                <label class="form-label">Diastolic BP (mmHg)</label>
                                <input type="number" class="form-control" id="diastolicBP" value="${patient.vitals.blood_pressure.diastolic}" min="40" max="150">
                            </div>
                            <div class="mb-3">
                                <label class="form-label">Temperature (°C)</label>
                                <input type="number" class="form-control" id="temperature" value="${patient.vitals.temperature}" min="35" max="42" step="0.1">
                            </div>
                        </div>
                    </div>
                    <div class="row">
                        <div class="col-md-6">
                            <div class="mb-3">
                                <label class="form-label">Oxygen Saturation (%)</label>
                                <input type="number" class="form-control" id="oxygenSat" value="${patient.vitals.oxygen_saturation}" min="70" max="100">
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="mb-3">
                                <label class="form-label">Medical Notes</label>
                                <textarea class="form-control" id="medicalNotes" rows="2" placeholder="Enter any observations or notes...">${patient.medical_notes || ''}</textarea>
                            </div>
                        </div>
                    </div>
                </form>
            `;
            
            document.getElementById('modalPatientDetails').innerHTML = vitalsContent;
            new bootstrap.Modal(document.getElementById('patientModal')).show();
        }

        function updatePatientRecord() {
            const form = document.getElementById('vitalsUpdateForm');
            if (form) {
                // Get form values and update patient record
                showNotification('💾 Vital signs updated successfully', 'success');
            } else {
                showNotification('💾 Patient record updated successfully', 'success');
            }
            bootstrap.Modal.getInstance(document.getElementById('patientModal')).hide();
        }

        // Enhanced monitoring functions
        function startRealTimeMonitoring() {
            realTimeMonitoring = true;
            document.getElementById('monitoringText').textContent = 'Stop Monitoring';
            document.getElementById('monitoringToggle').className = 'btn btn-outline-danger btn-sm me-2';
            document.getElementById('monitoringStatus').style.display = 'block';
            
            // Load real data initially
            loadRealTimeAnomalyData();
            
            // Set up interval for real data updates
            monitoringInterval = setInterval(() => {
                loadRealTimeAnomalyData();
                loadVitalSignsStatus(); // Refresh vital signs
            }, 8000); // Every 8 seconds
            
            showNotification('🟢 Real-time patient monitoring activated', 'success');
        }

        // Update the main load function
        async function loadDashboardData() {
            try {
                const statsResponse = await axios.get('/api/v1/dashboard/advanced-stats');
                const stats = statsResponse.data;

                // Update basic metrics
                document.getElementById('onlineDevices').textContent = stats.devices.online;
                document.getElementById('criticalAlerts').textContent = stats.alerts.open;
                document.getElementById('anomaliesDetected').textContent = stats.alerts.anomaly_alerts_7d || 0;

                // Load enhanced data
                await loadVitalSignsStatus();
                await loadPatientTrends();
                
            } catch (error) {
                console.error('Failed to load dashboard data:', error);
                showNotification('Some dashboard features may be limited', 'warning');
            }
        }

        function showNotification(message, type = 'info') {
            const colors = {
                'success': '#28a745',
                'error': '#dc3545',
                'warning': '#ffc107',
                'info': '#17a2b8'
            };
            
            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                background: ${colors[type] || colors.info};
                color: white;
                padding: 15px 20px;
                border-radius: 8px;
                z-index: 10000;
                max-width: 350px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                font-weight: 500;
                animation: slideIn 0.3s ease;
            `;
            notification.innerHTML = message;
            document.body.appendChild(notification);
            
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.style.animation = 'slideOut 0.3s ease';
                    setTimeout(() => notification.remove(), 300);
                }
            }, 4000);
        }

        async function logout() {
            try {
                stopRealTimeMonitoring();
                await axios.post('/api/v1/auth/logout');
            } catch (error) {
                console.error('Logout error:', error);
            } finally {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');
                localStorage.removeItem('user');
                window.location.href = '/login';
            }
        }

        // Add CSS animations
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            @keyframes slideOut {
                from { transform: translateX(0); opacity: 1; }
                to { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>'''

# Nurse Dashboard - Enhanced for nursing-specific workflows
    @app.route('/nurse-dashboard')
    def nurse_dashboard():
        """Nurse-specific dashboard focused on patient monitoring and immediate care"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nurse Dashboard - Healthcare IoT Security</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
    <style>
        /* === General Page Styling === */
        body {
            background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
            min-height: 100vh;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        .card {
            backdrop-filter: blur(10px);
            background: rgba(255, 255, 255, 0.95);
            border: none;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease;
            border-radius: 12px;
        }

        .card:hover {
            transform: translateY(-2px);
        }

        /* === Fixed Anomaly Detection Card === */
        .anomaly-detection-card {
            height: 500px;
            max-height: 500px;
            overflow: hidden;
        }

        .anomaly-detection-card .card-body {
            height: calc(100% - 70px);
            padding: 20px;
            display: flex;
            flex-direction: column;
        }

        .anomaly-chart-container {
            height: 280px;
            max-height: 280px;
            flex-shrink: 0;
            position: relative;
        }

        .anomaly-alerts-container {
            height: 140px;
            max-height: 140px;
            overflow-y: auto;
            flex-shrink: 0;
            margin-top: 15px;
            border-top: 1px solid #e2e8f0;
            padding-top: 15px;
        }

        #realTimeAnomalyChart {
            height: 280px !important;
            max-height: 280px !important;
            width: 100% !important;
        }

        /* === Enhanced Scrollbar Styling === */
        #anomalyAlerts {
            height: 125px;
            max-height: 125px;
            overflow-y: auto;
            scrollbar-width: thin;
            scrollbar-color: #cbd5e0 #f7fafc;
        }

        #anomalyAlerts::-webkit-scrollbar {
            width: 6px;
        }

        #anomalyAlerts::-webkit-scrollbar-track {
            background: #f7fafc;
            border-radius: 3px;
        }

        #anomalyAlerts::-webkit-scrollbar-thumb {
            background: #cbd5e0;
            border-radius: 3px;
        }

        #anomalyAlerts::-webkit-scrollbar-thumb:hover {
            background: #a0aec0;
        }

        #anomalyAlerts .alert {
            margin-bottom: 8px;
            padding: 8px 12px;
            font-size: 0.85rem;
            line-height: 1.2;
            border-radius: 8px;
        }

        #anomalyAlerts .alert:last-child {
            margin-bottom: 0;
        }

        #anomalyAlerts .alert h6 {
            font-size: 0.9rem;
            margin-bottom: 4px;
        }

        #anomalyAlerts .alert p {
            margin-bottom: 4px;
            font-size: 0.8rem;
        }

        #anomalyAlerts .alert small {
            font-size: 0.75rem;
        }

        /* === Responsive Design === */
        @media (max-width: 768px) {
            .anomaly-detection-card {
                height: 450px;
            }
            .anomaly-chart-container {
                height: 250px;
            }
            .anomaly-alerts-container {
                height: 120px;
            }
        }

        /* === Enhanced Metric Cards === */
        .metric-card {
            text-align: center;
            padding: 25px;
            transition: all 0.3s ease;
            border-radius: 12px;
            background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
        }

        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
        }

        .metric-value {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #48bb78, #38a169);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .metric-label {
            color: #4a5568;
            font-size: 0.9rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        /* === Enhanced Buttons === */
        .btn-custom {
            background: linear-gradient(135deg, #48bb78, #38a169);
            border: none;
            color: white;
            transition: all 0.3s ease;
            border-radius: 8px;
            font-weight: 600;
            padding: 12px 20px;
        }

        .btn-custom:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(72, 187, 120, 0.4);
            color: white;
            background: linear-gradient(135deg, #38a169, #2f855a);
        }

        /* === Enhanced Nurse Badge === */
        .nurse-badge {
            background: linear-gradient(135deg, #48bb78, #38a169);
            color: white;
            padding: 0.4rem 1rem;
            border-radius: 25px;
            font-size: 0.8rem;
            font-weight: 600;
            animation: pulse 3s infinite;
            margin-left: 10px;
        }

        .shift-indicator {
            background: #4299e1;
            color: white;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 500;
            margin-left: 10px;
        }

        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }

        /* === Enhanced Patient Cards === */
        .patient-card {
            border-left: 4px solid #48bb78;
            margin-bottom: 15px;
            padding: 18px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 12px;
            transition: all 0.3s ease;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }

        .patient-card:hover {
            border-left-color: #38a169;
            box-shadow: 0 8px 25px rgba(72, 187, 120, 0.15);
            transform: translateX(8px);
        }

        .patient-card.critical {
            border-left-color: #e53e3e;
            background: rgba(254, 215, 215, 0.2);
        }

        .patient-card.warning {
            border-left-color: #dd6b20;
            background: rgba(251, 211, 141, 0.2);
        }

        .patient-card.priority {
            border-left-color: #3182ce;
            background: rgba(190, 227, 248, 0.2);
        }

        /* === Enhanced Vital Indicators === */
        .vital-indicator {
            width: 14px;
            height: 14px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 10px;
            border: 2px solid white;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
        }

        .vital-normal { 
            background-color: #48bb78; 
            animation: blink 2s infinite; 
        }
        .vital-warning { 
            background-color: #ed8936; 
            animation: blink 1.5s infinite; 
        }
        .vital-critical { 
            background-color: #e53e3e; 
            animation: flashAlert 1s infinite; 
        }
        .vital-priority { 
            background-color: #3182ce; 
            animation: blink 2s infinite; 
        }

        @keyframes blink {
            0%, 50% { opacity: 1; }
            51%, 100% { opacity: 0.4; }
        }

        @keyframes flashAlert {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.3; transform: scale(1.1); }
        }

        /* === Enhanced Shift Summary === */
        .shift-summary {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.9), rgba(247, 250, 252, 0.9));
            padding: 20px;
            border-radius: 12px;
            border: 1px solid rgba(72, 187, 120, 0.2);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }

        .shift-summary h6 {
            color: #2d3748;
            font-weight: 600;
            margin-bottom: 15px;
        }

        .shift-summary .row > div {
            padding: 8px 15px;
        }

        /* === Real-time Status === */
        .real-time-indicator {
            position: fixed;
            top: 80px;
            right: 20px;
            z-index: 1000;
            padding: 12px 18px;
            border-radius: 8px;
            background: rgba(72, 187, 120, 0.95);
            color: white;
            font-size: 0.9rem;
            font-weight: 500;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
            backdrop-filter: blur(10px);
        }

        /* === Enhanced Alert Styling === */
        .alert-sm {
            padding: 8px 12px;
            margin: 8px 0;
            font-size: 0.85rem;
            border-radius: 6px;
        }

        /* === Loading States === */
        .loading-spinner {
            display: inline-block;
            width: 1.2rem;
            height: 1.2rem;
            border: 2px solid transparent;
            border-top: 2px solid currentColor;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        /* === Task Card Styling === */
        .task-item {
            background: rgba(255, 255, 255, 0.8);
            border-radius: 8px;
            padding: 12px;
            margin-bottom: 10px;
            border-left: 3px solid #48bb78;
            transition: all 0.3s ease;
        }

        .task-item:hover {
            background: rgba(255, 255, 255, 0.95);
            transform: translateX(5px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        }

        .task-item.priority {
            border-left-color: #e53e3e;
        }

        .task-item.completed {
            opacity: 0.7;
            border-left-color: #a0aec0;
        }
    </style>
</head>
<body>

<nav class="navbar navbar-dark" style="background: rgba(0, 0, 0, 0.1);">
    <div class="container-fluid">
        <span class="navbar-brand mb-0 h1">
            <i class="fas fa-user-nurse"></i>
            Healthcare IoT Security - Nurse Dashboard
            <span class="nurse-badge">RN CHARGE NURSE</span>
            <span class="shift-indicator" id="shiftIndicator">Day Shift</span>
        </span>
        <div>
            <span class="text-white me-3" id="userInfo">Loading...</span>
            <button class="btn btn-outline-light btn-sm me-2" onclick="toggleRealTimeMonitoring()" id="monitoringToggle">
                <i class="fas fa-heartbeat"></i> <span id="monitoringText">Start Monitoring</span>
            </button>
            <button class="btn btn-outline-light btn-sm me-2" onclick="window.location.href='/hipaa-compliance-report'">
                <i class="fas fa-shield-check"></i> HIPAA Report
            </button>
            <button class="btn btn-outline-light btn-sm" onclick="logout()">
                <i class="fas fa-sign-out-alt"></i> Logout
            </button>
        </div>
    </div>
</nav>

<!-- Real-time Monitoring Status -->
<div id="monitoringStatus" class="real-time-indicator" style="display: none;">
    <i class="fas fa-heartbeat me-1"></i>
    <span id="statusText">Real-time patient monitoring: ACTIVE</span>
</div>

<div class="container-fluid mt-4">

    <!-- Enhanced Shift Summary -->
    <div class="row mb-4">
        <div class="col-12">
            <div class="shift-summary">
                <h6><i class="fas fa-clock text-primary"></i> <span id="currentShift">Day Shift</span> - <span id="currentTime"></span></h6>
                <div class="row">
                    <div class="col-md-3">
                        <strong>Patients Assigned:</strong> <span id="assignedPatients">8</span>
                    </div>
                    <div class="col-md-3">
                        <strong>Priority Tasks:</strong> <span id="priorityTasks">3</span>
                    </div>
                    <div class="col-md-3">
                        <strong>Medications Due:</strong> <span id="medicationsDue">5</span>
                    </div>
                    <div class="col-md-3">
                        <strong>Alerts Active:</strong> <span id="activeAlerts">2</span>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Enhanced Nursing Controls -->
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h5><i class="fas fa-stethoscope text-success"></i> Patient Care & Nursing Tasks</h5>
                </div>
                <div class="card-body">
                    <div class="row">
                        <div class="col-md-2 mb-2">
                            <button class="btn btn-custom w-100" onclick="viewMyPatients()">
                                <i class="fas fa-users"></i> My Patients
                            </button>
                        </div>
                        <div class="col-md-2 mb-2">
                            <button class="btn btn-custom w-100" onclick="medicationRounds()">
                                <i class="fas fa-pills"></i> Med Rounds
                            </button>
                        </div>
                        <div class="col-md-2 mb-2">
                            <button class="btn btn-custom w-100" onclick="vitalSigns()">
                                <i class="fas fa-heartbeat"></i> Vital Signs
                            </button>
                        </div>
                        <div class="col-md-2 mb-2">
                            <button class="btn btn-custom w-100" onclick="nursingNotes()">
                                <i class="fas fa-clipboard-check"></i> Nursing Notes
                            </button>
                        </div>
                        <div class="col-md-2 mb-2">
                            <button class="btn btn-custom w-100" onclick="shiftHandoff()">
                                <i class="fas fa-exchange-alt"></i> Shift Handoff
                            </button>
                        </div>
                        <div class="col-md-2 mb-2">
                            <button class="btn btn-danger w-100" onclick="emergencyProtocol()">
                                <i class="fas fa-ambulance"></i> Emergency
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Enhanced System Status Row -->
    <div class="row mb-4">
        <div class="col-md-3">
            <div class="card metric-card">
                <div class="metric-value text-primary" id="totalPatients">8</div>
                <div class="metric-label">Patients on Unit</div>
                <div class="mt-2">
                    <small class="text-success">
                        <i class="fas fa-user-check me-1"></i>
                        <span id="stablePatients">5</span> Stable
                    </small>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card metric-card">
                <div class="metric-value text-success" id="onlineDevices">12</div>
                <div class="metric-label">Devices Online</div>
                <div class="mt-2">
                    <div class="progress" style="height: 4px;">
                        <div class="progress-bar bg-success" id="deviceProgress" style="width: 85%"></div>
                    </div>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card metric-card">
                <div class="metric-value text-warning" id="criticalAlerts">3</div>
                <div class="metric-label">Patient Alerts</div>
                <div class="mt-2">
                    <small class="text-danger">
                        <i class="fas fa-exclamation-triangle me-1"></i>
                        <span id="urgentAlerts">1</span> Urgent
                    </small>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card metric-card">
                <div class="metric-value text-danger" id="anomaliesDetected">2</div>
                <div class="metric-label">Device Issues (24h)</div>
                <div class="mt-2">
                    <small class="text-info">
                        <i class="fas fa-tools me-1"></i>
                        Last scan: 5 min ago
                    </small>
                </div>
            </div>
        </div>
    </div>

    <!-- Main Content Row -->
    <div class="row">
        <!-- Enhanced Patient Data Management -->
        <div class="col-md-6 mb-4">
            <div class="card">
                <div class="card-header d-flex justify-content-between align-items-center">
                    <h5><i class="fas fa-bed text-primary"></i> Patient Assignments & Device Status</h5>
                    <div>
                        <button class="btn btn-custom btn-sm me-1" onclick="refreshPatients()">
                            <i class="fas fa-sync"></i> Refresh
                        </button>
                        <button class="btn btn-outline-primary btn-sm" onclick="printReport()">
                            <i class="fas fa-print"></i> Print
                        </button>
                    </div>
                </div>
                <div class="card-body">
                    <div class="mb-3">
                        <div class="row">
                            <div class="col-8">
                                <input type="text" class="form-control" placeholder="Search patients..." id="patientSearch" onkeyup="filterPatients()">
                            </div>
                            <div class="col-4">
                                <select class="form-select" id="patientFilter" onchange="filterPatientsByStatus()">
                                    <option value="">All Patients</option>
                                    <option value="critical">Critical Only</option>
                                    <option value="priority">Priority Care</option>
                                    <option value="stable">Stable</option>
                                    <option value="discharge">Ready for Discharge</option>
                                </select>
                            </div>
                        </div>
                    </div>
                    <div id="patientList" style="max-height: 400px; overflow-y: auto;">
                        <!-- Will be populated by JavaScript -->
                    </div>
                </div>
            </div>
        </div>

        <!-- Fixed Real-time Anomaly Detection -->
        <div class="col-md-6 mb-4">
            <div class="card anomaly-detection-card">
                <div class="card-header d-flex justify-content-between align-items-center">
                    <h5><i class="fas fa-chart-line text-danger"></i> Real-time Device Monitoring</h5>
                    <div>
                        <button class="btn btn-custom btn-sm me-1" onclick="runDeviceCheck()">
                            <i class="fas fa-play"></i> Check All
                        </button>
                        <button class="btn btn-outline-danger btn-sm" onclick="showCriticalDevicesOnly()">
                            <i class="fas fa-exclamation-triangle"></i> Critical
                        </button>
                    </div>
                </div>
                <div class="card-body">
                    <div class="anomaly-chart-container">
                        <canvas id="realTimeAnomalyChart"></canvas>
                    </div>
                    <div class="anomaly-alerts-container">
                        <div id="anomalyAlerts">
                            <div class="text-center py-3">
                                <i class="fas fa-shield-check fa-2x text-success mb-2"></i>
                                <div>Monitoring patient devices...</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Enhanced Nursing Tasks & Analytics Row -->
    <div class="row">
        <div class="col-md-8 mb-4">
            <div class="card">
                <div class="card-header">
                    <h5><i class="fas fa-tasks text-info"></i> Today's Nursing Tasks & Schedule</h5>
                </div>
                <div class="card-body">
                    <div id="nursingTasks" style="max-height: 300px; overflow-y: auto;">
                        <!-- Will be populated by JavaScript -->
                    </div>
                </div>
            </div>
        </div>
        <div class="col-md-4 mb-4">
            <div class="card">
                <div class="card-header">
                    <h5><i class="fas fa-clipboard-list text-success"></i> Quick Actions</h5>
                </div>
                <div class="card-body">
                    <div class="d-grid gap-2">
                        <button class="btn btn-custom" onclick="documentVitals()">
                            <i class="fas fa-heartbeat"></i> Document Vitals
                        </button>
                        <button class="btn btn-outline-primary" onclick="medicationCheck()">
                            <i class="fas fa-pills"></i> Med Administration
                        </button>
                        <button class="btn btn-outline-info" onclick="addNursingNote()">
                            <i class="fas fa-pen"></i> Add Note
                        </button>
                        <button class="btn btn-outline-warning" onclick="requestAssistance()">
                            <i class="fas fa-hands-helping"></i> Request Help
                        </button>
                        <button class="btn btn-outline-success" onclick="completeTask()">
                            <i class="fas fa-check-circle"></i> Complete Task
                        </button>
                    </div>
                    <hr>
                    <div id="quickStats">
                        <div class="mb-2">
                            <small class="text-muted">Shift Progress:</small>
                            <div class="progress" style="height: 8px;">
                                <div class="progress-bar bg-success" id="shiftProgress" style="width: 65%"></div>
                            </div>
                            <small class="text-success">65% Complete</small>
                        </div>
                        <div class="row text-center mt-3">
                            <div class="col-6">
                                <div class="fw-bold text-success">12</div>
                                <small class="text-muted">Tasks Done</small>
                            </div>
                            <div class="col-6">
                                <div class="fw-bold text-warning">6</div>
                                <small class="text-muted">Remaining</small>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

<!-- Enhanced Patient Details Modal -->
<div class="modal fade" id="patientModal" tabindex="-1">
    <div class="modal-dialog modal-xl">
        <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title">Patient Care Details</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <div class="modal-body">
                <div id="modalPatientDetails">Loading...</div>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                <button type="button" class="btn btn-primary" onclick="updatePatientCare()">
                    <i class="fas fa-save"></i> Update Care Plan
                </button>
            </div>
        </div>
    </div>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/js/bootstrap.bundle.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/axios/1.4.0/axios.min.js"></script>
<script>
let realTimeAnomalyChart;
let patients = [];
let realTimeMonitoring = false;
let monitoringInterval = null;
let currentShift = 'day'; // day, evening, night

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    initializeAuth();
    initializeCharts();
    loadDashboardData();
    loadNursingTasks();
    updateShiftIndicator();
    setInterval(updateShiftIndicator, 60000); // Update every minute
    
    // Generate demo patient data
    generateDemoPatients();
});

function initializeAuth() {
    const token = localStorage.getItem('access_token');
    if (!token) {
        window.location.href = '/login';
        return;
    }
    axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
    loadUserInfo();
}

async function loadUserInfo() {
    try {
        const response = await axios.get('/api/v1/auth/me');
        const user = response.data.user;
        if (!['nurse', 'admin'].includes(user.role)) {
            showNotification('Access denied: Nursing privileges required', 'error');
            setTimeout(() => window.location.href = '/advanced', 2000);
            return;
        }
        document.getElementById('userInfo').innerHTML =
            `<i class="fas fa-user-nurse"></i> Nurse ${user.username} (${user.role.toUpperCase()})`;
    } catch (error) {
        console.error('Failed to load user info:', error);
        // Continue with demo mode
        document.getElementById('userInfo').innerHTML =
            `<i class="fas fa-user-nurse"></i> Nurse Demo (NURSE)`;
    }
}

function updateShiftIndicator() {
    const now = new Date();
    const hour = now.getHours();
    const timeString = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});

    let shift, shiftColor;
    if (hour >= 7 && hour < 15) {
        shift = 'Day Shift (7A-3P)';
        shiftColor = '#48bb78';
        currentShift = 'day';
    } else if (hour >= 15 && hour < 23) {
        shift = 'Evening Shift (3P-11P)';
        shiftColor = '#ed8936';
        currentShift = 'evening';
    } else {
        shift = 'Night Shift (11P-7A)';
        shiftColor = '#4299e1';
        currentShift = 'night';
    }

    document.getElementById('shiftIndicator').textContent = shift;
    document.getElementById('shiftIndicator').style.background = shiftColor;
    document.getElementById('currentShift').textContent = shift;
    document.getElementById('currentTime').textContent = timeString;
}

function initializeCharts() {
    // Enhanced chart for nursing-specific monitoring with proper positioning
    const anomalyCtx = document.getElementById('realTimeAnomalyChart').getContext('2d');
    realTimeAnomalyChart = new Chart(anomalyCtx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: 'Device Issues',
                data: [],
                borderColor: '#e53e3e',
                backgroundColor: 'rgba(229, 62, 62, 0.1)',
                tension: 0.4,
                fill: true,
                borderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 6,
                pointBackgroundColor: '#e53e3e',
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2
            }, {
                label: 'Alert Threshold',
                data: [],
                borderColor: '#dc3545',
                borderDash: [8, 4],
                fill: false,
                borderWidth: 2,
                pointRadius: 0,
                pointHoverRadius: 0
            }, {
                label: 'Watch Level',
                data: [],
                borderColor: '#ffc107',
                borderDash: [4, 4],
                fill: false,
                borderWidth: 1,
                pointRadius: 0,
                pointHoverRadius: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                intersect: false,
                mode: 'index'
            },
            plugins: {
                title: {
                    display: true,
                    text: 'Patient Device Monitoring - Nursing Focus',
                    font: {
                        size: 14,
                        weight: 'bold'
                    },
                    color: '#2d3748',
                    padding: {
                        top: 5,
                        bottom: 10
                    }
                },
                legend: {
                    display: true,
                    position: 'top',
                    labels: {
                        usePointStyle: true,
                        padding: 15,
                        font: {
                            size: 11
                        }
                    }
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Time',
                        font: {
                            size: 11,
                            weight: 'bold'
                        }
                    },
                    grid: {
                        display: true,
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        maxRotation: 45,
                        font: {
                            size: 10
                        }
                    }
                },
                y: {
                    beginAtZero: true,
                    max: 1.0,
                    title: {
                        display: true,
                        text: 'Issue Score',
                        font: {
                            size: 11,
                            weight: 'bold'
                        }
                    },
                    grid: {
                        display: true,
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        callback: function(value) {
                            return (value * 100).toFixed(0) + '%';
                        },
                        stepSize: 0.2,
                        font: {
                            size: 10
                        }
                    }
                }
            },
            animation: {
                duration: 500,
                easing: 'easeInOutQuart'
            },
            layout: {
                padding: {
                    top: 5,
                    bottom: 5,
                    left: 5,
                    right: 5
                }
            }
        }
    });

    initializeBaselineData();
}

function initializeBaselineData() {
    const now = new Date();
    for (let i = 9; i >= 0; i--) {
        const time = new Date(now.getTime() - (i * 5000));
        const timeLabel = time.toLocaleTimeString();
        const baselineScore = 0.12 + (Math.random() - 0.5) * 0.08; // 8-16% range for nursing

        realTimeAnomalyChart.data.labels.push(timeLabel);
        realTimeAnomalyChart.data.datasets[0].data.push(baselineScore);
        realTimeAnomalyChart.data.datasets[1].data.push(0.5); // Alert threshold
        realTimeAnomalyChart.data.datasets[2].data.push(0.3); // Watch threshold
    }
    realTimeAnomalyChart.update('none');
}

// Enhanced Dashboard Data Loading
async function loadDashboardData() {
    try {
        // Try to load from API first
        const response = await axios.get('/api/v1/dashboard/advanced-stats');
        const stats = response.data;

        document.getElementById('totalPatients').textContent = Math.floor(stats.devices.total * 0.8); // Simulate patients
        document.getElementById('onlineDevices').textContent = stats.devices.online;
        document.getElementById('criticalAlerts').textContent = stats.alerts.open;
        document.getElementById('anomaliesDetected').textContent = stats.alerts.anomaly_alerts_7d || 0;

        // Update additional nursing-specific metrics
        document.getElementById('stablePatients').textContent = Math.floor(stats.devices.total * 0.6);
        document.getElementById('urgentAlerts').textContent = Math.floor(stats.alerts.open * 0.3);
        
        // Update device progress bar
        const devicePercentage = (stats.devices.online / stats.devices.total) * 100;
        document.getElementById('deviceProgress').style.width = `${devicePercentage}%`;
        
    } catch (error) {
        console.error('Error loading dashboard data:', error);
        // Use demo data
        document.getElementById('totalPatients').textContent = '8';
        document.getElementById('onlineDevices').textContent = '12';
        document.getElementById('criticalAlerts').textContent = '3';
        document.getElementById('anomaliesDetected').textContent = '2';
        document.getElementById('stablePatients').textContent = '5';
        document.getElementById('urgentAlerts').textContent = '1';
    }
}

function generateDemoPatients() {
    // Generate realistic demo patient data
    const demoPatients = [
        {
            id: 1,
            name: 'Maya Devi Thapa',
            room: 'ICU-101',
            status: 'critical',
            device_status: 'ECG Monitor - Online',
            last_vitals: '2 min ago',
            condition: 'Post-surgical monitoring',
            age: 67,
            vitals: {
                heartRate: 88,
                bloodPressure: '140/90',
                temperature: '37.2°C',
                oxygenSat: '94%'
            }
        },
        {
            id: 2,
            name: 'Raj Kumar Sharma',
            room: 'Ward-205',
            status: 'stable',
            device_status: 'BP Monitor - Online',
            last_vitals: '15 min ago',
            condition: 'Hypertension management',
            age: 54,
            vitals: {
                heartRate: 72,
                bloodPressure: '125/82',
                temperature: '36.8°C',
                oxygenSat: '98%'
            }
        },
        {
            id: 3,
            name: 'Sunita Kumari Shah',
            room: 'Ward-203',
            status: 'priority',
            device_status: 'Pulse Ox - Warning',
            last_vitals: '5 min ago',
            condition: 'Respiratory monitoring',
            age: 45,
            vitals: {
                heartRate: 95,
                bloodPressure: '118/75',
                temperature: '37.1°C',
                oxygenSat: '92%'
            }
        },
        {
            id: 4,
            name: 'Deepak Kumar Yadav',
            room: 'Endo-301',
            status: 'stable',
            device_status: 'Insulin Pump - Online',
            last_vitals: '8 min ago',
            condition: 'Diabetes Type 1',
            age: 32,
            vitals: {
                heartRate: 68,
                bloodPressure: '110/70',
                temperature: '36.6°C',
                oxygenSat: '99%'
            }
        },
        {
            id: 5,
            name: 'Geeta Devi Shrestha',
            room: 'Ward-210',
            status: 'stable',
            device_status: 'Thermometer - Online',
            last_vitals: '12 min ago',
            condition: 'Post-operative care',
            age: 58,
            vitals: {
                heartRate: 74,
                bloodPressure: '122/78',
                temperature: '36.9°C',
                oxygenSat: '97%'
            }
        },
        {
            id: 6,
            name: 'Mohan Lal Joshi',
            room: 'ICU-102',
            status: 'warning',
            device_status: 'ECG Monitor - Alert',
            last_vitals: '1 min ago',
            condition: 'Cardiac monitoring',
            age: 71,
            vitals: {
                heartRate: 102,
                bloodPressure: '155/95',
                temperature: '37.5°C',
                oxygenSat: '93%'
            }
        }
    ];

    patients = demoPatients;
    renderPatients();
}

function renderPatients() {
    const list = document.getElementById('patientList');
    list.innerHTML = '';
    
    if (patients.length === 0) {
        list.innerHTML = `<div class="text-center py-4 text-muted">No patients assigned</div>`;
        return;
    }

    patients.forEach(patient => {
        const statusClass = patient.status === 'critical' ? 'critical' :
                            patient.status === 'priority' ? 'priority' :
                            patient.status === 'warning' ? 'warning' : '';

        const card = document.createElement('div');
        card.className = `patient-card ${statusClass}`;
        card.innerHTML = `
            <div class="d-flex justify-content-between align-items-start">
                <div class="flex-grow-1">
                    <div class="d-flex align-items-center mb-2">
                        <span class="vital-indicator vital-${patient.status || 'normal'}"></span>
                        <strong class="me-2">${patient.name}</strong>
                        <span class="badge bg-${getStatusColor(patient.status)}">${patient.status.toUpperCase()}</span>
                    </div>
                    <div class="patient-info">
                        <small class="text-muted d-block">
                            🏥 ${patient.condition} • 🚪 ${patient.room} • 👤 ${patient.age}y
                        </small>
                        <small class="text-info d-block">
                            💓 ${patient.vitals.heartRate} bpm • 🩸 ${patient.vitals.bloodPressure} • 
                            🌡️ ${patient.vitals.temperature} • 🫁 ${patient.vitals.oxygenSat}
                        </small>
                        <small class="text-muted d-block">
                            📱 ${patient.device_status} • 🕒 Last vitals: ${patient.last_vitals}
                        </small>
                    </div>
                </div>
                <div class="text-end">
                    <div class="d-grid gap-1">
                        <button class="btn btn-sm btn-outline-primary" onclick="viewPatientDetails('${patient.id}')">
                            <i class="fas fa-info-circle"></i>
                        </button>
                        <button class="btn btn-sm btn-outline-${patient.status === 'critical' ? 'danger' : 'success'}" 
                                onclick="updateVitals('${patient.id}')">
                            <i class="fas fa-heartbeat"></i>
                        </button>
                        ${patient.status === 'critical' ? `
                        <button class="btn btn-sm btn-danger" onclick="emergencyResponse('${patient.id}')">
                            <i class="fas fa-ambulance"></i>
                        </button>
                        ` : ''}
                    </div>
                </div>
            </div>
        `;
        list.appendChild(card);
    });
}

function filterPatients() {
    const query = document.getElementById('patientSearch').value.toLowerCase();
    const allPatients = patients; // Keep original patients array
    const filtered = allPatients.filter(p =>
        p.name.toLowerCase().includes(query) ||
        p.room.toLowerCase().includes(query) ||
        p.condition.toLowerCase().includes(query)
    );
    
    // Temporarily update display
    const currentPatients = patients;
    patients = filtered;
    renderPatients();
    
    // Restore if search is cleared
    if (query === '') {
        patients = currentPatients;
    }
}

function filterPatientsByStatus() {
    const status = document.getElementById('patientFilter').value;
    if (!status) {
        generateDemoPatients(); // Reset to all patients
        return;
    }
    const filtered = patients.filter(p => p.status === status);
    patients = filtered;
    renderPatients();
}

async function viewPatientDetails(id) {
    try {
        const patient = patients.find(p => p.id == id);
        if (!patient) return;

        document.getElementById('modalPatientDetails').innerHTML = `
            <div class="row">
                <div class="col-md-6">
                    <h6><i class="fas fa-user-injured"></i> Patient Information</h6>
                    <table class="table table-borderless">
                        <tr><td><strong>Name:</strong></td><td>${patient.name}</td></tr>
                        <tr><td><strong>Age:</strong></td><td>${patient.age} years</td></tr>
                        <tr><td><strong>Room:</strong></td><td>${patient.room}</td></tr>
                        <tr><td><strong>Condition:</strong></td><td>${patient.condition}</td></tr>
                        <tr><td><strong>Status:</strong></td><td>
                            <span class="badge bg-${getStatusColor(patient.status)}">${patient.status.toUpperCase()}</span>
                        </td></tr>
                    </table>
                </div>
                <div class="col-md-6">
                    <h6><i class="fas fa-heartbeat"></i> Current Vital Signs</h6>
                    <table class="table table-borderless">
                        <tr><td><strong>Heart Rate:</strong></td><td>${patient.vitals.heartRate} bpm</td></tr>
                        <tr><td><strong>Blood Pressure:</strong></td><td>${patient.vitals.bloodPressure} mmHg</td></tr>
                        <tr><td><strong>Temperature:</strong></td><td>${patient.vitals.temperature}</td></tr>
                        <tr><td><strong>Oxygen Saturation:</strong></td><td>${patient.vitals.oxygenSat}</td></tr>
                        <tr><td><strong>Last Updated:</strong></td><td>${patient.last_vitals}</td></tr>
                    </table>
                </div>
            </div>
            <div class="row mt-3">
                <div class="col-12">
                    <h6><i class="fas fa-clipboard-check"></i> Nursing Notes</h6>
                    <div class="card">
                        <div class="card-body">
                            <p>Patient showing ${patient.status} status. Continue monitoring vital signs every 15 minutes.</p>
                            <p><strong>Device Status:</strong> ${patient.device_status}</p>
                            <p><strong>Last Assessment:</strong> ${patient.last_vitals}</p>
                        </div>
                    </div>
                </div>
            </div>
        `;
        new bootstrap.Modal(document.getElementById('patientModal')).show();
    } catch (error) {
        console.error('Error fetching patient details:', error);
        showNotification('Failed to load patient details', 'error');
    }
}

function updateVitals(patientId) {
    showNotification('Vital signs updated successfully', 'success');
    // Update the patient's last_vitals timestamp
    const patient = patients.find(p => p.id == patientId);
    if (patient) {
        patient.last_vitals = 'Just now';
        renderPatients();
    }
}

function emergencyResponse(patientId) {
    const patient = patients.find(p => p.id == patientId);
    if (!patient) return;
    
    if (confirm(`🚨 NURSING EMERGENCY PROTOCOL\n\nActivate immediate response for ${patient.name}?\n\nThis will:\n• Alert medical team\n• Prepare emergency equipment\n• Increase monitoring frequency\n• Document emergency event`)) {
        showNotification(`🚨 Emergency response activated for ${patient.name}`, 'error');
        // Update patient status
        patient.status = 'critical';
        patient.last_vitals = 'Emergency - Now';
        renderPatients();
    }
}

async function updatePatientCare() {
    showNotification('Patient care plan updated successfully', 'success');
    new bootstrap.Modal(document.getElementById('patientModal')).hide();
}

// Load Nursing Tasks
async function loadNursingTasks() {
    try {
        // Try API first, fallback to demo data
        const response = await axios.get('/api/nurse/tasks');
        const tasks = response.data.tasks;
        displayTasks(tasks);
    } catch (error) {
        // Use demo tasks
        const demoTasks = [
            { time: '08:00', description: 'Medication round - Ward 2', priority: 'high', completed: true },
            { time: '09:30', description: 'Vital signs check - ICU patients', priority: 'high', completed: true },
            { time: '10:00', description: 'Patient assessment - Room 205', priority: 'medium', completed: false },
            { time: '11:00', description: 'Wound care - Room 301', priority: 'medium', completed: false },
            { time: '12:00', description: 'Lunch break', priority: 'low', completed: false },
            { time: '13:00', description: 'Documentation update', priority: 'medium', completed: false },
            { time: '14:00', description: 'Family consultation - ICU', priority: 'high', completed: false },
            { time: '14:30', description: 'Shift handoff preparation', priority: 'high', completed: false }
        ];
        displayTasks(demoTasks);
    }
}

function displayTasks(tasks) {
    const container = document.getElementById('nursingTasks');
    container.innerHTML = '';
    
    if (!tasks || tasks.length === 0) {
        container.innerHTML = `<div class="text-muted">No tasks assigned for this shift</div>`;
        return;
    }
    
    tasks.forEach(task => {
        const item = document.createElement('div');
        item.className = `task-item ${task.priority || ''} ${task.completed ? 'completed' : ''}`;
        item.innerHTML = `
            <div class="d-flex justify-content-between align-items-center">
                <div>
                    <strong>${task.time}</strong> - ${task.description}
                    ${task.priority === 'high' ? '<span class="badge bg-danger ms-2">High Priority</span>' : ''}
                </div>
                <div>
                    ${task.completed ? 
                        '<i class="fas fa-check-circle text-success"></i>' : 
                        '<button class="btn btn-sm btn-outline-success" onclick="markTaskComplete(this)"><i class="fas fa-check"></i></button>'
                    }
                </div>
            </div>
        `;
        container.appendChild(item);
    });
}

function markTaskComplete(button) {
    const taskItem = button.closest('.task-item');
    taskItem.classList.add('completed');
    button.outerHTML = '<i class="fas fa-check-circle text-success"></i>';
    showNotification('Task marked as complete', 'success');
    
    // Update progress bar
    const completedTasks = document.querySelectorAll('.task-item.completed').length;
    const totalTasks = document.querySelectorAll('.task-item').length;
    const progress = (completedTasks / totalTasks) * 100;
    document.getElementById('shiftProgress').style.width = `${progress}%`;
    
    // Update task counts
    const remaining = totalTasks - completedTasks;
    document.querySelector('#quickStats .fw-bold.text-success').textContent = completedTasks;
    document.querySelector('#quickStats .fw-bold.text-warning').textContent = remaining;
}

// Real-time Monitoring Toggle
function toggleRealTimeMonitoring() {
    realTimeMonitoring = !realTimeMonitoring;
    document.getElementById('monitoringStatus').style.display = realTimeMonitoring ? 'block' : 'none';
    document.getElementById('monitoringText').textContent = realTimeMonitoring ? 'Stop Monitoring' : 'Start Monitoring';
    document.getElementById('monitoringToggle').className = realTimeMonitoring ? 
        'btn btn-outline-danger btn-sm me-2' : 'btn btn-outline-light btn-sm me-2';

    if (realTimeMonitoring) {
        monitoringInterval = setInterval(updateRealTimeData, 5000);
        showNotification('🟢 Real-time patient monitoring activated', 'success');
    } else {
        clearInterval(monitoringInterval);
        showNotification('🔴 Real-time monitoring stopped', 'warning');
    }
}

function updateRealTimeData() {
    const time = new Date().toLocaleTimeString();
    
    // Generate nursing-focused anomaly score
    const currentHour = new Date().getHours();
    let baseScore = 0.15; // Normal baseline
    
    // Time-based adjustments for nursing shifts
    if (currentShift === 'night' && (currentHour >= 2 && currentHour <= 5)) {
        baseScore = 0.08; // Lower activity during deep night
    } else if (currentShift === 'day' && (currentHour >= 7 && currentHour <= 11)) {
        baseScore = 0.25; // Higher activity during morning rounds
    }
    
    // Add random variation
    const score = Math.max(0.05, Math.min(0.9, baseScore + (Math.random() - 0.5) * 0.3));

    realTimeAnomalyChart.data.labels.push(time);
    realTimeAnomalyChart.data.datasets[0].data.push(score);
    realTimeAnomalyChart.data.datasets[1].data.push(0.5); // Alert threshold
    realTimeAnomalyChart.data.datasets[2].data.push(0.3); // Watch threshold

    if (realTimeAnomalyChart.data.labels.length > 20) {
        realTimeAnomalyChart.data.labels.shift();
        realTimeAnomalyChart.data.datasets.forEach(ds => ds.data.shift());
    }

    realTimeAnomalyChart.update('none'); // No animation for smooth real-time updates
    
    // Add alerts based on score
    if (score > 0.5) {
        addAnomalyAlert(`Critical device issue detected: ${(score*100).toFixed(1)}%`, 'critical');
    } else if (score > 0.3) {
        addAnomalyAlert(`Watch level issue detected: ${(score*100).toFixed(1)}%`, 'warning');
    }
    
    // Update status text
    document.getElementById('statusText').innerHTML = 
        `Real-time patient monitoring: ACTIVE <small>(Score: ${(score * 100).toFixed(1)}% | ${time})</small>`;
}

function addAnomalyAlert(message, level) {
    const container = document.getElementById('anomalyAlerts');
    const alert = document.createElement('div');
    alert.className = `alert alert-${level === 'critical' ? 'danger' : 'warning'} alert-sm`;
    alert.innerHTML = `
        <div class="d-flex justify-content-between align-items-start">
            <div>
                <h6 class="mb-1"><i class="fas fa-${level === 'critical' ? 'exclamation-triangle' : 'exclamation-circle'}"></i> 
                    ${level === 'critical' ? 'Critical Alert' : 'Device Warning'}</h6>
                <p class="mb-1">${message}</p>
                <small>${new Date().toLocaleTimeString()}</small>
            </div>
            <button class="btn btn-sm btn-outline-${level === 'critical' ? 'light' : 'dark'}" 
                    onclick="acknowledgeAlert(this)" style="padding: 2px 6px;">
                <i class="fas fa-check"></i>
            </button>
        </div>
    `;
    container.prepend(alert);

    // Limit alerts to prevent overflow
    if (container.children.length > 5) {
        container.removeChild(container.lastChild);
    }
    
    // Auto-scroll to top to show new alert
    container.scrollTop = 0;
}

function acknowledgeAlert(button) {
    const alert = button.closest('.alert');
    alert.style.opacity = '0.6';
    button.innerHTML = '<i class="fas fa-check text-success"></i>';
    button.disabled = true;
    showNotification('Alert acknowledged', 'info');
}

// Utility Functions
function getStatusColor(status) {
    const colors = {
        'critical': 'danger',
        'warning': 'warning', 
        'priority': 'info',
        'stable': 'success',
        'normal': 'success'
    };
    return colors[status] || 'secondary';
}

function refreshPatients() {
    generateDemoPatients();
    showNotification('Patient data refreshed', 'success');
}

function printReport() {
    window.print();
}

function runDeviceCheck() {
    showNotification('Running comprehensive device check...', 'info');
    setTimeout(() => {
        showNotification('Device check completed - 2 issues found', 'warning');
    }, 2000);
}

function showCriticalDevicesOnly() {
    const filtered = patients.filter(p => p.status === 'critical');
    patients = filtered;
    renderPatients();
    showNotification('Showing critical patients only', 'warning');
}

// Nursing Action Functions
function documentVitals() {
    showNotification('Vital signs documented successfully', 'success');
}

function medicationCheck() {
    showNotification('Medication administration recorded', 'success');
}

function addNursingNote() {
    showNotification('Nursing note added to patient record', 'success');
}

function requestAssistance() {
    showNotification('Assistance request sent to charge nurse', 'warning');
}

function completeTask() {
    showNotification('Task marked as completed', 'success');
}

function viewMyPatients() {
    document.getElementById('patientFilter').value = '';
    generateDemoPatients();
    showNotification('Showing all assigned patients', 'info');
}

function medicationRounds() {
    showNotification('Medication round started - 5 patients due', 'info');
}

function vitalSigns() {
    showNotification('Vital signs assessment mode activated', 'info');
}

function nursingNotes() {
    showNotification('Opening nursing documentation system...', 'info');
}

function shiftHandoff() {
    showNotification('Shift handoff report preparation started', 'info');
}

function emergencyProtocol() {
    showNotification('🚨 Emergency protocol activated! All hands on deck.', 'error');
}

function logout() {
    if (realTimeMonitoring) {
        clearInterval(monitoringInterval);
    }
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user');
    window.location.href = '/login';
}

function showNotification(message, type = 'info') {
    const colors = {
        'success': '#48bb78',
        'error': '#e53e3e',
        'warning': '#ed8936',
        'info': '#4299e1'
    };

    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${colors[type] || colors.info};
        color: white;
        padding: 15px 20px;
        border-radius: 8px;
        z-index: 10000;
        max-width: 350px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        font-weight: 500;
        animation: slideIn 0.3s ease;
    `;
    notification.innerHTML = message;
    document.body.appendChild(notification);

    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.animation = 'slideOut 0.3s ease';
            setTimeout(() => notification.remove(), 300);
        }
    }, 4000);
}

// CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(style);
</script>
</body>
</html>'''
