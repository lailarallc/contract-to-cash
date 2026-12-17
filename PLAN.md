# Contract-to-Cash — Current Work Plan

The current arc of work. Updated when the arc changes, not every
session. For session-by-session state, see HANDOFF.md.

---

## Goal

Build a portfolio piece that tells the complete money-leak story for a mid-market specialty food brand ($50.4M invoiced over the 36-month window the tool ships, CY2023–2025) — tracing where revenue evaporates between contract and cash receipt. React SPA (Vite, Cloudflare Pages), static JSON data from the Cinderhaven Data Platform. Audience is CEO/CFO. The specific visual approach and narrative structure emerge from data exploration, not prescribed upfront.

## Why this arc, why now

Second buyer-facing consumer of the Cinderhaven Data Platform. Demonstrates revenue operations fluency to C-suite buyers. Platform dependency resolved — substrate is live. Building in parallel with channel-profitability-analysis (may ship first).

## Business question this arc answers

On that deal we signed in Q1 — what did we actually net, and where did the money leak between systems?

## Constraints

- All Cinderhaven numbers must reconcile with CINDERHAVEN_CANONICAL.md. Shipped 36-month window, CY2023–2025 (owner, 2026-11-17): $50.4M invoiced ($49.9M B2B remittances received + $0.6M DTC orders placed), every part a canon key, 50 SKUs, 6 B2B retailers + DTC in this tool's scope, 14,947 retailer deductions. (The $25M / 90 SKUs / 11 retailers / 3,087 deductions figures here were pre-reseed canon.)
- No Streamlit
- Business story first, claims backed by rigorous analysis
- New synthetic data is acceptable if needed, but must be additive and consistent with existing projects
- Quality over speed, no hard deadline

## Tasks

- [x] Run /clarify to scope the work
- [x] Explore platform data — find the story, identify gaps
- [x] Synthesize DTC payment lifecycle data
- [x] Cross-project reconciliation validation (17 checks pass)
- [x] Define narrative structure and visual approach based on findings
- [x] Build Python export script (summary.json, lifecycle.json, retailers.json)
- [x] Scaffold React SPA (Vite + TypeScript + Recharts + CF Pages)
- [x] Implement anchor waterfall + narrative sections
- [x] Polish, validate, deploy to Cloudflare Pages

## Out of scope for this arc

- Streamlit or server-rendered apps
- DE proof (platform handles that)
- Marketing/LinkedIn content
- Rebuilding platform infrastructure
- Anything that doesn't serve the story

## Definition of done for this arc

- [x] Fully deployed React SPA on Cloudflare Pages
- [x] Complete, compelling money-leak narrative backed by data
- [x] Numbers reconcile with all other Cinderhaven projects
- [x] CFO/CEO can understand the story without technical background

---

## Improvement arc — 2026-12-16 (/improve batch)

**Goal:** Improvement pass: fix the 2026-09-23 audit's critical client-mode bug, the headline rounding and copy faults, dead code, and stale CI text.

**Why this arc, why now:** Scheduled /improve (batch run, no owner interview). Last full pass 2026-05-22; the 2026-09-23 audit-only listed 1 critical, 5 important, 4 nice-to-have, none fixed. Those open items stood in for owner concerns.

**Tasks:**
- [x] Client mode: open receivables (undated, zero received) leave the leakage basis and are disclosed
- [x] Export: headline cents word rounds, not truncates
- [x] Page copy: one name for the residual; no nonexistent "post-audit" category
- [x] Remove dead TEAL_SCALE / pickTealColor
- [x] client-mode.yml: version comment and org-level secret hint
- [x] Code review (ce-code-review, report-only) and its confirmed fixes
- [x] CLAUDE.md stack line; HANDOFF current

**Out of scope (with reason):**
- Lailara brand frame on the SPA: UI work needing the design-system read and 1440/375 checks; deploys on push, so it needs the owner's merge anyway.
- Aging rule for open receivables (when an unpaid invoice counts as written off): a business threshold, owner-class. Logged under Needs you.
- Per-retailer open-receivable columns in client mode: report-shape choice; the aggregate is disclosed.
- README template restructure and "teal palette" wording: cosmetic.
- Divide-by-zero in export_json when combined_invoiced is 0 (pre-existing; DB-only path, not runnable here).

**Definition of done:**
- tests/test_client_mode.py covers open, partial, dated-zero, deducted, credit memo, empty-date, window and CLI cases, all passing.
- scripts/test_export.py pins headline_for rounding and the committed headline.
- Golden SHAs unchanged; drift gate clean; frontend builds.

---

## Arc history

---

## Improvement history

### 2026-05-22 — Improvement pass

- **Trigger:** User-initiated after code review and test addition
- **What was reviewed:** Code quality, tests, dependencies, documentation, git hygiene, security, data reconciliation, workflow files
- **Findings:** 3 critical, 4 important, 3 nice-to-have
- **What was fixed (all 10):**
  1. Closed $1.7M waterfall gap — added Unclassified Shortfall stage
  2. Updated stale README (all numbers matched to current JSON)
  3. Fixed validation script — 29/29 checks pass
  4. Hardened db.py — schema allowlist + require credentials
  5. Aligned DTC chargeback_fee between export and validation
  6. Expanded .gitignore (secrets patterns)
  7. Added security headers (_headers file)
  8. Populated FAILURES.md (3 entries)
  9. Annotated stale HANDOFF numbers with current figures
  10. Added test suites (11 vitest + 7 pytest, all passing)
- **Deferred:** None — all findings addressed
- **Next review:** 2026-06-22

### 2026-09-23 — Audit (health check only)
- **Findings:** 1 critical, 5 important, 4 nice-to-have
- **Top concerns:** Client mode (client_mode.py) counts unpaid invoices (blank payment_date, amount_received 0) as fully leaked, so open receivables inflate leakage and deflate cents-per-dollar in client deliverables. The demo headline generator truncates instead of rounding (int(cents)), and the page copy is inconsistent: it cites a "post-audit" category that does not exist and calls the residual both "payment-timing" and "un-itemized trade spend". The deployed SPA also lacks the Lailara brand frame, and HANDOFF.md is two months and ~25 commits stale.
- **Action taken:** Audit only — no fixes this session
- **Next review:** 2026-12-22

### 2026-12-16 — Improvement pass
- **Trigger:** scheduled review (/improve batch, branch claude/improve-2026-12-16)
- **What was reviewed:** workflow files, client mode, export, frontend copy, tests, CI workflows, git history secrets, code review (ce-code-review report-only)
- **What was fixed:** client-mode open receivables excluded from leakage (then narrowed after review); headline rounding; residual/category copy; dead teal palette; client-mode.yml version and secret hint; CLAUDE.md stack line
- **Deferred:** brand frame on the SPA, open-receivable aging rule (owner), per-retailer open columns, README restructure (see arc Out of scope)
- **Next review:** 2027-01-13
