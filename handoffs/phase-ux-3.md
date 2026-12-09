# Phase UX-3 handoff — Lab sheets and handouts

Paste everything below the line into a new chat in the "AI Education" Project to start Phase UX-3, a side phase that can run whenever the owner chooses (before, during a pause in, or after Phase 3).

---

We're starting **Phase UX-3** of the AI Education project (repo `k0b41t/ai-edu`): two more document types in the class document style, then converting the course documents that need them. Phase UX-1a (2026-12-08) settled the style for Student Guides, Scenarios and Projects, and Phase UX-2 (2026-12-08) converted every course scenario and project to a student PDF.

**Get oriented first.**

1. Attach and clone, with push access, `k0b41t/ai-edu` and the course repos `k0b41t/apnet-course-repo`, `apsec-course-repo`, `apcsp-course-repo` and `math1-course-repo`, all side by side in one folder (the PDF tool finds images through that layout, and the site build reads the course repos from `../<repo>`).
2. Read `CLAUDE.md`, `SPEC.md` (§ 6 "Phase UX-1a" and "Phase UX-2", § 9 item 7), each course repo's `CLAUDE.md`, and `resources/brand/documents/style-guide.md`, including "Converting an existing document."
3. Look at a converted pair to see the pattern: `apnet-course-repo/units/01-my-connections/projects/scenario-1a-device-recovery-walkthrough.md` and its `s1a-device-recovery-walkthrough-student.md` and `.pdf`.
4. Install the PDF tool's packages once: `pip install reportlab markdown-it-py pillow`. Make a PDF with `python3 ai-edu/resources/brand/documents/tools/md2pdf.py path/to/file.md`.

Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, show a draft before finishing a batch, ask before judgment calls, keep updates short. Rebuild the site (`cd site && npm ci` once, then `node site/build.mjs`) after each course batch, commit `site/dist/`, and check `listSpaceBuilds` after pushing.

**Agree the styles first, like Phase UX-1a did**

1. **Lab Sheet:** the same look, with numbered steps (unlike Student Guides, a lab sheet may walk through steps), safety notes, and a results table students fill in. Some labs are really tools or teacher setup (for example, the AP CSP classroom AI module) and need no student version; list them and ask.
2. **Handout:** logs, checklists and reference cards (troubleshooting log, AI-use log, redaction checklist, risk report template, finding-verification log, test plans, AI-use disclosure). Likely a one- or two-page form with fillable fields.

For each: propose the section order and components, build a template (`lab-sheet-template.md`/`.pdf`, `handout-template.md`/`.pdf`), get the owner's approval, add it to the style guide, and update `md2pdf.py` only if a new component needs it.

**Then convert, one course per batch, owner review after each:** the labs and handouts in each course repo's `units/*/labs/` and `handouts/`, plus the Integrated Math 1 activities. Same rules as Phase UX-2: nothing is deleted, the teacher file gains a Student version line, names follow `name-student.md`/`.pdf`, `band: 9-12`, images use full `raw.githubusercontent.com` addresses, and AP Cybersecurity uses its lab companies (Snapgram, or WorstBuy for stores).

**Possible extras to offer the owner, not to start unasked:** a made-up evidence packet for AP Networking S4A (with the red-herring alert from its teacher notes), and Snapgram versions of the College Board materials teachers hand out for AP Cybersecurity S2A.

**When Phase UX-3 ends,** follow "Ending a phase" in `CLAUDE.md`: record what was converted and what's left in `SPEC.md` and `site/pages/roadmap.md`, update the Phase 3 re-entry note if Phase 3 is still running, rebuild and republish the site, and save `CLAUDE.md`, `SPEC.md` and the handoffs to the claude.ai Project.
