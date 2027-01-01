# JOSS Ready — Colonoscopy Scoring Tool (NOT SUBMITTED)

Prepared 30 Dec 2026 for Pooja Rani Mina review only. Do not submit until she confirms affiliation and AI disclosure.

## Links
- Repo: https://github.com/PRM33/ColonoscopyScoringTool
- Release v0.1.0: https://github.com/PRM33/ColonoscopyScoringTool/releases/tag/v0.1.0
- Pages: https://prm33.github.io/ColonoscopyScoringTool/
- Author: Pooja Rani Mina, ORCID 0000-0003-2471-4967
- Affiliation: [CONFIRM AFFILIATION BEFORE SUBMISSION] — options discussed: exact Vanderbilt line only if legitimately current, or Independent Researcher, Bengaluru, formerly Vanderbilt. She must choose.
- Licence: MIT

## Honest accuracy (in paper/README)
- Human: 85.7% binary held-out (90/10, test n=70), repeated 86.6% ±3.5%, Mayo exact 64.3%
- Mouse: 70.4% leave-one-out n=27, 48.1% leave-one-paper-out — prototype, does not generalise to new lab yet. No 85-90% mouse claim.

## JOSS checklist
- [x] Public repo, OSI licence (MIT), issue tracker (GitHub)
- [x] paper.md + paper.bib in repo pack, summary/need/state of field/design/impact/limitations
- [x] README: need, install/reproduce, example workflow, data licences, limitations
- [x] CITATION.cff v0.1.0, date 2026-12-30, repo/Pages URLs
- [x] Tests: tests/test_scoring.py smoke tests (run pytest)
- [x] CONTRIBUTING.md
- [ ] Confirm affiliation
- [ ] Confirm AI usage disclosure wording in paper.md
- [ ] Unpack individual files in GitHub repo (currently zip + index.html live; paper.md must be in repo with software for JOSS)
- [ ] Zenodo archive release -> add DOI to CITATION.cff/paper.bib (do not invent)
- [ ] Verify Becker 2005 full authors/DOI in paper.bib
- [ ] Ensure reviewer can install/run locally: requirements, demo data, offline HTML in repo
- [ ] Word count 750-1750 check after affiliation/AI text finalised

## Risks for JOSS (honest)
1. Mouse generalisation 48.1% leave-one-paper-out — reviewers may judge mouse section not feature-complete / half-baked.
2. Substantial effort / public history: JOSS expects >=3 months work, feature-complete, packaged, tests/docs; new repo with zip-only history is weak. Six months public history may be expected under current criteria — check live JOSS docs before submitting.
3. Web-based tools: many out of scope unless easily tested locally/modular.
4. AI-generated software: JOSS interim position may flag wholly/largely AI-generated submissions; disclosure required.
5. Live in-browser human scorer accuracy differs from offline CNN benchmark — already disclosed, keep clear.
Recommendation: publish pack/Zenodo now, build mouse dataset + public history, then submit JOSS when mouse validation improves. Or submit knowing desk-reject/revision risk, like ColitisLab discussion.

## Submission steps (when she approves)
1. Push unpacked repo files incl. paper.md/paper.bib/tests/docs to main.
2. Create new release, archive on Zenodo, add DOI.
3. Go to https://joss.theoj.org, sign in with GitHub @PRM33 / ORCID.
4. New submission: repo URL, version, subject, title from paper.md.
5. Check compiled PDF, fix paper.md/bib if bot errors.
6. Respond to pre-review/editor scope check, then reviewer checklist in GitHub issue.
