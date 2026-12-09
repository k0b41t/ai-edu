# Phase 3 re-entry — Grades 8 down to TK (resume after Phase UX-1b)

Paste everything below the line into a new chat in the "AI Education" Project to resume Phase 3 once Phase UX-1b (finishing the learning robots) is done.

---

We're **resuming Phase 3** of the AI Education project (repo `k0b41t/ai-edu`): AI education for grades 8 down to TK. Phase 3 paused on 2026-12-07 for side phases that designed the guide's learning robots and its document style (Phase UX-1a, then UX-1b). Their results are in `SPEC.md` (§ 6 "Phase UX-1a" and "Phase UX-1b"), `resources/brand/character/` and `resources/brand/documents/`.

**Get oriented first.** Attach and clone `k0b41t/ai-edu` and `k0b41t/ecs-course-repo` (push access for both). Read `CLAUDE.md`, `SPEC.md` (§ 6 "Phase 3", "Phase UX-1a" and "Phase UX-1b", § 9), `resources/brand/documents/style-guide.md` and this note. Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, outline before drafting, ask before judgment calls, keep updates short. To build the site, clone the four course repos to `../<repo>` (`k0b41t/apcsp-course-repo`, `apnet-course-repo`, `apsec-course-repo`, `math1-course-repo`) and run `cd site && npm ci` once. Rebuild with `node site/build.mjs`, commit `site/dist/` with every content change, check the build output for broken links, and check `listSpaceBuilds` after pushing. If a push is rejected because the `fetch-sources` workflow committed, fetch, rebase, rebuild and push again.

**Where Phase 3 stands**

- **Setup settled** (`SPEC.md` § 6 "Phase 3"): band order 6–8, then 3–5, then TK–2, with each band's milestones approved before its lessons. Grades 6–8 have two routes: Math 6, 7 and 8 carry the milestones in every school (AI lessons in `curriculum/6-8/`, no full-course rewrite), and Exploring Computer Science (ECS), a grade 8 CTE elective, also carries them in `k0b41t/ecs-course-repo`. Under 13: unplugged activities and teacher demonstrations first; hands-on AI only with district tools provisioned for under-13 use; every activity has a no-AI alternative. G6 topics go in advisory or health time. Phase 3 maps to CSTA 2026 standard IDs.
- **Sources re-checked** on 2026-12-07; the AI tools page's age terms were corrected (the Gemini app and NotebookLM are open to all ages on Workspace for Education accounts). CDE's AI legislative report (November 2026) was read; its K–12 AI literacy standards recommendation matches G1–G8.
- **Grade 6–8 milestones and rubrics: approved and published** (`curriculum/6-8/milestones.md`, `resources/rubrics/6-8/general.md`): three checkpoints per statement (end of grades 6, 7 and 8), one rubric per statement, Proficient at the end of grade 8 for both routes.
- **What the side phases decided** (details in `SPEC.md`): the AI Unit's robot is **Jank** (grades 6–8; Jank 6, 7, 8), one of a family (Blip TK–2, Ping 3–5, Jank 6–8, Proto 9–12). Each grade gets a new robot; students carry their own instructions and examples forward, and from grade 3 up the year ends with export-and-wipe. Only Proto shows a face; Jank shows icons only. Student materials (Student Guides, Scenarios, Projects) follow the document style guide and are always shared as PDFs generated from markdown.
- **ECS course and AI Unit: outline approved, pending Phase UX-1b** (`archive/phase-3/outline-ecs-and-ai-unit.md`). Key points:
  - ECS follows the owner's project-based course and pacing guide (the guide itself is never copied into a repo). It's written for a middle school teacher who may be new to these tools: step-by-step teacher guides, a first-time setup guide per tool, printable materials.
  - ECS order: Portfolio Website (Google Sites; HTML/CSS in CodeHS), PC Hardware and Productivity (three spreadsheet builds; Build 3 is a $5,000 graphic-designer workstation presented with slides), Cybersecurity, Cyber Hygiene and CyberPatriot (with the owner's pathway-alignment note; optional Middle School Division team), Python in CodeHS (image-filter app), the AI Unit, Robotics with Barobo and RoboBlocky for the CSTEM Challenge.
  - The AI Unit: three weeks (about 15 sessions), project-based, in `curriculum/6-8/ai-unit/`, usable as ECS Unit 5 and as a stand-alone wheel elective for mixed grades 6–8. It runs with one teacher computer and a projector, or fully unplugged. Students teach the robot character with objects, drawings or sounds (never faces or voices), test, retrain, write a model card, decide whether the school should use it, and present with an AI disclosure.
- **Open questions** (`SPEC.md` § 9): administrator approval of both briefs (owner action); CodeHS funding for middle school (include a no-cost fallback in the ECS setup guide); and the items in this note's "Next" list.

**Next, in order**

1. Confirm Phase UX-1b's results with the owner (Jank's art and poses, the AI Unit's name, where the robots appear) and update the AI Unit and ECS outlines: the AI Unit now teaches the yearly-robot idea (Jank 6, 7, 8), the model card as the portable file students keep, and an end-of-year export and wipe.
2. **Write the AI Unit** in `curriculum/6-8/ai-unit/` (README, day-by-day lessons with teacher scripts, a student PDF in the document style, rubric links), add it to `site/nav.json`, and publish. Show the owner the first week before writing the rest.
3. **Set up `k0b41t/ecs-course-repo`** like the other course repos (`CLAUDE.md`, `README.md`, `course-guide/` with pacing, standards map, AI in this course, tool setup guides and templates; `units/NN-name/`), add it to `site/build.mjs` as a course section, then write ECS Unit 1 and show it to the owner before going on.
4. **Math 6, 7 and 8 AI lessons** in `curriculum/6-8/`, outlined first, one unit at a time.
5. **Grades 3–5, then TK–2:** milestones outlined and approved first, then lessons.

**When Phase 3 ends,** follow "Ending a phase" in `CLAUDE.md` and write `handoffs/phase-4.md`. Integrated Math 2 and 3 come next, as Phase 4.
