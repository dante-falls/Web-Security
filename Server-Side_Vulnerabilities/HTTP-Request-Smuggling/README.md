<h1>What Is HTTP Request Smuggling? - FOR EDUCATIONAL PURPOSES ONLY</h1>

<img width="730" height="692" alt="image" src="https://github.com/user-attachments/assets/0a81dcf5-0a99-4f5e-8a73-bbf041ea9219" />

[Classic HTTP/1.1 variants]

	CL.TE – Front‑end uses Content‑Length, back‑end uses Transfer‑Encoding.

	TE.CL – Front‑end uses Transfer‑Encoding, back‑end uses Content‑Length.

	TE.TE – Both sides use Transfer‑Encoding, but obfuscation (e.g., duplicate or malformed TE values) causes disagreement.


[HTTP/2 → HTTP/1.1 downgrade variants]

	H2.CL – HTTP/2 → HTTP/1.1 with Content‑Length framing.

	H2.TE – HTTP/2 → HTTP/1.1 with Transfer‑Encoding framing.

	H2.0 – HTTP/2 body ignored/desynchronization.

	CL.0 – Origin ignores Content‑Length.

	0.CL – Front‑end ignores Content‑Length.


[Other modern/edge cases]

	TE.0 – Transfer‑Encoding with zero‑length chunk tricks.

	Pause‑based desync – Using TCP pause frames to manipulate framing.

	Chunk‑extension smuggling – CVE‑2025‑55315 style exploits.

	Browser‑powered desync – Client‑side manipulation of request framing.

	Request tunnelling – Using multiple proxies to bypass controls.

	Response queue poisoning – Injecting malicious responses into the backend queue.



**Metaphoric Explanation**

Imagine there are two people reading the same package.

You hand a package to a receptionist, who then gives it to a warehouse worker.

The receptionist says:
“This package ends when I reach the special marker.”

The warehouse worker says:
“Nope. I don't care about that marker. I was told the package is exactly 100 bytes long.”

Now imagine you deliberately make the package confusing:

<mark>[Package-A][Package-B]</mark>

The receptionist and warehouse worker can disagree about where the package ends.

The receptionist thinks:
“That's all one package.”

But the warehouse worker thinks:
“Package A ended here. Oh! There's another package waiting!”

So you have smuggled Package B inside Package A.

HTTP Request Smuggling works the same way. The proxy and backend disagree on where an HTTP request ends, allowing you to smuggle in another request.

**Technical Explanation**

Most modern applications work something like this:

You send an HTTP request<br></br>▼<br></br>Your request reaches the [Reverse Proxy / Load Balancer]<br></br>▼<br></br>The proxy sends your request to the [Web Server]<br></br>▼<br></br>Web server sends your request to the [Application]

Proxy thinks:

┌──────────── Request 1 ────────────┐
                                  END


Backend thinks:

┌──────── Request 1 ────────┐┌── Request 2 ──┐
                            END               ...


That second request is the smuggled request.

And here's the scary part:

the smuggled request may get processed as if it came from somebody else.

That's why request smuggling can become things like:
- bypassing access controls
- poisoning another user's request
- stealing credentials/session information
- cache poisoning
- performing actions with another user's privileges


HTTP/1.1 has two important ways of determining where a request body ends:

1. Content-Length: 20 - this means the request body has exactly 20 bytes. The server reads 'hellothisis20bytesok' and considers the request complete.

Example:

```
POST /feedback HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 20

hellothisis20bytesok
```

2. Transfer-Encoding: chunked - the request body will be sent as chunked encoding. The 20 means 'the next chunk contains 20 bytes'...then you send the content...then the 0 means 'the chunked body has ended'

Example:

```
POST /search HTTP/1.1
Host: normal-website.com
Content-Type: application/x-www-form-urlencoded
Transfer-Encoding: chunked

b
q=smuggling
0
```

Attacker sends a request<br></br>▼<br></br> request reaches Reverse Proxy - uses TE<br></br>▼<br></br>Reverse Proxy sends request to Backend Server - uses CL

This is where terms like TE.CL and CL.TE come from.

**TE.CL**

Front-end: Transfer-Encoding<br></br>Back-end:  Content-Length

**CL.TE**

Front-end: Content-Length<br></br>Back-end:  Transfer-Encoding

**TE.TE**

TE.TE behavior: obfuscating the TE header

Here, the front-end and back-end servers both support the Transfer-Encoding header, but one of the servers can be induced not to process it by obfuscating the header in some way.

There are potentially endless ways to obfuscate the Transfer-Encoding header. For example:

```
Transfer-Encoding: xchunked

Transfer-Encoding : chunked

Transfer-Encoding: chunked
Transfer-Encoding: x

Transfer-Encoding:[tab]chunked

[space]Transfer-Encoding: chunked

X: X[\n]Transfer-Encoding: chunked

Transfer-Encoding
: chunked
```

<h1>HTTP2 Request Smuggling</h1>

Request smuggling is fundamentally about exploiting discrepancies between how different servers interpret the length of a request. HTTP/2 introduces a single, robust mechanism for doing this, which has long been thought to make it inherently immune to request smuggling.

HTTP/2 messages are sent over the wire as a series of separate "frames". Each frame is preceded by an explicit length field, which tells the server exactly how many bytes to read in. Therefore, the length of the request is the sum of its frame lengths.

<h2>HTTP/2 Downgrading</h2>

HTTP/2 downgrading is the process of rewriting HTTP/2 requests using HTTP/1 syntax to generate an equivalent HTTP/1 request. Web servers and reverse proxies often do this in order to offer HTTP/2 support to clients while communicating with back-end servers that only speak HTTP/1.

<img width="835" height="272" alt="image" src="https://github.com/user-attachments/assets/6bb85331-ff54-4d3b-bf50-9cf1f190be61" />

<img width="837" height="318" alt="image" src="https://github.com/user-attachments/assets/469ceac8-0890-4b58-b210-9eff4389a7fa" />


<h2>H2.CL HTTP Request Smuggling</h2>

### H2.CL HTTP Request Smuggling

**H2.CL** occurs when an HTTP/2 frontend downgrades a request to HTTP/1.1, but the frontend and backend disagree about where the request ends.

HTTP/2 uses its **DATA frame length** to determine how much data belongs to the request. However, an attacker may be able to supply a misleading `Content-Length` value that is carried into the downgraded HTTP/1.1 request.


**Example:**

```http
:method: POST
:path: /
:authority: target.example
content-length: 0

GET /admin HTTP/1.1
Host: target.example
```

Conceptually:

```text
HTTP/2 request
      │
      │ DATA frames contain:
      │ "GET /admin HTTP/1.1..."
      │
      ▼
HTTP/2 Frontend
      │
      │ Downgrades to HTTP/1.1
      │ Content-Length: 0
      ▼
HTTP/1.1 Backend
      │
      │ Reads 0 bytes as the request body
      │
      ▼
GET /admin HTTP/1.1
      │
      │ May be interpreted as
      │ a separate HTTP/1.1 request
```

The desynchronization occurs because **the HTTP/2 frontend considers the DATA-frame contents part of the HTTP/2 request, while the downgraded HTTP/1.1 backend uses `Content-Length: 0` and may interpret the remaining bytes as a new request**.

**Key takeaway:** H2.CL is a request-boundary desynchronization caused by a mismatch between **HTTP/2 framing** and the **`Content-Length` used by the downgraded HTTP/1.1 backend**.


<h2>H2.TE HTTP Request Smuggling</h2>

**H2.TE** occurs when an HTTP/2 frontend accepts a `Transfer-Encoding: chunked` header and passes it to an HTTP/1.1 backend during protocol downgrading.

`Transfer-Encoding: chunked` is incompatible with HTTP/2, so a properly implemented frontend should reject or strip this header. If it fails to do so, the downgraded HTTP/1.1 backend may interpret the request as chunked.

**Example:**

```http
:method: POST
:path: /
:authority: target.example
transfer-encoding: chunked

0

GET /admin HTTP/1.1
Host: target.example
```

Conceptually:

```text
HTTP/2 request
      │
      │ transfer-encoding: chunked
      │
      │ DATA frames contain:
      │ "0\r\n\r\nGET /admin HTTP/1.1..."
      ▼
HTTP/2 Frontend
      │
      │ Fails to strip Transfer-Encoding
      │
      │ Downgrades to HTTP/1.1
      ▼
HTTP/1.1 Backend
      │
      │ Transfer-Encoding: chunked
      │
      │ Sees a zero-length chunk
      │ and considers the first request finished
      ▼
GET /admin HTTP/1.1
      │
      │ May be interpreted as
      │ a separate request
```

The desynchronization occurs because **the HTTP/2 frontend uses HTTP/2's DATA-frame boundaries, while the downgraded HTTP/1.1 backend uses `Transfer-Encoding: chunked` to determine where the request ends**. The `0` chunk tells the backend that the first request is complete, leaving the following bytes to potentially become a second request.

**Key takeaway:** H2.TE is essentially an HTTP/2-to-HTTP/1.1 downgrade vulnerability where a forbidden `Transfer-Encoding: chunked` header survives the downgrade and causes the backend to interpret the request using chunked encoding.
