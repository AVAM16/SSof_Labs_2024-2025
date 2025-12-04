# Challenge `Return Address` writeup

- Vulnerability: Buffer Overflow
- Where: return address
- Impact: Allows an attacker to call the `win` function by overflowing the buffer and overwriting the return address
- NOTE: Need to look in the stack for the return address

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb return`
3. `break challenge`
4. `run`
5. find in the stack the return address (the last address in the stack)
6. `info address win`
7. `print &buffer`
8. run python script with the address of buffer and test
9. use the address of win function

[(POC)](Return_Address_poc.py)
