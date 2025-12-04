# Challenge `I will take care of this site` writeup

- Vulnerability: SQL Injection (SQLi)
- Where: `/login` endpoint
- Impact: Allows an attacker to bypass authentication and gain admin access
- NOTE: The attacker can use a SQL injection payload to log in as the admin user without knowing the password.

## Steps to reproduce

1. Go to the login page
2. Insert the following payload in the *Username* field
    ```sql
    admin' OR '1'='1
    ```
3. Insert any password in the *Password* field
4. Click *Login*
5. Click *Profile(admin)*
6. The flag will be displayed in the *Bio* field
