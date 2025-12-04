from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23055

s = remote(SERVER, PORT)
current = 0
target = int(s.recv(1024).decode().split("\n")[1].split(" ")[-1].removesuffix("."))

while current != target:
    s.sendline(b"MORE")
    
    response = s.recv(1024).decode()
    
    if "CURRENT" in response:
        current = float(response.split("CURRENT = ")[1].split(".")[0])

s.sendline(b"FINISH")

final_response = s.recv(1024).decode()
print(final_response)

s.close()