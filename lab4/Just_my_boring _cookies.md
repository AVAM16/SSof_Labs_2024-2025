# Challenge `My favourite cookies` writeup

- Vulnerability: Cross-Site Scripting (XSS)
- Where: `/?search=` endpoint
- Impact: Allows an attacker to steal cookies by injecting malicious JavaScript code
- NOTE: The attacker can use the injected script to read and exfiltrate cookies.

## Steps to reproduce

1. Open the website in the browser of choice
2. Insert the following html code in the search bar
```html
<script>document.write(document.cookie);</script>
```
3. Press enter
4. A cookie named *secret* will be displayed on the screen
