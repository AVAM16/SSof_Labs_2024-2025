import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt:23052"

s = requests.Session()
s.get(SERVER)

n = 100000
i = 1
a = n / 2

while True:
    response = s.get(SERVER + "/number/" + str(int(a)))

    if "Higher" in response.text:
        a += n / (2 * i)
    elif "Lower" in response.text:
        a -= n / (2 * i)
    elif "SSof" in response.text:
        print(response.text)
        break
    else:
        print("Unexpected response:", response.text)
        break

    i *= 2

