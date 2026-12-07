# Phase 3 handoff — Grades 8 down to TK

Paste everything below the line into a new chat in the "AI Education" Project to start Phase 3.

---

We're starting **Phase 3** of the AI Education project (repo `k0b41t/ai-edu`): AI education for grades 8 down to TK, working backward band by band (6–8, then 3–5, then TK–2) so students arrive in grade 9 ready for the high school milestones. Phases 1, 1B and 2 are done.

**Get oriented first.** Attach and clone `k0b41t/ai-edu`. Read `CLAUDE.md`, `SPEC.md` and this handoff (`handoffs/phase-3.md`). Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, outline before drafting, ask before judgment calls, keep updates short.

**Before building the site, clone all four course repos to `../<repo>`:** `k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo`, `k0b41t/apsec-course-repo` and `k0b41t/math1-course-repo`. `site/build.mjs` stops with an error if any is missing. Install the build's packages once with `cd site && npm ci`.

**Where things stand after Phase 2**

- **Website:** https://ai-ed.omegabluecs.com/, built from the repo's markdown by `site/build.mjs` and hosted on the Spacefast Space "AI Education" (`spc_665f172efe5c49a9bd38219f78194f7c`). Every push to `main` deploys `site/dist/`, so rebuild with `node site/build.mjs` and commit `site/dist/` with every content change, then check `listSpaceBuilds`. Never create a new Space. Look at the build output for broken-link warnings before you push.
- **The `fetch-sources` workflow** runs after pushes that change `resources/sources/sources.json`; it commits Source Library updates and a rebuilt site to `main`. If your push is rejected, `git fetch` and rebase onto it, rebuild, check `git status` is clean, and push again.
- **Phase 2 deliverables (all approved, see `SPEC.md` § 6):**
  - General graduate profile G1–G8 (`curriculum/graduate-profile-general.md`), rationale and rubrics. It covers AI for every student as a learner and citizen. It does **not** overlap with the CTE profile; CTE students meet both.
  - Grade 9–12 milestones (`curriculum/milestones.md`): three checkpoints per statement (end of grades 9, 10 and 12). The grade 9 milestones **assume students arrive with grade 6–8 foundations**. Phase 3 must deliver those foundations.
  - Integrated Math 1 AI targets M1-1 to M1-8 and rubrics in `ai-edu`; the full course (six units, about 157 days) in `k0b41t/math1-course-repo`, published as a course section.
  - Administrator brief (`resources/stakeholders/admin-brief-general.md`), including **four purposes for AI in a school** (running the school, teaching, learning, specialized learning) and the pitfalls of one tool or policy for all of them. Family and student guides.
  - AI tools page (`resources/ai-tools.md`): the **only** page allowed to name products, grouped by purpose and use-case, with age terms, verified 2026-12-06.
- **Standing decisions that carry into Phase 3:**
  - Students use only district-approved, district-provisioned AI tools, named by type in lessons. Every AI activity has a no-AI alternative. Safeguards live in the lessons. Age requirements (COPPA, under-13, provider terms) are noted wherever a tool type is used.
  - In TK–8, **privacy, safety and healthy chatbot use (G6 topics) go in advisory or health time.**
  - Healthy chatbot use is taught with published data and fictional scenarios only; never ask students about their own chatbot use or feelings; point to support staff.
  - Deepfakes: detection and harms only, no student creation.
  - Model training in general classes is a teacher demonstration, with notes on adapting for student training.
  - Younger bands emphasize unplugged, play-based activities (`CLAUDE.md`).
  - The guide is one complete TK–12 plan for administrator review. Write each band as if the bands below it exist.

**Order of work**

1. **Settle the Phase 3 setup questions in `SPEC.md` § 9 with me first** (item 10): band order; which subjects carry the middle school milestones and whether they get course repos; how AI activities work for students under 13; and whether each band's profile and milestones are approved before lessons. Also check items 1 (administrator approval of both briefs), 3 (CSTA standard IDs), 8 (when to build Integrated Math 2 and 3) and 9 (AI tools page upkeep).
2. Re-check sources and flag anything new: AI4K12 (grade-band charts for K–2, 3–5, 6–8), AILit, UNESCO, CSTA 2026 (elementary and middle school standards), California guidance (CDE's AI legislative report was due December 2026), COPPA and under-13 tool terms, and the watch list in § 9 item 6. Re-verify the age terms on the AI tools page.
3. For grades 6–8: outline the milestones (end of grade 8, working backward from the grade 9 milestones) and show them to me before writing anything in full. Then the lessons, one unit at a time, committing and publishing each.
4. Repeat for grades 3–5 and TK–2.

**When Phase 3 ends,** follow "Ending a phase" in `CLAUDE.md` and write the next handoff (`handoffs/phase-4.md`), unless we agree otherwise.
