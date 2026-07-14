# App release checklist

One file for the app's whole quality arc: the accessibility pass in Session 5, v1.0 in Session 6, final checks in Session 7. The reproducibility section applies to tool-paper runs (JOSE/JOSS targets); everything else applies to every genre.

## Scholarly function (every genre)

- [ ] The app does the one job in its thesis sentence (T1): a stranger can {action} in under 60 seconds
- [ ] Every number, table, or pattern the app shows traces to the one pipeline the paper also reads — nothing retyped by hand
- [ ] App and manuscript use identical definitions, labels, units, dates, filters, sample sizes, and version numbers
- [ ] Observed results are visually distinct from simulations, examples, and user-generated scenarios
- [ ] Provenance is visible in the app: corpus/data version, app version, update date

## Accessibility mini-audit (Session 5)

- [ ] Text contrast ≥ 4.5:1 (spot-check with any contrast checker)
- [ ] Everything reachable by keyboard alone; visible focus state
- [ ] Images/canvas have alt text or text equivalents
- [ ] No information carried by color alone
- [ ] Respects `prefers-reduced-motion` if anything animates
- [ ] Works at 200% zoom and on a phone
- [ ] Every figure destined for the paper is legible at print size

## Pre-deploy (every deploy, two minutes)

- [ ] Loads < 2s on hotel wifi · works in Chrome/Firefox/Safari · no console errors
- [ ] Sample data pre-loaded — never an empty first screen
- [ ] Title bar + social preview set · About page linked from every screen

## Reproducibility (tool-paper runs)

- [ ] A fresh clone builds and runs from the README alone — clean folder, no memory of your machine
- [ ] Dependency versions locked or vendored
- [ ] At least one test protects the central calculation or transformation
- [ ] License in place; `CITATION.cff` present; corpus/content licenses named separately from the code license
- [ ] No secrets, private records, or unlicensed corpus files in the repo or anywhere in its history

## Release & preservation (Sessions 6–7)

- [ ] Tag v1.0 → GitHub release → Zenodo DOI minted (Zenodo watches the repo and issues the DOI on release)
- [ ] DOI in the app's About page and in the paper where the app is cited
- [ ] Paper ↔ app links point both ways (About cites the paper; the paper cites the live URL + DOI)
- [ ] The archived release is the exact version the paper cites — a tag, never a moving branch
