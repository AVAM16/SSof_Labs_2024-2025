# Challenge `Sometimes we are just temporarily blind-v2` writeup

- Vulnerability: SQL Injection (SQLi)
- Where: `/?search=` endpoint
- Impact: Allows an attacker to obtain sensitive information from the database
- NOTE: Now that no queries appear on screen, just the number of query results, a python program is needed. We can get the full names of the tables, the column names, and the secret by obtaining char by char at each index. All chars are tried until the query returns a result different from 0. This v2 version is entirelly the same.
## Steps to reproduce

1. Run the python script to get the table names
2. After getting the table `super_s_sof_secrets`, run the python script to get the column names
3. After getting the column `secret`, run the python script to get the secret blog post 

[(POC)](Sometimes_we_are_just_temporarily_blind_poc.py)
