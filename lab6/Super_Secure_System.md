# Challenge `Super Secure System` writeup

- Vulnerability: Buffer Overflow
- Where: check_password return address
- Impact: Allows an attacker to bypass the password check by overflowing the buffer and overwriting the return address
- NOTE: Due to being limited to 64 bytes, we need to use the ebx and ebp addresses to find the return address

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb check`
3. `disassemble main` and get the address of end of the if
4. `break check_password`
5. `run`
6. `print &buffer`
7. `info frame` and find ebx address
8. find ebx and ebd addresses in the registers list


[(POC)](Super_Secure_System_poc.py)
