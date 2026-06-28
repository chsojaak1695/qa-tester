# Defect Summary — CAPS Automation

> Full details with repro steps are in `CAPS_QA_Test_Report.xlsx` → Defect Log sheet

---

## 🔴 BLOCKERS (3) — Must fix before any release

### BUG-001 · Missing Privacy Policy Page
- **Where:** https://worklog.capskengeri.com/privacy
- **What happens:** Returns the homepage instead of a privacy policy
- **Why it matters:** Legal compliance requirement (GDPR / IT Act 2000)
- **Fix:** Create a dedicated /privacy route with actual policy content

### BUG-002 · Missing Terms of Service Page
- **Where:** https://worklog.capskengeri.com/terms
- **What happens:** Returns the homepage instead of Terms of Service
- **Why it matters:** Users have no visibility into usage terms
- **Fix:** Create a dedicated /terms route with actual ToS content

### BUG-003 · Missing HTTP Security Headers
- **Where:** All pages
- **What happens:** X-Frame-Options, Content-Security-Policy, and X-Content-Type-Options are absent
- **Why it matters:** Opens the app to clickjacking, MIME-sniffing, and XSS attacks (OWASP A05)
- **Fix:** Add headers in Nginx/Express server config (~30 min)

---

## 🟠 MAJOR (5) — Fix in current sprint

### BUG-004 · robots.txt Missing (404)
- Admin and internal paths potentially indexed by search engines

### BUG-005 · Ambiguous Authentication Redirect
- Protected routes return homepage HTML instead of explicit 302 → /login

### BUG-006 · SQL/NoSQL Injection Risk in Event Forms *(unverified — PENDING)*
- Event name and other text inputs may not be parameterised

### BUG-007 · Report Export May Time Out on Large Datasets *(unverified — PENDING)*
- No async export observed; large queries could cause server-side timeouts

### BUG-008 · Certificate Placeholder Text Not Replaced *(unverified — PENDING)*
- Common failure in certificate generators; needs manual verification with credentials

---

## 🟡 MINOR (7) — Fix in next sprint

| ID | Issue |
|---|---|
| BUG-009 | Duplicate description block in homepage DOM |
| BUG-010 | Missing `lang` attribute on `<html>` (WCAG SC 3.1.1) |
| BUG-011 | Notification read-state may not persist across page reloads |
| BUG-012 | Feedback submitter identity may be visible to volunteers |
| BUG-013 | Attendance marking may allow non-registered users |
| BUG-014 | Images likely missing descriptive alt text |
| BUG-015 | No favicon — default browser icon shown |

---

## 🟢 COSMETIC (3) — Fix when capacity allows

| ID | Issue |
|---|---|
| BUG-016 | Duplicate text block on landing page (visual) |
| BUG-017 | Missing HSTS header (Strict-Transport-Security) |
| BUG-018 | Edit/delete UI controls may show for roles without permission |
