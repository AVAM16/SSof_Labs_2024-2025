# Challenge `PwnTools Sockets` writeup

- Vulnerability: Endpoint is vulnerable to brute-force attack
- Where: `/` endpoint
- Impact: Allows to determine the server's target number by incrementally guessing the current number
- NOTE: The server responds with the current number, which can be used to reach the target number step by step.

## Steps to reproduce

1. pip3 install pwntools
2. python3 PwnTools_Sockets_poc.py
3. copy the output

[(POC)](PwnTools_Sockets_poc.py)