# Test Charter — CAPS Automation QA
**Application:** https://worklog.capskengeri.com  
**Date:** 28 June 2026  
**Tester:** TECH TANK Round 2 Candidate

---

## Mission
Evaluate the CAPS Automation portal from the perspective of a professional QA engineer. Identify functional, security, and usability risks observable from the public-facing interface. Produce a structured defect report and test case matrix that the development team can act on immediately.

---

## Constraints
- **No test credentials provided** → authenticated workflows could not be executed interactively
- **Production-only** → no staging environment available; active testing avoided to prevent production harm
- **No browser automation** → Playwright/Selenium not run against live site; passive analysis only
- **Time-boxed** → single exploratory session + structured design (~3 hours equivalent)

---

## In Scope
- ✅ Public landing page content and rendering
- ✅ HTTP/S behaviour, redirects, TLS
- ✅ Security headers (OWASP Top 10 A05 surface)
- ✅ /privacy and /terms page routing
- ✅ robots.txt / crawler exposure
- ✅ Duplicate content / DOM anomalies in page source
- ✅ Accessibility fundamentals (title, lang, alt — observable from source)
- ✅ Test case *design* for all authenticated modules (event, attendance, feedback, certs, notifications, minutes, reports)
- ✅ Risk-flagging of plausible failure modes in authenticated flows

---

## Out of Scope
- ❌ Authenticated workflow execution (no credentials)
- ❌ Database-level integrity checks
- ❌ Load / performance / stress testing
- ❌ Email notification delivery verification
- ❌ Mobile device physical testing
- ❌ Active penetration testing or exploitation
- ❌ API fuzzing or automated security scanning

---

## Risk Areas Identified

| # | Area | Risk Level | Description |
|---|---|---|---|
| 1 | Legal / Compliance | 🔴 HIGH | /privacy and /terms routes return homepage — no actual policy pages exist |
| 2 | Security Headers | 🔴 HIGH | X-Frame-Options, CSP, X-Content-Type-Options absent — clickjacking + XSS surface |
| 3 | Crawler Exposure | 🟠 MEDIUM | No robots.txt — admin paths potentially indexable by search engines |
| 4 | Input Validation | 🟠 MEDIUM | SQL/NoSQL injection risk in event creation forms (unverified, risk-flagged) |
| 5 | Auth Boundary | 🟠 MEDIUM | Protected routes don't clearly redirect to login |
| 6 | Role Enforcement | 🟡 LOW-MED | Certificate, feedback anonymity, attendance ghost-marking need credential-based verification |
| 7 | DOM Anomaly | 🟡 LOW | Landing page description duplicated in source HTML |

---

## What Was Deliberately Left Out
Active penetration testing was excluded to honour the instruction *"Misuse or Downing the app completely will have consequences."* All security findings were identified through **passive observation only** (header inspection, source review, URL analysis). No automated scanners, fuzzers, or brute-force tools were used.

---

## Recommended Next Steps
1. **Immediate:** Fix BUG-001 and BUG-002 (missing /privacy and /terms) — legal priority
2. **Same day:** Fix BUG-003 (security headers) — ~30 min Nginx/Express config change
3. **Same day:** Fix BUG-004 (robots.txt) — ~5 min fix
4. **Next sprint:** Provide QA team with test credentials on a staging environment
5. **Process:** Establish a staging environment so full authenticated testing can be performed before any production release
