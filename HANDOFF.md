# Contract-to-Cash — Handoff Log

Session-by-session state. Updated by /log mid-session and /wrap at
session end.

For durable choices, see DECISIONS.md.
For the current work arc, see PLAN.md.
For things that didn't work, see FAILURES.md.

---

## 2026-12-16 — /improve batch pass (branch claude/improve-2026-12-16)

**Where:** worktree `C:/Users/mssha/projects/published/contract-to-cash-improve-2026-12-16`, branch `claude/improve-2026-12-16` from origin/main 54c27e4. Local commits only: not pushed, not merged, not deployed.

**Did:**
- Client mode: open receivables (undated, zero received, no deduction, positive amount) leave the leakage basis and are disclosed; window, CLI line and report follow. TOOL_VERSION 1.1. (2026-09-23 audit critical.)
- Export: headline cents word rounds half up (headline_for).
- Page copy: residual named "unreconciled" throughout; "post-audit claims" replaced with real categories.
- Removed dead TEAL_SCALE / pickTealColor.
- client-mode.yml: version comment and org-level secret hint.
- Code review (ce-code-review, report-only) and its confirmed fixes; CLAUDE.md stack line.

**State:** CI commands green (drift gate, engagement guard, client-mode 18 passed, golden 4 passed); frontend tsc + vite build clean, vitest 4 passed. No golden SHA moved.

**Needs you:**
1. A Postgres password (8-char literal, not a placeholder) sits in public history: scripts/db.py (commit 820a570, 2026-05-22) and scripts/export_json.py (commit a2b1849, 2026-05-19). Not in HEAD. If that password is still in use anywhere, rotate it. History rewrite is your call.
2. Open-receivable aging rule: how old an unpaid invoice gets before client mode treats it as written off (terms + grace days). Default taken: no aging; disclosed.
3. Merge this branch: it changes visible copy, and main deploys on push.
4. Shared checkout `published/contract-to-cash` is on main, 3 commits behind origin/main; left untouched.
5. Re-sync engagement-template's client-mode.yml (same stale v0.2.1 comment and repo-level secret hint).

**Next:** owner review and merge; then the Lailara brand frame on the SPA (deferred UI arc).

---

## 2026-07-24 — /wrap: fix all chart colors to Lailara Design System palette

**Started from:** All arc items complete (v1.0, May 22). Charts using off-palette teal gradients and kelly green.

**Did:**
- Replaced teal gradient with solid Chicago-20 navy (#1f2e7a) on retailer and time-to-cash bar charts
- Replaced teal gradient on waterfall with role-based colors: navy gross, red (#d64045) deductions, navy net
- Removed off-palette kelly green (#2D8E47) from Net Received bar — replaced with navy
- Fixed headline rounding: "Eighty-Two" → "Eighty-Three" (82.9 rounds to 83)
- Updated stale og:meta tags from 86.5¢ to 82.9¢
- All changes deployed and pushed (5 commits)

**State:** All charts on-palette. Build clean. Deployed. TEAL_SCALE and pickTealColor in chartConstants.ts are now dead code (flagged for cleanup).

**Next:** Remove dead TEAL_SCALE/pickTealColor code. Project overdue for /improve (due 2026-06-22). Consider running /improve next session.

---

## 2026-05-22 16:20 — /wrap: code review, tests, /improve, all arc items complete

**Started from:** All 8 units complete, brand kit applied. Site deployed but not code-reviewed, no tests, project health items pending.

**Did:**
- Fixed all 16 `/ce:code-review` findings (shared chartConstants.ts + db.py, replaced kelly green with navy, empty-array guards, ErrorBoundary, print CSS, num_to_word, ZeroDivisionError guards, try/finally, mutable globals, unused imports)
- Deployed, pushed, tagged v1.0
- Added tests (11 vitest + 7 pytest, all passing)
- Ran `/improve` full pass, fixed all 10 findings (closed $1.7M waterfall gap, updated stale README, hardened db.py, aligned chargeback_fee, expanded .gitignore, security headers, populated FAILURES.md, annotated stale HANDOFF numbers)

**State:** All validation passes (29/29 JSON, 11/11 vitest, 7/7 pytest). Site deployed. README current. All PLAN.md tasks and definition-of-done items complete. Next `/improve` due 2026-06-22.

**Next:** Arc is complete. Options: archive arc and start new one, run Tier 3 improvements (CI/CD, scroll-triggered narrative, Lighthouse), or move on to other projects.

---

## 2026-05-22 16:14 — /improve: fix all 10 audit findings, add tests, deploy

**What changed:** Fixed 10 /improve findings: closed $1.7M waterfall hole (added Unclassified Shortfall stage), updated stale README, fixed validation script (29/29 pass), hardened db.py (schema allowlist + require credentials), aligned DTC chargeback_fee between export and validation, expanded .gitignore, added security headers, populated FAILURES.md, annotated stale HANDOFF numbers. Also added test suites (11 vitest + 7 pytest, all passing).

**Why:** /improve audit found the exported JSON didn't reconcile — waterfall stages summed to $462K but gross-net gap was $2.16M. README cited numbers from a prior data export. Security review found latent SQL injection and credential fallback issues.

**State:** All validation passes (29/29 JSON, 11/11 vitest, 7/7 pytest). Site deployed with closed waterfall. README matches current data. Export script will produce correct output on next re-export.

**Next:** Finish /improve Step 7 (log audit in PLAN.md improvement history). Then /wrap.

---

## 2026-05-22 15:45 — Code review, fix all findings, deploy

**Started from:** All 8 units complete, brand kit applied (May 20). Site deployed but not yet code-reviewed. Project health items pending.

**Did:**
- Deployed to Cloudflare Workers, ran dep audit fix, ran `/ce:code-review` (16 findings)
- Fixed all 16: created shared `chartConstants.ts` and `scripts/db.py`, replaced off-palette kelly green with Chicago-20 navy, added empty-array guards, fixed ErrorBoundary section prop, null check in main.tsx, print CSS footer/page counter, `num_to_word` edge cases, ZeroDivisionError guards, try/finally, moved mutable globals inside main(), removed unused imports
- Superseded kelly green decision in DECISIONS.md
- Redeployed with all fixes, pushed to GitHub

**State:** TypeScript compiles clean. Production build succeeds. Site live at cash.lailarallc.com. All 16 review findings resolved. No test suite yet.

**Next:** Add basic tests (project-health.md shows "no" for tests). Consider running `/improve` for broader quality pass.

---

## 2026-05-22 15:38 — Fix all 16 code review findings

**What changed:** Fixed all 16 findings from `/ce:code-review`: extracted shared `chartConstants.ts` and `scripts/db.py`, replaced off-palette kelly green with Chicago-20 navy, added empty-array guards in App.tsx, used ErrorBoundary section prop, replaced non-null assertion in main.tsx, fixed print footer/page counter, fixed `num_to_word` edge cases, added ZeroDivisionError guards and try/finally in export script, moved mutable globals inside `main()` in validation script, removed unused imports.

**Why:** Code review ensemble identified duplication, off-palette colors, crash-on-empty-data paths, leaked cursors, and mutable module-level state. All fixes align code to Lailara Design System (SSOT unchanged).

**State:** TypeScript compiles clean. Production build succeeds. Dev server renders all sections without errors. DECISIONS.md updated (kelly green struck, navy replacement added). Not yet deployed — live site still has pre-review code.

**Next:** Deploy updated site to Cloudflare Pages (`npm run deploy` from frontend/). Then commit and push.

---

## 2026-05-20 16:50 — Lailara Design System brand kit applied

**Started from:** All 8 units complete, audit remediation done (May 17). Site deployed but using ad-hoc hex colors instead of the Lailara Design System's city-named families.

**Did:**
- Aligned all CSS variables to design system spec (canvas, text-primary, text-secondary, gridline, border, navy, red)
- Removed off-spec tokens (--steel-blue, --warm-gray), added missing ones (--ink, --reference, --disabled, --navy-hover, --navy-light)
- Replaced custom teal scale in all 3 chart components with Hong Kong family steps
- Updated all hardcoded chart SVG colors (gridlines, axis text, labels)
- Fixed waterfall label positioning — all labels now consistently above bars
- Created .claude/launch.json for dev server preview
- Verified via preview_inspect: all computed RGB values match spec

**State:** Frontend compiles clean, renders correctly in dev. All colors match Lailara Design System. Not yet deployed — live site still has old colors.

**Next:** Deploy brand kit update to Cloudflare Pages (`npm run deploy` from frontend/). Then address project health: README, tests, /ce:code-review, /improve.

---

## 2026-05-17 — Full audit: 4-phase review and 10 remediation moves

**Started from:** All 8 units complete, deployed, PR #1 merged to main.

**Did:**
- Ran 4-phase audit (baseline, internal review, landscape scan, synthesis)
- Identified 23 findings across 8 dimensions, ranked by leverage
- Executed all 10 Tier 1+2 remediation moves:
  - M1: Fixed stale og:meta tags ("fifty-one cents" → "fifty-nine cents", "$31.8M" → "$15.6M")
  - M2: Rewrote section titles from descriptive to claim-making (FT annotation style)
  - M3: Made all hardcoded prose data-driven (retailer names, day counts, stage count)
  - M4: Checked off completed PLAN.md tasks 5-8
  - M5: Rewrote README with architecture, pipeline, build instructions, tech stack
  - M6: Added aria-labels on all chart containers for screen reader accessibility
  - M7: Added ErrorBoundary component wrapping each chart section
  - M8: Added scripts/requirements.txt for Python dependencies
  - M9: Removed unused deduction_mix from export, types, and JSON (dead payload)
  - M10: Added validate_exported_json.py (32 internal consistency checks, all passing)
- TypeScript compiles clean, preview renders correctly, JSON validation passes 32/32

**State:** All audit moves complete. Full audit document in AUDIT.md.

**Next:**
- Deploy updated site to Cloudflare Pages
- Optional Tier 3 moves: CI/CD, scroll-triggered narrative, Lighthouse audit
- Consider /wrap if session is complete

---

## 2026-05-16 — Polish pass: distributor exclusion, CY2025 scope, color fixes

**Started from:** All 8 units complete, deployed.

**Did:**
- Excluded distributors (KeHE, UNFI) from entire analysis — they're intermediaries, not retail partners
- Scoped all queries to Calendar Year 2025 (was unbounded 18-month window)
- Fixed chart colors to use Lailara teal palette exclusively (removed navy/steel)
- Net Received bar now kelly green (#2D8E47) to distinguish outcome from deduction gradient
- Period label ("Calendar Year 2025") displayed above the fold in brand subtitle
- Fixed retailer spread text bug (min/max instead of array index)
- Redeployed multiple times to Cloudflare Pages
- PR open: https://github.com/MsShawnP/contract-to-cash/pull/1

**State:** Live at https://cash.lailarallc.com. PR has 15 commits on `feat/revenue-lifecycle-portfolio`.

**Current numbers (CY2025, retailers only) — as of this session, superseded by later re-export:**
- $15.6M invoiced, $9.2M net = 59.1 cents per dollar
- 1,593 deductions / $668K total
- 8 retailers, 2,711 B2B orders, 6,800 DTC orders
- 7.0% B2B leakage, 7.1% DTC leakage
- *(Note: data platform updated between sessions; current figures as of 2026-05-22: $17.69M invoiced, $14.49M net (B2B), 82.0¢ combined, 6 retailers + 3 distributors + DTC = 10 channels)*

**Next:**
- Merge PR to main
- Visual review in browser (screenshot tool times out — charts confirmed via inspect + accessibility)
- Optional: custom domain, Lighthouse audit, og:image asset

---

## 2026-05-16 19:47 — Project initialized

**Started from:** New project setup via /new-project.

**Did:** Created repo, set up CLAUDE.md/DECISIONS.md/HANDOFF.md/PLAN.md/
FAILURES.md, configured project structure.

**State:** Foundation in place. Stack TBD. Ready for /clarify.

**Next:** Run /clarify to scope the work and determine stack.

---

## 2026-12-17 19:10

**What changed:** `scripts/db.py` now load secrets from this repo's gitignored `.env` (PR #14).

**Why:** Secrets come from the repo's own `.env`, never from Windows variables (global CLAUDE.md, 2026-12-17). CI and live apps keep their own secrets.

**State:** The cinderhaven-db superuser password was rotated today and this repo's `.env` holds the new one; one script was proven to connect from `.env` alone.

**Next:** Nothing open from this change.

---

## 2026-12-17 23:03

**What changed:** prod_guard re-vendored to the current fleet-ops master (sha256 d0e34af6431a), PR #16.

**Why:** The old copy misread some connection forms, so a target pointing at a production tunnel could pass.

**State:** The copy matches the master byte for byte; CI on main is green. No other file changed.

**Next:** Nothing open from this change.

---

## 2026-12-21 13:22

**What changed:** Build tools updated within their current major versions; read-only workflow tokens.

**Why:** OPEN-ITEMS #75: Dependabot and code-scan alerts.

**State:** npm audit finds 0. The new build matches the old one pixel for pixel at 1440 and 375. 4 tests pass. Nothing visitors see changed.

**Next:** Nothing open from this change.

---

## 2026-12-23 23:06

**What changed:** Voice v3 replaces the Economist style bullet.

**Why:** Shawn approved voice v3 on 2026-12-23; it replaces the Economist voice.

**State:** `CLAUDE.md` only; no code or figure changed.

**Next:** Nothing open from this change.

---
