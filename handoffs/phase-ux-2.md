# Phase UX-2 handoff — Convert course documents to the new style

Paste everything below the line into a new chat in the "AI Education" Project to start Phase UX-2.

---

We're starting **Phase UX-2** of the AI Education project (repo `k0b41t/ai-edu`): giving the AP courses' and Integrated Math 1's scenarios and projects student documents in the new document style. Phase UX-1a (2026-12-08) settled the style. Phase UX-1b (the learning robots) finished on 2026-12-08; Phase 3 is resuming separately, and this phase can run before, after or alongside it.

**Get oriented first.**

1. Attach and clone, with push access, `k0b41t/ai-edu` and the course repos `k0b41t/apnet-course-repo`, `apsec-course-repo`, `apcsp-course-repo` and `math1-course-repo`, all side by side in one folder (the PDF tool finds images through that layout, and the site build reads the course repos from `../<repo>`).
2. Read `CLAUDE.md`, `SPEC.md` (§ 6 "Phase UX-1a" and "Phase UX-2"), each course repo's `CLAUDE.md`, and **`resources/brand/documents/style-guide.md`**.
3. Open the templates in `resources/brand/documents/` (`scenario-template.md/.pdf`, `project-template.md/.pdf`, `student-guide-template.md/.pdf`) and the finished example: `apcsp-course-repo/projects/bot-builder/student-guide.md` and `.pdf`.
4. Install the PDF tool's packages once: `pip install reportlab markdown-it-py pillow`. Make a PDF with `python3 ai-edu/resources/brand/documents/tools/md2pdf.py path/to/file.md`.

Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, show a draft before finishing a batch, ask before judgment calls, keep updates short. Rebuild the site (`cd site && npm ci` once, then `node site/build.mjs`) after each course batch, commit `site/dist/`, and check `listSpaceBuilds` after pushing.

**The rules that matter most**

- **Students always get the PDF.** The `.md` is the source the owner edits and the accessible web page.
- **Student documents state goals, limits, checkpoints and scoring, never the steps.** The step-by-step walkthrough and hints stay in (or move to) the teacher version, the existing project file. Converting is real rewriting, not restyling.
- **Pick the type:** a realistic case with an organization and evidence is a **Scenario**; multi-week work toward a final product is a **Project**; a short team build is a **Student Guide**. Use that type's section order and names from the style guide.
- **Band:** these are grades 9–12, so `band: 9-12`: the title bar shows Proto with only "GRADES 9–12" under it. Robot names never appear in titles on paper (owner, 2026-12-08). `band:` affects only the PDF; the website shows a robot only on pages with `robot:` in front matter, so don't add that to course documents.
- **Nothing is deleted.** Existing files stay; the teacher version gains a line at the top linking the student PDF (see the Bot Builder `README.md`). Superseded files go to `archive/`.
- Images in student documents use full `raw.githubusercontent.com` addresses. All organizations, people and evidence in scenarios are made up.

**Naming (confirm with the owner on the first one):** next to each existing file `name.md`, add `name-student.md` and `name-student.pdf`. Projects that have their own folder use `student-guide.md` / `student-guide.pdf` inside it, as Bot Builder does.

**Order of work, one course per batch, owner review after each**

1. **AP Networking: 4 scenarios** (the first test of the Scenario template). `units/01-my-connections/projects/scenario-1a-device-recovery-walkthrough.md`, `units/02-my-shared-connections/projects/scenario-2a-incident-report.md`, `units/03-many-connections/projects/scenario-3a-game-day-network.md`, `units/04-global-connections/projects/scenario-4a-grocery-store-downtime.md`. Do the first one, show it, then the other three.
2. **AP Cybersecurity: 4 scenarios and the capstone** (Project). `units/02-securing-spaces/projects/scenario-2a-securing-xtensr-labs.md`, `units/03-securing-networks/projects/scenario-3-network-security-choice.md`, `units/04-securing-devices/projects/scenario-4-device-security-choice.md`, `units/05-securing-applications-and-data/projects/scenario-5-data-security-choice.md`, `units/06-after-the-exam/projects/capstone.md`. Keep the attack-lab safety rules in a Heads up box.
3. **AP CSP: 3 unit projects and the AI Create Project.** `units/01-purposeful-apps/projects/mini-app-for-a-real-user.md`, `units/02-selection-and-iteration/projects/paired-build-with-and-without-ai.md`, `units/03-lists-and-procedures/projects/practice-project.md`, and `projects/ai-create-project/student-guide.md` (already student-facing; restyle it as a Project and check it against its `README.md` and `teacher-notes.md`). Bot Builder is done.
4. **Integrated Math 1: the data and AI project.** `units/04-descriptive-statistics/projects/data-and-ai-project.md`.

**Also settle in this phase (`SPEC.md` § 9 item 7):** whether the website adopts the document fonts.

**Later in this phase, if time allows (agree the style with the owner first, like Phase UX-1a did):** a **Lab Sheet** type for the labs and math activities (same look, with numbered steps, safety notes and a results table; some labs are really tools or teacher setup and need no student version), and a **Handout** type for the logs, checklists and reference cards. Add each to the style guide with a template before converting.

**When Phase UX-2 ends,** follow "Ending a phase" in `CLAUDE.md`: record what was converted and what's left in `SPEC.md` and `site/pages/roadmap.md`, rebuild and republish the site, and save `CLAUDE.md`, `SPEC.md` and the handoffs to the claude.ai Project.
