# Y3-06 | Cybersecurity and Privacy

Status: V1 QA accepted. RC2 framework, D14 routine production; D15 freeze preserved.

## Coverage
12 slides: CIA objectives (1), threats and risk (2), authentication and authorisation (3), least privilege (4), encryption (5), hashing and password storage (6), SQL injection prevention with executable parameter binding (7), XSS prevention (8), CSRF prevention (9), secrets management (10), privacy by design (11), secure delivery and response (12). Original defensive examples; no live target, exploit procedure or compliance certification. Local in-memory SQLite fixture checks the displayed function with ordinary names, a name containing an apostrophe and a missing value. HTML escaping assertion is supplementary and is not a universal XSS defence.

## Reference basis
- OWASP Cheat Sheet Series: [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- NIST CSF 2.0 and NIST Privacy Framework: https://www.nist.gov/cyberframework and https://www.nist.gov/privacy-framework
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html

Scope: general security/privacy engineering, not jurisdiction-specific legal advice, penetration testing or a complete cryptographic protocol. Native Windows rendering untested. [Source](build.py).

## Accepted V1
[PDF](Cybersecurity-and-Privacy.pdf) | [PowerPoint](Cybersecurity-and-Privacy.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Run 46515880558; publication e8bf46e36ed8efff2ab4b1d41b6651ff0162e2a4. 12 slides, 322 editable shapes; 14/14 independent hashes matched; 12/12 renders inspected. QA 97/100 under D14, not explicitly owner-approved. Minor local spacing and introductory scope limitations recorded in review; no blocking defects.
