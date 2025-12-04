# Challenge `Super Secure Lottery` writeup

- Vulnerability: Buffer Overflow
- Where: run_lottery reading
- Impact: Allows an attacker to overwrite the value of the `guess` variable by overflowing the buffer
- NOTE: The last 8 bytes are for the prize variable. Any overflow 'A' * n will work given n >= 56.

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb lottery`
3. `break main`
4. `run`
5. `print &lottery`
6. `break run_lottery`
7. `run`
8. `print &guess`


[(POC)](Super_Secure_Lottery_poc.py)
