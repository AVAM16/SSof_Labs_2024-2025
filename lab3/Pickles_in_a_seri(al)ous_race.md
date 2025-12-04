# Challenge `Pickles in a seri(al)ous race` writeup

- Vulnerability: Insecure deserialization
- Where: `/` endpoint
- Impact: Allows an attacker to execute arbitrary commands on the server by exploiting the deserialization process
- NOTE: The attacker can craft a malicious pickle payload to execute commands on the server.

## Steps to reproduce

1. pip3 install pwntools
2. modify the exploit to send the command `ls`
3. after finding the folder `home`, modify the exploit to send the command `ls home`
4. after finding the folder `ctf`, modify the exploit to send the command `ls home/ctf`
5. after finding the file `flag`, modify the exploit to send the command `cat home/ctf/flag`
6. execute and collect the flag

[(POC)](Pickles_in_a_seri(al)ous_race_poc.py)