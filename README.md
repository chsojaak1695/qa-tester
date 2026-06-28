# CAPS Automation — QA Test Report
### TECH TANK Round 2 | QA Tester Task

> **Application under test:** [worklog.capskengeri.com](https://worklog.capskengeri.com)  
> **Tester:** Round 2 Candidate  
> **Test Date:** 28 June 2026  
> **Submission type:** QA Bug Report + Test Charter

---

## 📁 Repository Contents

| File | Description |
|---|---|
| `CAPS_QA_Test_Report.xlsx` | Full structured test report (5 sheets) |
| `TEST_CHARTER.md` | Test charter — scope, constraints, risk areas |
| `AI_DOCUMENTATION.md` | AI tool usage disclosure |
| `DEFECT_SUMMARY.md` | Human-readable defect summary |
| `.env.example` | Environment config template |
| `README.md` | This file |

---

## 📊 Test Report Structure

The Excel report (`CAPS_QA_Test_Report.xlsx`) contains 5 sheets:

1. **Cover** — Metadata, overall status, key metrics  
2. **Test Case Matrix** — 43 test cases across all modules  
3. **Defect Log** — 18 defects with full repro steps, severity, impact, recommendations  
4. **Summary Dashboard** — Defect counts by severity + execution metrics  
5. **Test Charter** — Scope, constraints, risk areas, what was left out  

---

## 🐛 Defect Summary

| Severity | Count | Examples |
|---|---|---|
| 🔴 **BLOCKER** | 3 | Missing Privacy Policy page, Missing Terms of Service, No security headers (CSP, X-Frame-Options) |
| 🟠 **MAJOR** | 5 | Missing robots.txt, Ambiguous auth redirect, SQL injection risk (unverified), Ghost attendance risk, Cert placeholder risk |
| 🟡 **MINOR** | 7 | Duplicate DOM content, Missing lang attribute, Notification state persistence, Feedback anonymity, Attendance validation, Missing alt text, Missing favicon |
| 🟢 **COSMETIC** | 3 | Duplicate landing page text, Missing HSTS header, Role-UI mismatch (edit button visibility) |

---

## ✅ What Was Tested

- Public-facing HTTP/S behaviour and routing  
- Security headers (OWASP Top 10 A05 surface)  
- Privacy Policy and Terms of Service page routing  
- robots.txt / crawler exposure  
- Page source anomalies (duplicate content, missing lang)  
- Accessibility fundamentals observable from source  
- Test case design for ALL authenticated modules (even if not executable without credentials)  

## ❌ What Was Deliberately Left Out

- Active penetration testing / fuzzing (to avoid harming the live production app)  
- Authenticated workflow execution (no test credentials provided)  
- Load / performance testing  
- Email delivery testing  
- Mobile device physical testing  

---

## 🏗 Architecture & Technical Decisions

### Why passive testing only?
The task brief explicitly states: *"Misuse or Downing the app completely will have consequences."* All findings were obtained through:
- HTTP response header inspection
- Page source analysis
- URL navigation testing (no form submissions on production)
- Structured risk flagging based on common patterns in similar RBAC portals

### Why flag unverifiable defects?
Several defects (BUG-006 through BUG-018) are marked **PENDING** because they require authenticated access. They are included as **risk-flagged items** — meaning: these are known failure modes in systems of this type, and the development team should explicitly verify them. Omitting them would produce a false sense of security.

### Test case design approach
Test cases were designed top-down:
1. Map all modules from the task description (event, attendance, feedback, certs, notifications, minutes, reports)
2. For each module: identify happy path, validation path, role-boundary path, and security path
3. Assign priority based on user impact × likelihood

---

## ⚙️ Environment Configuration

See `.env.example` for the environment variables that would be needed for automated test execution.

No sensitive credentials are stored in this repository.

---

## 🤖 AI Documentation

See `AI_DOCUMENTATION.md` for full disclosure of AI tool usage during this task.

---

## 📋 Trade-offs

| Decision | Trade-off |
|---|---|
| Passive-only testing | Cannot confirm authenticated bugs — but avoids production harm |
| Single tester, one session | Deep exploratory coverage sacrificed for breadth across all modules |
| Risk-flagging unverifiable bugs | May include false positives — but safer than false negatives for security issues |
| No automated scanner (OWASP ZAP etc.) | Would have been ideal; omitted to avoid any active scanning of live production |

---

## 🚀 How to Set Up Automated Tests (Future)

If test credentials and a staging environment are provided:

```bash
# 1. Install dependencies
npm install

# 2. Copy and fill in environment variables
cp .env.example .env

# 3. Run Playwright test suite
npx playwright test

# 4. View report
npx playwright show-report
```

> **Note:** No automated tests are run in this submission against the live production system.
