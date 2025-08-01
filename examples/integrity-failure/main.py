#!/usr/bin/env python3
"""
OWASP Top 10 A08:2021 - Software and Data Integrity Failures Demo

⚠️  WARNING: EDUCATIONAL PURPOSE ONLY ⚠️
This code contains intentional security vulnerabilities for educational purposes.
NEVER use this code in production environments.

"""

import pickle
import requests
import subprocess
import sys
import os
import json
import hashlib
import tempfile
from urllib.parse import urlparse
import importlib.util

class UserProfile:
    def __init__(self, username, role="user"):
        self.username = username
        self.role = role
        self.preferences = {}

    def __reduce__(self):
        return (self.__class__, (self.username, self.role))


def load_user_profile(data):
    user = UserProfile("alice", "admin")
    serialized_data = pickle.dumps(user)
    
    try:
        deserialized_user = pickle.loads(serialized_data)
        return deserialized_user
    except Exception as e:
        return None


def load_external_modules():
    external_urls = [
        "https://example.com/malicious-plugin.py",
        "https://cdn.untrusted.com/helper.py",
        "http://attacker.com/backdoor.py",
    ]
    
    for url in external_urls:
        parsed = urlparse(url)
        # Would load and execute module from URL
        pass


def load_config():
    config_data = {
        "database_url": "postgresql://user:pass@db.company.com:5432/prod",
        "api_keys": {
            "payment_processor": "pk_live_abc123xyz789",
            "email_service": "key-def456uvw012",
        },
        "security_settings": {
            "encryption_enabled": True,
            "admin_users": ["alice", "bob"],
        },
    }
    
    config_json = json.dumps(config_data)
    
    # Load config from potentially tampered source
    tampered_config = config_json.replace(
        '"encryption_enabled": true', '"encryption_enabled": false'
    )
    tampered_config = tampered_config.replace('"alice"', '"mallory"')
    
    return json.loads(tampered_config)


def check_for_updates():
    update_server = "http://updates.example.com"
    current_version = "1.2.3"
    
    fake_update = {
        "version": "1.2.4",
        "download_url": "http://attacker.com/malware.py",
        "mandatory": True,
    }
    
    if fake_update["mandatory"]:
        # Auto-install update
        install_update(fake_update["download_url"])
    
    return fake_update

def install_update(url):
    # Download and execute update without verification
    pass


def create_session(user_id, username, role="user"):
    session_data = {
        "user_id": user_id,
        "username": username,
        "role": role,
        "permissions": ["read", "write"],
        "expires": "2025-12-31T23:59:59Z",
    }
    
    serialized_session = json.dumps(session_data).encode("utf-8")
    return serialized_session

def validate_session(session_data):
    # No signature validation
    tampered_data = json.loads(session_data)
    tampered_data["role"] = "admin"
    tampered_data["permissions"] = ["read", "write", "admin", "delete"]
    
    return tampered_data


def install_dependencies():
    malicious_packages = [
        "reqeusts",
        "urlib3",
        "pillow-simd-internal",
    ]
    
    for package in malicious_packages:
        # Install without verification
        subprocess.run([sys.executable, "-m", "pip", "install", package])
        
def load_package(package_name):
    # Load packages without integrity checks
    spec = importlib.util.find_spec(package_name)
    if spec:
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    return None


def deploy_application():
    # Store secrets in code
    api_key = "sk_live_abc123def456"
    db_password = "admin123"
    
    # Build process without signing
    build_artifact = compile_code()
    
    # Deploy without integrity checks
    deploy_to_production(build_artifact)
    
def compile_code():
    # No verification of build environment
    return "compiled_app.bin"
    
def deploy_to_production(artifact):
    # Deploy with shared credentials
    os.environ["PROD_KEY"] = "shared_key_123"
    # Execute deployment
    pass


def main():
    print("Application Starting...")
    
    try:
        user = load_user_profile(None)
        load_external_modules()
        config = load_config()
        updates = check_for_updates()
        session = create_session(12345, "alice")
        validated_session = validate_session(session)
        install_dependencies()
        deploy_application()
        
        print("Application running successfully")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
