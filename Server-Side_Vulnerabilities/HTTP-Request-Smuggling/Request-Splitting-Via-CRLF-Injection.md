<h1>HTTP/2 request splitting via CRLF injection - FOR EDUCATIONAL PURPOSES ONLY</h1>

**Request splitting** is a technique where an attacker causes a single request to be interpreted as multiple HTTP requests by a downstream server. For example, when an HTTP/2 request is downgraded to HTTP/1.1,
injecting ```\r\n\r\n``` into a header value can cause the backend to interpret the injected bytes as the end of the original request's headers and the beginning of a second request. The attacker can therefore transform what the
frontend considers one HTTP/2 request into something like two HTTP/1.1 requests: the legitimate request followed by an attacker-controlled request. This can potentially lead to response queue poisoning, cache poisoning,
authentication bypass, or other request-smuggling impacts depending on how the affected components process the requests.

<h2>Scenario</h2>

The lab environment is vulnerable to request splitting. We will confirm this by eliciting a differential response. Then we will use the request splitting to poison the response queue until we get another user's response and
session cookie.

1. Confirm request splitting by eliciting a differential response

[Baseline Request && Response]

```
GET / HTTP/2
Host: 0adf0086032cd8bd80da0db9002400c9.web-security-academy.net

```

```
HTTP/2 200 OK
Content-Type: text/html; charset=utf-8
Set-Cookie: session=xt4LW85JBrQ2QfSHMlPrWKECya2ktTCc; Secure; HttpOnly; SameSite=None
X-Frame-Options: SAMEORIGIN
Content-Length: 8681
```

[Request Splitting Attack]

**Add a header to the baseline request, and after the header value, add \r\n\r\n and inject a new request**

<img width="1855" height="682" alt="image" src="https://github.com/user-attachments/assets/eedeeabf-63d9-4c7e-b3e4-f80d95c27fed" />

[Resend the Baseline request with the CRLF Injection - We Get a 404 Response]

```
HTTP/2 404 Not Found
Content-Type: application/json; charset=utf-8
Set-Cookie: session=JL1Gd6PNrkvrXjRqPpczWcH0umMkbMcb; Secure; HttpOnly; SameSite=None
X-Frame-Options: SAMEORIGIN
Content-Length: 11

"Not Found"
```

<mark>We have now proved that our crlf injected request caused the requests to be split and leads to differential responses for the baseline request</mark>

2. Poison the response queue until you get another user's request. You will mainly get 404's as a response to your request, any other response is another user's traffic. You may have to send the request multiple times
until you get another user's traffic response.

<img width="433" height="673" alt="image" src="https://github.com/user-attachments/assets/231efe5b-8139-4bd6-a30b-db2081542bdd" />

3. Eventually, we get another user's response. We can use their session cookie to hijack their session.

<img width="1858" height="638" alt="image" src="https://github.com/user-attachments/assets/c4323098-3f44-4b90-89f2-05af19a6c442" />

<img width="1411" height="686" alt="image" src="https://github.com/user-attachments/assets/045f32e4-77cd-4a13-9e6f-39b30bf2ca01" />

<img width="1417" height="683" alt="image" src="https://github.com/user-attachments/assets/a6e8b69d-0bf7-4319-9701-4d900d61d33a" />














