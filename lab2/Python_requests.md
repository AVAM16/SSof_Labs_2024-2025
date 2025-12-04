# Challenge `Python requests` writeup

- Vulnerability: Endpoint is vulnerable to brute-force attack
- Where: `/hello` and `/more` endpoints
- Impact: Allows to determine the server's secret by incrementally guessing the target number
- NOTE: The server responds with incremental values that can be used to reach the target number step by step.

## Steps to reproduce

1. pip3 install requests
2. python3 Python_requests_poc.py
3. copy the output

[(POC)](Python_requests_poc.py)