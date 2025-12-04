# Challenge `Simple Overflow` writeup

- Vulnerability: Buffer Overflow
- Where: `buffer` and `test` variables
- Impact: Allows an attacker to overwrite the value of the `test` variable by overflowing the buffer

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb simple`
3. `break main`
4. `run`
5. `print &buffer`
6. `print &test`
7. run python script with the address of buffer and test

[(POC)](Simple_Overflow_poc.py)
