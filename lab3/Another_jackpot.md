# Challenge `Another jackpot` writeup

- Vulnerability: Endpoint is vulnerable to race condition
- Where: `/jackpot` endpoint
- Impact: Allows to determine the jackpot number by repeatedly attempting to log in and access the jackpot endpoint
- NOTE: The server responds with the flag when the correct conditions are met.

## Steps to reproduce

1. pip3 install requests
2. python3 Another_jackpot_poc.py
3. find the flag in the output

[(POC)](Another_jackpot_poc.py)