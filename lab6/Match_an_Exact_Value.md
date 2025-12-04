# Challenge `Match an Exact Value` writeup

- Vulnerability: Buffer Overflow
- Where: `buffer` and `test` variables
- Impact: Allows an attacker to overwrite the value of the `test` variable by overflowing the buffer
- NOTE: Need to invert the Debian notation of the test value

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb match`
3. `break main`
4. `run`
5. `print &buffer`
6. `print &test`
7. run python script with the address of buffer and test
8. invert the Debian notation of the test value

[(POC)](Match_an_Exact_Value_poc.py)
