# Challenge `Calling Functions` writeup


- Vulnerability: Buffer Overflow
- Where: `buffer` and `fp` variables
- Impact: Allows an attacker to call the `win` function by overflowing the buffer and overwriting the return address

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb functions`
3. `break main`
4. `run`
5. `info address win`
6. `print &buffer`
7. `print &fp`
8. run python script with the address of buffer and test
9. use the address of win function

[(POC)](Calling_Functions_poc.py)
