# Challenge ` Write Specific Byte` writeup

- Vulnerability: Format String
- Where: `target` variable
- Impact: Allows to modify memory from the computer
- NOTE: 258 >> 24 = 0x102 and 0x102 & 0xff = 0x02 == 2

## Steps to reproduce

1. Verify that the 7th element in the stack is `41414141` by sending `AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x`, meaning that it is the beginning of the `buffer` variable
2. Run the python script to modify the value of the `target` variable (using the elf symbols and %hhn). 3 was added to the address of the `target` variable to get the most significant byte of the address. The inserted value is 254, because the first 4 bytes are in the address of the `target` variable.

[(POC)](Write_Specific_Byte.py)
