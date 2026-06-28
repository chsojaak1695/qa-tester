# AI Documentation — TECH TANK Round 2

## Tools Used
- **Claude (Anthropic)** — claude.ai (Sonnet 4.6)

## How AI Was Used

| Task | AI Involvement | Human Oversight |
|---|---|---|
| Application reconnaissance | Claude fetched https://worklog.capskengeri.com/ and /privacy and /terms URLs and analysed the HTTP responses | Candidate reviewed all findings before including them |
| Test case design | Claude structured the 43 test cases based on the modules described in the task brief | Candidate reviewed for coverage gaps |
| Defect identification | Defects BUG-001 to BUG-009 were identified from observable evidence (HTTP responses, page source). BUG-010 to BUG-018 were risk-flagged by Claude based on common failure patterns in RBAC portals | Candidate approved all defects before inclusion |
| Excel report generation | Claude wrote Python (openpyxl) code to build the multi-sheet report | Candidate reviewed output |
| README and documentation | Claude drafted; candidate reviewed |  |

## What AI Did NOT Do
- AI did not log into the application or attempt any authenticated actions
- AI did not run any automated security scanner against the production app
- AI did not fabricate defects — all findings are grounded in either observed evidence or explicitly marked as PENDING/risk-flagged

## Transparency Note
The test charter, defect reasoning, severity triage, and recommendations represent a combination of AI-assisted analysis and professional QA judgement. All content was reviewed and approved by the candidate before submission.
