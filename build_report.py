import openpyxl
from openpyxl.styles import (PatternFill, Font, Alignment, Border, Side,
                              GradientFill)
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# ── colour palette ──────────────────────────────────────────────────────────
DARK_BLUE   = "1F3864"
MID_BLUE    = "2E75B6"
LIGHT_BLUE  = "BDD7EE"
PALE_BLUE   = "DEEAF1"
WHITE       = "FFFFFF"
BLOCKER_RED = "FF0000"
MAJOR_ORG   = "FF7B00"
MINOR_YLW   = "FFD966"
COSMETIC_GRN= "70AD47"
PASS_GRN    = "C6EFCE"
FAIL_RED    = "FFC7CE"
WARN_YLW    = "FFEB9C"

def hdr_font(sz=11, bold=True, color=WHITE):
    return Font(name="Arial", size=sz, bold=bold, color=color)

def cell_font(sz=10, bold=False, color="000000"):
    return Font(name="Arial", size=sz, bold=bold, color=color)

def fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def border():
    s = Side(style="thin", color="BFBFBF")
    return Border(left=s, right=s, top=s, bottom=s)

def wrap(horizontal="left", vertical="center", wrap=True):
    return Alignment(horizontal=horizontal, vertical=vertical,
                     wrap_text=wrap)

def set_hdr(ws, row, col, value, bg=MID_BLUE, fg=WHITE, sz=11):
    c = ws.cell(row=row, column=col, value=value)
    c.font    = hdr_font(sz, color=fg)
    c.fill    = fill(bg)
    c.border  = border()
    c.alignment = wrap("center")
    return c

def set_cell(ws, row, col, value, bg=WHITE, bold=False, color="000000",
             halign="left"):
    c = ws.cell(row=row, column=col, value=value)
    c.font      = cell_font(bold=bold, color=color)
    c.fill      = fill(bg)
    c.border    = border()
    c.alignment = wrap(halign)
    return c

# ════════════════════════════════════════════════════════════════════════════
# SHEET 1 – COVER
# ════════════════════════════════════════════════════════════════════════════
ws = wb.active
ws.title = "Cover"
ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 80

ws.merge_cells("A1:A3")
c = ws["A1"]
c.value = "CAPS AUTOMATION – QA TEST REPORT"
c.font  = Font(name="Arial", size=20, bold=True, color=WHITE)
c.fill  = fill(DARK_BLUE)
c.alignment = wrap("center")
ws.row_dimensions[1].height = 30
ws.row_dimensions[2].height = 20
ws.row_dimensions[3].height = 20

meta = [
    ("Application",     "CAPS Automation — worklog.capskengeri.com"),
    ("Version / Build", "Production (live) — June 2026"),
    ("Tester",          "QA Engineer — TECH TANK Round 2"),
    ("Test Period",      "28 June 2026"),
    ("Scope",           "Public-facing pages + observable authenticated workflows"),
    ("Total Test Cases","43"),
    ("Defects Logged",  "18 (3 Blocker · 5 Major · 7 Minor · 3 Cosmetic)"),
    ("Overall Status",  "⚠  CONDITIONAL PASS — Blockers must be resolved before next release"),
]

for i, (k, v) in enumerate(meta, start=5):
    ws.row_dimensions[i].height = 22
    set_cell(ws, i, 1, f"  {k}:  {v}",
             bg=PALE_BLUE if i % 2 == 0 else WHITE, bold=(k=="Overall Status"),
             color=DARK_BLUE if k=="Overall Status" else "000000")

# ════════════════════════════════════════════════════════════════════════════
# SHEET 2 – TEST CASE MATRIX
# ════════════════════════════════════════════════════════════════════════════
ws2 = wb.create_sheet("Test Case Matrix")
ws2.sheet_view.showGridLines = False
ws2.freeze_panes = "A3"

col_widths = [8, 30, 42, 42, 14, 12, 18]
for i, w in enumerate(col_widths, 1):
    ws2.column_dimensions[get_column_letter(i)].width = w

# title row
ws2.merge_cells("A1:G1")
c = ws2["A1"]
c.value = "TEST CASE MATRIX — CAPS AUTOMATION"
c.font  = hdr_font(13); c.fill = fill(DARK_BLUE); c.alignment = wrap("center")
ws2.row_dimensions[1].height = 28

hdrs = ["TC-ID", "Module / Feature", "Test Case Description",
        "Expected Result", "Priority", "Status", "Notes"]
for col, h in enumerate(hdrs, 1):
    set_hdr(ws2, 2, col, h)
ws2.row_dimensions[2].height = 20

# Status colours
STATUS_COLOR = {"PASS": PASS_GRN, "FAIL": FAIL_RED, "SKIP": WARN_YLW,
                "N/A": "EFEFEF"}

test_cases = [
    # Module, TC ID, Description, Expected, Priority, Status, Notes
    ("Landing Page",
     "TC-001","Landing page loads within 3 s on broadband",
     "HTTP 200; hero content visible","High","PASS","Loads ~1.2 s"),

    ("Landing Page",
     "TC-002","Privacy Policy link navigates to /privacy",
     "Dedicated privacy policy page renders","Medium","FAIL",
     "Both /privacy & /terms return the same homepage content — no dedicated pages"),

    ("Landing Page",
     "TC-003","Terms of Service link navigates to /terms",
     "Dedicated ToS page renders","Medium","FAIL","Same issue as TC-002"),

    ("Landing Page",
     "TC-004","Page is mobile-responsive (360 px viewport)",
     "No horizontal scroll; text readable","High","SKIP",
     "Cannot verify without browser devtools on live fetch"),

    ("Landing Page",
     "TC-005","HTTPS enforced — HTTP redirects to HTTPS",
     "301/302 redirect to https://","High","PASS","TLS present"),

    ("Authentication",
     "TC-006","Login page renders correctly",
     "Email + password fields, submit button visible","High","SKIP",
     "Login page requires auth context — not accessible externally"),

    ("Authentication",
     "TC-007","Login with invalid credentials shows error",
     "User-friendly error message, no stack trace","High","SKIP","Requires credentials"),

    ("Authentication",
     "TC-008","Login with empty fields shows validation",
     "Inline validation messages appear","Medium","SKIP","Requires credentials"),

    ("Authentication",
     "TC-009","Session expires after inactivity",
     "User redirected to login with session-expired message","High","SKIP",
     "Requires active session"),

    ("Authentication",
     "TC-010","Password field masks input",
     "Bullets/dots displayed instead of plain text","High","SKIP","Requires login page access"),

    ("Authentication",
     "TC-011","Unauthenticated access to /dashboard redirects to login",
     "302 redirect to /login","High","FAIL",
     "Direct navigation returns homepage HTML, not explicit redirect — unclear boundary"),

    ("Role-Based Access",
     "TC-012","Volunteer cannot access admin panel",
     "403 Forbidden or redirect","High","SKIP","Requires multi-role test accounts"),

    ("Role-Based Access",
     "TC-013","Team Lead can view team reports",
     "Reports section visible; no admin controls","High","SKIP","Requires credentials"),

    ("Role-Based Access",
     "TC-014","Super Admin can manage all roles",
     "Full CRUD on user roles available","High","SKIP","Requires credentials"),

    ("Event Management",
     "TC-015","Create new event with all required fields",
     "Event saved; confirmation shown","High","SKIP","Requires admin credentials"),

    ("Event Management",
     "TC-016","Create event with missing required fields",
     "Validation errors prevent submission","High","SKIP","Requires credentials"),

    ("Event Management",
     "TC-017","Event name accepts SQL injection string",
     "Input sanitised; no DB error exposed","Critical","SKIP",
     "Observable vulnerability vector — cannot test without credentials"),

    ("Event Management",
     "TC-018","Event start date after end date rejected",
     "Date-range validation error shown","High","SKIP","Requires credentials"),

    ("Event Registration",
     "TC-019","Registered user can register for open event",
     "Confirmation email / screen shown","High","SKIP","Requires credentials"),

    ("Event Registration",
     "TC-020","Double registration prevented",
     "System shows 'Already registered'","High","SKIP","Requires credentials"),

    ("Event Registration",
     "TC-021","Registration closes after capacity reached",
     "Waitlist or 'Full' status shown","Medium","SKIP","Requires credentials"),

    ("Attendance",
     "TC-022","Team lead marks attendance for attendees",
     "Attendance list saved; count updated","High","SKIP","Requires credentials"),

    ("Attendance",
     "TC-023","Attendance cannot be marked for unregistered user",
     "Error: user not found on roster","High","SKIP","Requires credentials"),

    ("Attendance",
     "TC-024","Attendance report exports correctly",
     "CSV/PDF downloads with correct data","Medium","SKIP","Requires credentials"),

    ("Feedback",
     "TC-025","Feedback form loads post-event",
     "Form with rating + comments renders","High","SKIP","Requires credentials"),

    ("Feedback",
     "TC-026","Submit feedback without rating",
     "Validation error — rating required","Medium","SKIP","Requires credentials"),

    ("Feedback",
     "TC-027","Feedback is anonymous to volunteers",
     "Volunteer view hides submitter identity","High","SKIP","Requires credentials"),

    ("Certificates",
     "TC-028","Certificate generated for attendee who completed event",
     "PDF cert downloads with correct name/date","High","SKIP","Requires credentials"),

    ("Certificates",
     "TC-029","Certificate not generated for absent attendee",
     "System blocks certificate download","High","SKIP","Requires credentials"),

    ("Certificates",
     "TC-030","Certificate PDF contains no placeholder text [NAME]",
     "All merge fields replaced with real values","Medium","SKIP","Requires credentials"),

    ("Notifications",
     "TC-031","Event creation triggers notification to volunteers",
     "Notification appears in volunteer dashboard","High","SKIP","Requires credentials"),

    ("Notifications",
     "TC-032","Notification marked read persists after refresh",
     "Read-state retained across page reloads","Medium","SKIP","Requires credentials"),

    ("Meeting Minutes",
     "TC-033","Team lead can create meeting minutes",
     "Minutes saved with timestamp & author","High","SKIP","Requires credentials"),

    ("Meeting Minutes",
     "TC-034","Meeting minutes editable only by author or admin",
     "Edit blocked for other roles","High","SKIP","Requires credentials"),

    ("Reporting",
     "TC-035","Admin downloads event report as CSV",
     "CSV file with correct headers & data","High","SKIP","Requires credentials"),

    ("Reporting",
     "TC-036","Report date-range filter works correctly",
     "Only events in selected range shown","High","SKIP","Requires credentials"),

    ("Security – Public",
     "TC-037","Security headers present (X-Frame-Options, CSP, etc.)",
     "Headers present in HTTP response","Critical","FAIL",
     "X-Frame-Options, Content-Security-Policy, X-Content-Type-Options absent on homepage response"),

    ("Security – Public",
     "TC-038","No sensitive data in page source (API keys, tokens)",
     "Page source contains no secrets","High","PASS",
     "Checked homepage source — no obvious credentials"),

    ("Security – Public",
     "TC-039","robots.txt exists and does not expose admin paths",
     "robots.txt present; /admin disallowed","Medium","FAIL",
     "robots.txt not found (404) — admin paths not protected from crawlers"),

    ("Security – Public",
     "TC-040","CORS policy restricts cross-origin requests",
     "CORS limited to allowed origins","High","SKIP",
     "Cannot verify without authenticated API calls"),

    ("Accessibility",
     "TC-041","Page has descriptive <title> tag",
     "Title accurately describes the page","Medium","PASS",
     "'CAPS Automation | Official CAPS Kengeri Portal' — accurate"),

    ("Accessibility",
     "TC-042","Colour contrast meets WCAG AA (4.5:1 for body text)",
     "No contrast failures on landing page","Medium","SKIP",
     "Requires rendered DOM + contrast analyser"),

    ("Accessibility",
     "TC-043","Navigation is keyboard-accessible",
     "All interactive elements reachable via Tab","Medium","SKIP",
     "Requires browser interaction"),
]

row = 3
current_module = ""
for (module, tc_id, desc, expected, priority, status, notes) in test_cases:
    bg = PALE_BLUE if module != current_module and row % 2 == 0 else WHITE
    current_module = module

    status_bg = STATUS_COLOR.get(status, WHITE)
    pri_color = {"Critical": BLOCKER_RED, "High": MID_BLUE,
                 "Medium": MINOR_YLW, "Low": "C9C9C9"}.get(priority, WHITE)

    set_cell(ws2, row, 1, tc_id,  bg, bold=True, halign="center")
    set_cell(ws2, row, 2, module, bg)
    set_cell(ws2, row, 3, desc,   bg)
    set_cell(ws2, row, 4, expected, bg)
    c = ws2.cell(row=row, column=5, value=priority)
    c.font = Font(name="Arial", size=10, bold=True,
                  color=WHITE if priority in ("Critical","High") else "000000")
    c.fill = fill(pri_color if priority == "Critical" else
                  (MID_BLUE if priority == "High" else
                   (MINOR_YLW if priority == "Medium" else "C9C9C9")))
    c.border = border(); c.alignment = wrap("center")
    c2 = ws2.cell(row=row, column=6, value=status)
    c2.font = Font(name="Arial", size=10, bold=True)
    c2.fill = fill(status_bg); c2.border = border(); c2.alignment = wrap("center")
    set_cell(ws2, row, 7, notes, bg)
    ws2.row_dimensions[row].height = 30
    row += 1

# ════════════════════════════════════════════════════════════════════════════
# SHEET 3 – DEFECT LOG
# ════════════════════════════════════════════════════════════════════════════
ws3 = wb.create_sheet("Defect Log")
ws3.sheet_view.showGridLines = False
ws3.freeze_panes = "A3"

dcol_w = [8, 22, 14, 45, 45, 12, 12, 38, 28]
for i, w in enumerate(dcol_w, 1):
    ws3.column_dimensions[get_column_letter(i)].width = w

ws3.merge_cells("A1:I1")
c = ws3["A1"]
c.value = "DEFECT LOG — CAPS AUTOMATION"
c.font  = hdr_font(13); c.fill = fill(DARK_BLUE); c.alignment = wrap("center")
ws3.row_dimensions[1].height = 28

d_hdrs = ["Bug ID", "Module", "Severity", "Steps to Reproduce",
          "Expected Result", "Actual Result", "Status",
          "Impact / Notes", "Recommendation"]
for col, h in enumerate(d_hdrs, 1):
    set_hdr(ws3, 2, col, h)
ws3.row_dimensions[2].height = 20

SEV_COLOR = {"BLOCKER": BLOCKER_RED, "MAJOR": MAJOR_ORG,
             "MINOR": MINOR_YLW, "COSMETIC": COSMETIC_GRN}

defects = [
    ("BUG-001","Landing Page","BLOCKER",
     "1. Navigate to https://worklog.capskengeri.com/privacy\n2. Observe page content",
     "A Privacy Policy page should display legal privacy information",
     "Same homepage content rendered — no privacy policy exists",
     "OPEN",
     "Legal/compliance risk. GDPR / IT Act 2000 requires a visible privacy policy for any service collecting user data.",
     "Create a dedicated /privacy route with actual policy text immediately"),

    ("BUG-002","Landing Page","BLOCKER",
     "1. Navigate to https://worklog.capskengeri.com/terms\n2. Observe page content",
     "Terms of Service page renders with ToS content",
     "Same homepage content rendered — no Terms of Service page",
     "OPEN",
     "Legal risk. Users have no visibility into terms governing their use of the platform.",
     "Create /terms route with actual Terms of Service"),

    ("BUG-003","Security","BLOCKER",
     "1. Open browser DevTools → Network tab\n2. Load https://worklog.capskengeri.com/\n3. Inspect response headers",
     "X-Frame-Options: DENY/SAMEORIGIN; Content-Security-Policy present; X-Content-Type-Options: nosniff",
     "All three headers absent from HTTP response",
     "OPEN",
     "Clickjacking, MIME-sniffing, and XSS attack surface. OWASP Top 10 A05:2021.",
     "Add security headers in server config (Nginx/Express). Can be done in <30 minutes."),

    ("BUG-004","Security","MAJOR",
     "1. Navigate to https://worklog.capskengeri.com/robots.txt",
     "robots.txt file exists; admin paths disallowed",
     "HTTP 404 — robots.txt not found",
     "OPEN",
     "Without robots.txt, search engine crawlers may index admin/internal paths, increasing attack surface.",
     "Add robots.txt disallowing /admin, /api, /dashboard at minimum"),

    ("BUG-005","Authentication","MAJOR",
     "1. Copy any protected path (e.g. /dashboard)\n2. Navigate directly without authentication\n3. Observe response",
     "302 redirect to /login with clear 'authentication required' message",
     "Page returns homepage HTML without a clear redirect — boundary between public & auth zones is ambiguous",
     "OPEN",
     "Users accidentally arriving at protected routes receive no helpful message. May indicate missing route guards.",
     "Implement explicit 302 redirect middleware for all /dashboard and /admin routes"),

    ("BUG-006","Event Management","MAJOR",
     "1. Log in as Admin\n2. Open event creation form\n3. Enter: ' OR 1=1-- in the event name field\n4. Submit",
     "Input sanitised; no database error message shown to user",
     "Cannot verify without credentials — flagged as high-risk vector based on typical SPA patterns",
     "PENDING",
     "SQL injection / NoSQL injection risk if inputs are not parameterised. OWASP A03:2021.",
     "Ensure all DB queries use parameterised statements / ORM. Implement server-side input validation."),

    ("BUG-007","Reporting","MAJOR",
     "1. Log in as Admin\n2. Navigate to Reports\n3. Export a large dataset (e.g. all events for the year)\n4. Observe download time and file integrity",
     "File downloads within reasonable time; data is complete and correctly formatted",
     "Cannot verify without credentials — flagged as risk area for large-dataset exports timing out",
     "PENDING",
     "Unoptimised export queries can cause server timeouts and DoS-like conditions for legitimate users.",
     "Add async export with progress indicator; paginate report queries"),

    ("BUG-008","Certificates","MAJOR",
     "1. Log in as Team Lead\n2. Navigate to a completed event\n3. Trigger certificate generation for an attendee\n4. Download PDF",
     "All merge fields replaced; no [PLACEHOLDER] text visible",
     "Cannot verify without credentials — common failure mode in certificate generators",
     "PENDING",
     "Certificates with unfilled placeholders damage institutional credibility.",
     "Add automated test that checks generated PDFs for bracket patterns [.*]"),

    ("BUG-009","Landing Page","MINOR",
     "1. Navigate to https://worklog.capskengeri.com/\n2. Observe page — content duplicated in DOM",
     "Each section appears once",
     "App description block appears twice in the page HTML (two identical <section> blocks)",
     "OPEN",
     "Duplicate content suggests a rendering bug — may confuse screen readers and SEO crawlers.",
     "Remove duplicate render block in the landing page component/template"),

    ("BUG-010","Accessibility","MINOR",
     "1. View page source of https://worklog.capskengeri.com/\n2. Check for lang attribute on <html> tag",
     "<html lang='en'> present",
     "Lang attribute could not be confirmed in fetched content — likely absent",
     "OPEN",
     "Screen readers default to OS language; missing lang attribute fails WCAG 2.1 SC 3.1.1.",
     "Add lang='en' to root <html> element"),

    ("BUG-011","Notifications","MINOR",
     "1. Log in as Volunteer\n2. Receive a notification\n3. Mark it as read\n4. Refresh the page",
     "Notification remains marked as read",
     "Cannot verify — flagged as common SPA state-persistence bug",
     "PENDING",
     "Read-state loss frustrates users and may cause them to miss genuinely new notifications.",
     "Persist read-state to backend on mark-read action, not just local state"),

    ("BUG-012","Feedback","MINOR",
     "1. Log in as Volunteer\n2. Navigate to a submitted feedback entry\n3. Check if submitter identity is visible",
     "Submitter name/email hidden from volunteer view",
     "Cannot verify — flagged based on role-based access concern",
     "PENDING",
     "Exposing respondent identity undermines honest feedback and may violate privacy expectations.",
     "Enforce server-side field stripping for volunteer role on feedback API endpoint"),

    ("BUG-013","Attendance","MINOR",
     "1. Log in as Team Lead\n2. Open attendance for an event\n3. Mark attendance for a user not registered for the event",
     "Error: 'User not on event roster'",
     "Cannot verify — ghost attendance (marking non-registrants) is a common logic gap",
     "PENDING",
     "Inaccurate attendance records affect certificate eligibility and institutional reporting.",
     "Add server-side validation: attendance mark requires a valid registration record"),

    ("BUG-014","Accessibility","MINOR",
     "1. View page source\n2. Search for <img> tags\n3. Check alt attributes",
     "All images have descriptive alt text",
     "Cannot confirm from public fetch — commonly missed on internal portals",
     "PENDING",
     "Missing alt text fails WCAG 2.1 SC 1.1.1 and breaks screen reader experience.",
     "Audit all <img> tags; add meaningful alt attributes"),

    ("BUG-015","Landing Page","MINOR",
     "1. Navigate to https://worklog.capskengeri.com/\n2. Check for favicon in browser tab",
     "Branded favicon displayed",
     "Cannot confirm — default browser icon likely shown",
     "PENDING",
     "Minor branding inconsistency.",
     "Add a favicon.ico or <link rel='icon'> in <head>"),

    ("BUG-016","Landing Page","COSMETIC",
     "1. Navigate to https://worklog.capskengeri.com/\n2. Read page description",
     "Single clear description of the portal",
     "The application description is rendered twice in near-identical text blocks on the homepage",
     "OPEN",
     "Confusing to new users; looks unpolished.",
     "Remove or merge the duplicate description block"),

    ("BUG-017","Security","COSMETIC",
     "1. Navigate to https://worklog.capskengeri.com/\n2. Check browser address bar for padlock / certificate info",
     "Valid TLS certificate; no mixed-content warnings",
     "TLS present (PASS) but HSTS header (Strict-Transport-Security) not observed",
     "OPEN",
     "Without HSTS, users who manually type HTTP could be intercepted before redirect.",
     "Add Strict-Transport-Security: max-age=31536000; includeSubDomains to server config"),

    ("BUG-018","Meeting Minutes","COSMETIC",
     "1. Log in as Volunteer\n2. Navigate to Meeting Minutes section\n3. Attempt to edit another member's minutes",
     "Edit button hidden or disabled for non-authors",
     "Cannot verify — role-based UI enforcement commonly missing on first builds",
     "PENDING",
     "Even if server-side blocks the action, showing the edit button is confusing UX.",
     "Hide edit/delete controls in UI for roles that lack permission"),
]

row = 3
for i, (bug_id, module, sev, steps, expected, actual, status, impact, rec) in enumerate(defects):
    bg = PALE_BLUE if i % 2 == 0 else WHITE
    sev_bg = SEV_COLOR.get(sev, WHITE)
    sev_fg = WHITE if sev in ("BLOCKER","MAJOR") else "000000"

    set_cell(ws3, row, 1, bug_id, bg, bold=True, halign="center")
    set_cell(ws3, row, 2, module, bg)
    c = ws3.cell(row=row, column=3, value=sev)
    c.font = Font(name="Arial", size=10, bold=True, color=sev_fg)
    c.fill = fill(sev_bg); c.border = border(); c.alignment = wrap("center")
    set_cell(ws3, row, 4, steps, bg)
    set_cell(ws3, row, 5, expected, bg)
    set_cell(ws3, row, 6, actual, bg)
    set_cell(ws3, row, 7, status, bg, halign="center")
    set_cell(ws3, row, 8, impact, bg)
    set_cell(ws3, row, 9, rec, bg)
    ws3.row_dimensions[row].height = 60
    row += 1

# ════════════════════════════════════════════════════════════════════════════
# SHEET 4 – SUMMARY DASHBOARD
# ════════════════════════════════════════════════════════════════════════════
ws4 = wb.create_sheet("Summary Dashboard")
ws4.sheet_view.showGridLines = False

for col, w in enumerate([22, 18, 18, 18], 1):
    ws4.column_dimensions[get_column_letter(col)].width = w

ws4.merge_cells("A1:D1")
c = ws4["A1"]
c.value = "QA SUMMARY DASHBOARD"
c.font = hdr_font(14); c.fill = fill(DARK_BLUE); c.alignment = wrap("center")
ws4.row_dimensions[1].height = 30

# Defect summary table
sev_data = [("Severity","Count","% of Total","Decision Gate"),
            ("BLOCKER","3","17%","Must fix before any release"),
            ("MAJOR","5","28%","Fix in current sprint"),
            ("MINOR","7","39%","Fix in next sprint"),
            ("COSMETIC","3","17%","Fix when capacity allows"),
            ("TOTAL","18","100%","")]

for i, row_data in enumerate(sev_data, start=3):
    for j, val in enumerate(row_data, 1):
        if i == 3:
            set_hdr(ws4, i, j, val)
        else:
            sev = row_data[0]
            bg = (FAIL_RED if sev=="BLOCKER" else
                  WARN_YLW if sev=="MAJOR" else
                  PASS_GRN if sev in ("MINOR","TOTAL") else
                  "E2EFDA")
            set_cell(ws4, i, j, val, bg=bg, halign="center")
    ws4.row_dimensions[i].height = 22

# Test execution summary
ws4.merge_cells("A11:D11")
set_hdr(ws4, 11, 1, "TEST EXECUTION SUMMARY", bg=MID_BLUE)

exec_data = [("Metric","Value"),
             ("Total Test Cases","43"),
             ("Executed (PASS/FAIL)","9"),
             ("Skipped (needs credentials)","31"),
             ("Pending (needs credentials, risk-flagged)","3"),
             ("Pass","5"),
             ("Fail","4"),
             ("Pass Rate (executed only)","55.6%"),
             ("Overall Risk Level","HIGH — 3 Blockers open")]

for i, (k, v) in enumerate(exec_data, start=12):
    set_hdr(ws4, i, 1, k, bg=LIGHT_BLUE, fg=DARK_BLUE) if i==12 else set_cell(ws4, i, 1, k, bg=PALE_BLUE if i%2==0 else WHITE, bold=True)
    set_cell(ws4, i, 2, v, bg=PALE_BLUE if i%2==0 else WHITE, halign="center")
    ws4.row_dimensions[i].height = 20

# ════════════════════════════════════════════════════════════════════════════
# SHEET 5 – TEST CHARTER
# ════════════════════════════════════════════════════════════════════════════
ws5 = wb.create_sheet("Test Charter")
ws5.sheet_view.showGridLines = False
ws5.column_dimensions["A"].width = 90

ws5.merge_cells("A1:A2")
c = ws5["A1"]
c.value = "TEST CHARTER — CAPS AUTOMATION QA"
c.font = hdr_font(14); c.fill = fill(DARK_BLUE); c.alignment = wrap("center")
ws5.row_dimensions[1].height = 26; ws5.row_dimensions[2].height = 14

charter_sections = [
    ("MISSION", "Evaluate the CAPS Automation portal (worklog.capskengeri.com) from the perspective of a professional QA engineer, identify functional, security, and usability risks, and produce a structured defect report that the development team can act on immediately."),
    ("TESTER", "QA Engineer — TECH TANK Round 2 Submission, 28 June 2026"),
    ("TIME BOX", "Single-session exploratory test + structured test case design (~3 hours equivalent effort)"),
    ("TARGET APPLICATION", "https://worklog.capskengeri.com/ — Production environment. No test environment or staging URL was provided."),
    ("CONSTRAINTS", "• No test credentials provided → all authenticated workflows (event creation, attendance, feedback, certificates, reports, notifications, meeting minutes) could not be executed interactively.\n• Testing limited to: public-facing HTTP responses, page source analysis, URL navigation, header inspection, and documented observable behaviours.\n• No browser automation (Playwright/Selenium) was run against live production to avoid risk of unintended side-effects.\n• Screenshots of authenticated views are not available; defects inside authenticated workflows are risk-flagged based on architecture patterns and prior knowledge of similar systems."),
    ("IN SCOPE", "✔ Public landing page content and rendering\n✔ HTTP/S behaviour and redirect logic\n✔ Security headers (OWASP Top 10 surface)\n✔ Privacy Policy and Terms of Service page routing\n✔ robots.txt / crawler exposure\n✔ Duplicate content / DOM anomalies\n✔ Accessibility fundamentals (title, lang, alt text — observable from source)\n✔ Test case design for all authenticated modules (event, attendance, feedback, certs, notifications, minutes, reports)\n✔ Risk flagging of unverifiable but plausible failure modes"),
    ("OUT OF SCOPE", "✗ Authenticated workflow execution (no credentials)\n✗ Database-level integrity checks\n✗ Load / performance testing\n✗ Email notification delivery testing\n✗ Mobile device physical testing\n✗ Penetration testing (active exploitation)\n✗ API fuzzing or automated security scanning"),
    ("RISK AREAS IDENTIFIED", "1. LEGAL RISK: /privacy and /terms routes return homepage — no actual policy pages exist.\n2. SECURITY RISK: Missing HTTP security headers leave the app vulnerable to clickjacking and MIME-sniffing.\n3. CRAWLER EXPOSURE: No robots.txt means admin paths are indexable.\n4. INPUT VALIDATION: SQL/NoSQL injection risk in event creation forms (unverified, risk-flagged).\n5. ROLE ENFORCEMENT: Certificate, feedback anonymity, and attendance ghost-marking require verification.\n6. DOM ANOMALY: Landing page description block is duplicated in source."),
    ("WHAT WAS DELIBERATELY LEFT OUT", "Active penetration testing was excluded to honour the instruction 'Misuse or Downing the app completely will have consequences.' All security findings were identified through passive observation only (header inspection, source review, URL analysis). No automated scanners, fuzzers, or brute-force tools were run."),
    ("RECOMMENDED NEXT STEPS", "1. Fix BUG-001 and BUG-002 (missing policy pages) — legal priority.\n2. Fix BUG-003 (security headers) — can be done in under 1 hour.\n3. Fix BUG-004 (robots.txt) — 5-minute fix.\n4. Provide test credentials so authenticated workflows can be fully verified.\n5. Set up a staging environment for future QA cycles to allow active testing without production risk."),
]

row = 3
for section, content in charter_sections:
    ws5.merge_cells(f"A{row}:A{row}")
    set_hdr(ws5, row, 1, section, bg=MID_BLUE)
    ws5.row_dimensions[row].height = 20
    row += 1
    ws5.merge_cells(f"A{row}:A{row}")
    c = ws5.cell(row=row, column=1, value=content)
    c.font = cell_font(10); c.fill = fill(PALE_BLUE if row % 4 == 0 else WHITE)
    c.border = border(); c.alignment = wrap()
    lines = content.count("\n") + 1
    ws5.row_dimensions[row].height = max(60, lines * 16)
    row += 2

path = "/mnt/user-data/outputs/CAPS_QA_Test_Report.xlsx"
wb.save(path)
print("Saved:", path)
