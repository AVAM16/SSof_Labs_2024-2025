# Challenge `Write Big Numbers` writeup

- Vulnerability: Format String
- Where: `target` variable
- Impact: Allows to modify memory from the computer

## Steps to reproduce

1. Verify that the 7th element in the stack is `41414141` by sending `AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x`, meaning that it is the beginning of the `buffer` variable
2. Run the python script to modify the value of the `target` variable (using the elf symbols and %hn). Since *deadbeef* is 8 bytes long, we need to write it in two steps. The first step writes the first 4 bytes of the address of the `target` variable, and the second step writes the last 4 bytes of the address of the `target` variable.

[(POC)](Write_Big_Numbers.py)
