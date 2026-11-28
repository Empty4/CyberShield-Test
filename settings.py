# CyberShield Test - Internal Configuration
# Last modified by: d.kozlov@cybershield-test.local (2026-11-15)

import os

class Settings:
    PROJECT_NAME = "CyberShield Test API"
    VERSION = "2.4.1"
    
    # Internal services
    AUTH_SERVICE_URL = "http://auth.cybershield-test.local:8080"
    MONITORING_URL = "https://grafana.cybershield-test.local"
    LOG_AGGREGATOR = "https://kibana.cybershield-test.local:5601"
    
    # CORS
    ALLOWED_ORIGINS = [
        "https://app.cybershield-test.local",
        "https://admin.cybershield-test.local",
        "http://localhost:3000",  # dev
    ]
    
    # Admin contacts for alerts
    ONCALL_ENGINEER = "d.kozlov@cybershield-test.local"
    SECURITY_TEAM = "soc@cybershield-test.local"
