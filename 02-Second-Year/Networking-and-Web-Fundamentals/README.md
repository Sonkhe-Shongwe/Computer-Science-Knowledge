# Y2-09 | Networking and Web Fundamentals
Status: QA accepted under D14; first year frozen under D15. Approved RC2 framework; 14 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–2 | TCP/IP layers, addressing, routing |
| 3–5 | TCP, UDP, reliable delivery, ports, sockets |
| 6–7 | DNS, TLS |
| 8–10 | HTTP, methods, status codes, REST, JSON |
| 11–12 | Cookies, sessions, proxies, frontend and backend |
| 13–14 | Platform constraints and troubleshooting |

Reference basis: [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293.html), [RFC 9110 HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [MDN HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), [MDN cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies). Original conceptual diagrams. The TCP/IP model is a simplified four-layer model. Documentation addresses are reserved illustrative addresses, not live hosts. Routing example assumes ordinary destination-prefix forwarding; policy routing may differ. TCP provides an ordered byte stream and cannot guarantee delivery if a connection fails; application acknowledgement is separate. TCP sequence numbers are relative in the diagram, which omits the connection handshake. UDP preserves datagram boundaries, not delivery guarantees. DNS resolution is simplified; caches and delegation vary. TLS diagram is conceptual, not an exact TLS 1.3 message transcript; certificates and authentication depend on configuration, and traffic protection is between TLS endpoints. HTTP/1.1 example shows a GET and a response with 8-byte JSON content; CRLF separators and any additional required framing are assumed. HTTP/3 runs over QUIC, not TCP. Idempotence refers to intended effect of repeated identical requests, not identical status codes. REST also has constraints such as uniform interface, cacheability and layered system; JSON is optional. Server-side session storage is a common web pattern, not itself a REST stateless interaction guarantee. Cookie flags do not eliminate XSS or CSRF; see Y3-06. CI uses standard library Python and ephemeral loopback sockets only; no external DNS, TLS handshake, production HTTP endpoint, browser or mobile deployment is tested. HTTPServer is a teaching example, not a production server. Native Windows PowerPoint rendering untested.

Terminology: TCP = Transmission Control Protocol; UDP = User Datagram Protocol; DNS = Domain Name System; TTL = time to live; TLD = top-level domain; TLS = Transport Layer Security; HTTP = Hypertext Transfer Protocol; REST = Representational State Transfer; JSON = JavaScript Object Notation. Slide 9 is not exhaustive: successful PUT creating a previously nonexistent target representation returns 201 Created; modification returns 200 or 204. Common errors include 400 Bad Request, 401 Unauthorized (authentication required), 403 Forbidden, 404 Not Found and 500 Internal Server Error. See RFC 9110.

## Acceptance
Run 46503013039 passed. Independent hashes: 16/16. All 14 renders directly inspected and accepted. [PDF](Networking-and-Web-Fundamentals.pdf) | [PPTX](Networking-and-Web-Fundamentals.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json).
