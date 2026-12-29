# Security audit: psf/requests

Date: 2026-12-29 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 11 issue(s): 7 critical, 4 high.

## Findings

### 1. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 1550

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
assert pickle.loads(pickle.dumps(r.request))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 2. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 1554

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
pr = pickle.loads(pickle.dumps(r))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 3. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 1562

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
r = pickle.loads(pickle.dumps(p))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 4. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 1578

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
r = pickle.loads(pickle.dumps(p))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 5. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 1593

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
r = pickle.loads(pickle.dumps(p))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 6. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 1623

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
s = pickle.loads(pickle.dumps(s))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 7. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_requests.py` line 3093

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
deserialized_error = pickle.loads(pickle.dumps(json_decode_error))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 8. [HIGH] Server-Side Request Forgery

**CWE-918** | `tests/test_requests.py` line 957

HTTP request URL built from user input. Attacker reaches internal services.

```
requests.get(httpbin(url), params=params)
```

**Fix:** Whitelist allowed domains. Block requests to internal IP ranges (RFC 1918).
---

### 9. [HIGH] Server-Side Request Forgery

**CWE-918** | `tests/test_requests.py` line 1069

HTTP request URL built from user input. Attacker reaches internal services.

```
r = requests.get(httpbin("get"), params={"test": ["foo", "baz"]})
```

**Fix:** Whitelist allowed domains. Block requests to internal IP ranges (RFC 1918).
---

### 10. [HIGH] Server-Side Request Forgery

**CWE-918** | `tests/test_requests.py` line 1643

HTTP request URL built from user input. Attacker reaches internal services.

```
r = requests.get(httpbin("redirect-to"), params={"url": url})
```

**Fix:** Whitelist allowed domains. Block requests to internal IP ranges (RFC 1918).
---

### 11. [HIGH] Server-Side Request Forgery

**CWE-918** | `tests/test_requests.py` line 2822

HTTP request URL built from user input. Attacker reaches internal services.

```
requests.get(httpbin("redirect-to"), params={"url": url})
```

**Fix:** Whitelist allowed domains. Block requests to internal IP ranges (RFC 1918).
---
