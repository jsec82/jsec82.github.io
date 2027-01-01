# Weijden Security — Security Engineering Portfolio
**Live URL:** https://weijdensecurity.nl/  
**Version:** 2027 certification, engineering and case focus (review candidate, 31 December 2026)

## Website
The homepage prioritizes certifications, projects and cases with evidence boundaries. Six focus areas distinguish existing practical dossiers from planned Microsoft 365/AI and Purview specializations. The three planned engineering flagships and two reviewed practical/learning dossiers remain accessible; removed training challenge routes and assets are absent from this release. Historical dated release notes below describe their original releases.

## Modular, reviewable source
- `site-src/pages/`: page-specific HTML templates (each `.tmpl` is the reviewed source of the corresponding public route). Layout and content can be adjusted without altering unrelated pages.
- `assets/dashboard.css`: isolated dashboard design tokens and responsive layout. Existing CSS remains available for legacy pages.
- `assets/dashboard.js`: progressive enhancement for menu, status, work-type, search, focus and roadmap filters. The public HTML content does not require JavaScript to display.
- `content/projects.json`: existing public case register; changes require evidence review and synchronized template edits.
- `content/focus-map.json`: public technology-to-case mapping. Private Academy content is never synchronized automatically.
- `scripts/build.py`: deterministic generator that copies reviewed page sources, assets and canonical metadata to `dist/`, retaining the old About, Skills and Activity URLs.
- `scripts/check_release.py`: prevents committed HTML/assets from drifting from the versioned build outputs.

## Security and data integrity
- CSP restricts resources to the origin. No external runtime libraries, analytics, accounts or contact forms.
- Custom domain, canonical metadata, sitemap, robots and GitHub Pages CNAME are preserved.
- SC-900 and MS-900 were issuer-verified on 15 December 2026. MD-102 exam pass 29 December 2026 is learner-reported; holder verification remains pending. The 2027 sequence is Security+ V8, SC-300, AB-650, then conditional SC-401. SSCP and SC-500 are conditional 2028 goals, outside the 2027 sequence; selective AZ-104 and SC-200 remain practical topics, not claimed credentials. No completion percentage is invented.
- Sanitized project outputs keep user-reported observations and unresolved Intune/ESP limitations explicit.
- Static automated security validation is not a penetration test or substitute for live HTTPS/header checks.


## Hands-on Engineering release and security review — 13 November 2026

- The bilingual [Hands-on Security Engineering project section](./site-src/pages/projects/engineering/index.html.tmpl) was released on 13 November 2026 through PR #4 with three planned flagships, dedicated NL/EN detail pages and homepage/Projects/Roadmap navigation.
- The [security and release assessment](./SECURITY-REVIEW-2026-11-13.md) records verified static controls, added SVG/CSS negative tests, repository bytecode cleanup and unresolved hosting requirements.
- Release PR #4 has been merged and GitHub Pages deployed successfully. The current Pages setup publishes automatically following main updates; a manually dispatched deployment workflow by itself does not prevent that.
- The engineering project pages are live. Passing CI is not a claim of fully verified TLS/headers, accessibility or vulnerability-free operation.

## Technical search visibility (SEO), 13 November 2026

- Improved page-specific Dutch and English titles and descriptions for home, focus, work, roadmap, contact and planned engineering project details. Visible content and evidence statuses are unchanged.
- Added CSP-compatible, public-only `WebSite` microdata on the Dutch root homepage and `ProfilePage`/`Person` microdata on the public contact pages; no inline JavaScript, analytics or tracking added.
- Explicitly permits `OAI-SearchBot` in robots.txt; existing public crawler allowance remains unchanged. This is not a training policy change.
- See [SEO review and follow-up](./SEO-REVIEW-2026-11-13.md). Verify indexing and search visibility with Google Search Console, Bing Webmaster Tools and actual search results. No rankings or AI citations are guaranteed.
- Homepage design alternatives are **not** part of this SEO release; visual changes require separate selection and review.

## Website V3.3 — theme, homepage hierarchy and evidence methodology (13 November 2026)

- Approved template integration: calm homepage structure, counter strip and duplicate bottom progress section removed; three CTF/Case/Lab work categories and four Microsoft focus areas retained.
- Persistent, visitor-controlled **dark/light theme** beside the existing NL/EN switch on all primary portfolio routes, without analytics, external runtime, or inline scripts.
- New NL/EN [Learning and Evidence Methodology](./site-src/pages/methodology/index.html.tmpl) pages: the Academy V2.1 learning cycle, practical evidence criteria, accurate reported-versus-verified-versus-planned statuses and authoritative NIST NICE, NIST CSF 2.0, Microsoft Zero Trust and MITRE ATT&CK references. NICE Components version 2.2.0 is dated April 28, 2026.
- The public portfolio data in `content/`, the user-observed MD-102 evidence limitations, all four existing case records and the three HSE planned flagships were not modified.
- Validation includes the existing content/security/build checks and new bilingual theme/methodology regression tests. Current theme persistence uses browser-local storage; it does not send visitor data.
- Legacy About, Skills and Activity compatibility URLs remain available. The original pre-change `main` commit `d1d1a23282d0a0a70d199ee0b6022204974afae6` remains the rollback baseline. Do not force-push main.
- Publication requires a successful PR validation, deliberate merge approval and post-deployment Pages run verification. GitHub Pages is known to deploy on main updates.

## Local tests
```bash
python scripts/validate.py
python scripts/build.py
python scripts/test_links.py
python scripts/security_audit.py
python scripts/check_release.py
python -m unittest discover -s tests -p 'test_*.py' -v
```
Only publish reviewed content. The GitHub Pages branch source may still auto-deploy on a main push; enforce a manual deployment gate separately in repository settings if required.


## Bilingual V3.1 release (9 November 2026)

- Dutch homepage remains `/`, English at `/en/`. Nine user-facing routes per language with a contextual language switch.
- Canonical and hreflang URL pairs, strict CSP, image metadata preflight and source/build integrity checks must pass before publication.
- Project images reuse existing 1600x900 scalable SVG illustrations, including a dedicated FakeBank cover. This version includes three small, local SVG work-category icons.
- `scripts/build.py` builds from individual, reviewable templates in `site-src/pages/` and keeps the three legacy routes.
- Do not treat planned or user-reported outcomes as independently certified. Publication is manual; no data sync to private GitHub.
- Rollback branch: `rollback/dashboard-v3-before-bilingual-20261109`, reference commit `a4a1964442b0e1f6f815a7fb1fa264b3cd002df3`. To roll back, create a new commit restoring this snapshot instead of force-pushing main.
