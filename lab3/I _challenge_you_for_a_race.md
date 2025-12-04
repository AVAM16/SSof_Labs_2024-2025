# Challenge `I challenge you for a race` writeup

- Vulnerability: Time-of-check to time-of-use (TOCTOU) race condition
- Where: `/challenge/challenge` executable
- Impact: Allows an attacker to exploit the race condition to gain unauthorized access to the target file
- NOTE: The attacker creates a symbolic link to the target file during the execution of the challenge executable to exploit the race condition.

## Steps to reproduce

1. ssh into the machine
2. create a folder in `/tmp/` named *azeite*
3. cd into the folder
4. `nano I_challenge_you_for_a_race_poc.sh`
5. paste code into the file
6. `chmod +x I_challenge_you_for_a_race_poc.sh`
7. `./I_challenge_you_for_a_race_poc.sh`

[(POC)](I_challenge_you_for_a_race_poc.sh)