# Server-Side Request Forgery
# CWE-918 | Severity: HIGH
# File: tests/test_requests.py line 2822

**Risk:** HTTP request URL built from user input. Attacker reaches internal services.

**Fix:** Whitelist allowed domains. Block requests to internal IP ranges (RFC 1918).
