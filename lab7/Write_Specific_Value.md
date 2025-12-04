# Challenge `Write Specific Value` writeup

- Vulnerability: Format String
- Where: `target` variable
- Impact: Allows to modify memory from the computer
- NOTE: This challenge is similar to the `Write to Memory` challenge, but the goal is to write a specific value to the `target` variable. The notation `%N$t` is used to make sure the 327 value is written. 

## Steps to reproduce

1. Verify that the 7th element in the stack is `41414141` by sending `AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x`, meaning that it is the beginning of the `buffer` variable
2. Run the python script to modify the value of the `target` variable (using the elf symbols and %n). The inserted value is 323, because the first 4 bytes are in the address of the `target` variable.

[(POC)](Write_Specific_Value.py)
