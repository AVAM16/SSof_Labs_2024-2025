# Challenge `Guess a BIG Number` writeup

- Vulnerability: Endpoint is vulnerable to brute-force attack
- Where: `/number/{guess}` endpoint
- Impact: Allows to find the server's guess by enumeration
- NOTE: The server responds with "Higher", "Lower", or "SSof" based on the guess, which can be exploited to determine the correct number. The computing time in this case is O(log2(n)) where n is the range of numbers to guess from.

## Steps to reproduce

1. pip3 install requests
2. python3 Guess_a_BIG_Number_poc.py
3. copy the output

[(POC)](Guess_a_BIG_Number_poc.py)