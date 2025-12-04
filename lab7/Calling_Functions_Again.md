# Challenge `Calling Functions Again` writeup

- Vulnerability: Format String
- Where: `win` function
- Impact: Allows to illegally call a function

## Steps to reproduce

1. Verify that the 7th element in the stack is `41414141` by sending `AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x`, meaning that it is the beginning of the `buffer` variable
2. Run the python script to call the `win` function. Finds the address of the `win` function and writes it to the `got` address of the `puts` function. Then, calls the `puts` function to call the `win` function. Use the `fmtstr_payload` function from the `pwntools` library.

[(POC)](Calling_Functions_Again.py)
