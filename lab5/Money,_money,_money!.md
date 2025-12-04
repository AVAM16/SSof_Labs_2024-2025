# Challenge `Money, money, money!` writeup

- Vulnerability: SQL Injection (SQLi)
- Where: `/profile` endpoint
- Impact: Allows an attacker to modify an unwanted value in the database
- NOTE: The attacker can use a SQL injection payload to modify the value of the `tokens` field in the database. The bio field already modifies the value of the `bio` field of the user and the attacker can also modify the value of the `tokens` field.
## Steps to reproduce

1. Go to the register page
2. Create a new user with a random username and password
3. Go to the login page
4. Insert the login credentials
5. Click *Login*
6. In the search bar, insert the following payload
    ```sql
    ' UNION SELECT null, name, null FROM sqlite_master WHERE type='table' --
    ```
    to get the tables
7. In the search bar, insert the following payload
    ```sql
    ' UNION SELECT null, name, null FROM pragma_table_info('user') --
    ```
    to get the column names
8. Click *Profile(username)*
9. Insert the following payload in the *Bio* field
    ```sql
    ', tokens='2183
    ```
10. Click *Update Profile* 
11. The flag will be displayed
