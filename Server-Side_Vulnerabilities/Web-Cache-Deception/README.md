<h1>Web Cache Deception - FOR EDUCATIONAL PURPOSES ONLY</h1>

**Web Cache Deception (WCD)** is a vulnerability where an attacker tricks a web cache into storing a sensitive, dynamically generated response as if it were a cacheable static resource. The underlying issue is usually a **parsing or routing discrepancy between the cache and the origin server**. The cache may interpret a URL as a static file based on its path or extension, while the origin interprets the same URL as a request for sensitive dynamic content.

For example, assume an authenticated user normally requests their account page:

```http
GET /my-account HTTP/1.1
Host: vulnerable.example
Cookie: session=VICTIM_SESSION
```

The origin returns personalized information:

```http
HTTP/1.1 200 OK
Content-Type: text/html

<h1>My Account</h1>
<p>Email: victim@example.com</p>
<p>API Key: SECRET-123</p>
```

An attacker may discover that the application also accepts additional path material:

```http
GET /my-account/foo.css HTTP/1.1
Host: vulnerable.example
Cookie: session=VICTIM_SESSION
```

The **origin** may route `/my-account/foo.css` to the same account handler and therefore return the victim's private account page. However, the **cache** may see the `.css` extension and classify the response as a static resource:

```text
Cache:  /my-account/foo.css → static CSS resource → CACHE RESPONSE
Origin: /my-account/foo.css → /my-account       → PRIVATE RESPONSE
```

If the victim can be induced to request the deceptive URL, the cache may store their personalized response under `/my-account/foo.css`. The attacker can then request the same URL without authentication and potentially receive the cached victim-specific response:

```http
GET /my-account/foo.css HTTP/1.1
Host: vulnerable.example
```

```http
HTTP/1.1 200 OK
Content-Type: text/html
X-Cache: HIT

<h1>My Account</h1>
<p>Email: victim@example.com</p>
<p>API Key: SECRET-123</p>
```

The fundamental distinction from **Web Cache Poisoning** is that WCD attempts to cache **legitimate but sensitive content**, whereas cache poisoning attempts to cache **attacker-controlled malicious content**. When testing for WCD, look for sensitive `GET` endpoints, determine whether the origin accepts additional path segments, and then test whether those paths can be made to resemble cacheable static resources. The key question is: **"Does the cache interpret this URL differently from the origin?"**
