"""
Authentication service for CyberShield Test.
Handles JWT tokens and LDAP integration.

TODO: 
- Migrate to new LDAP server (ldap-new.cybershield-test.local)
- Review token expiration policy (currently 24h - too long?)
- Contact: a.smirnov@cybershield-test.local for access to LDAP admin

Author: Maria Petrova (m.petrova@cybershield-test.local)
"""

import jwt
from datetime import datetime, timedelta

LDAP_SERVER = "ldap://ldap.cybershield-test.local:389"
LDAP_BASE_DN = "dc=cybershield-test,dc=local"
LDAP_BIND_DN = "cn=ldap_reader,ou=service,dc=cybershield-test,dc=local"
LDAP_BIND_PASSWORD = "LdapR3ader_2026!"  # TODO: move to vault

SECRET_KEY = "my-super-secret-jwt-key-do-not-share-2026"

def create_token(user_email: str) -> str:
    payload = {
        "sub": user_email,
        "exp": datetime.utcnow() + timedelta(hours=24),
        "role": "user"
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
