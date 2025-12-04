# Challenge `Secure by Design` writeup

- Vulnerability: Endpoint is vulnerable to privilege escalation
- Where: `/` endpoint
- Impact: Allows an attacker to escalate privileges to an admin user by manipulating cookies
- NOTE: The attacker can change the `user` cookie value to `admin` encoded in base64 to gain admin access.

## Steps to reproduce

1. pip3 install requests
2. python3 Secure_by_Design_poc.py
3. copy the output

[(POC)](Secure_by_Design_poc.py)