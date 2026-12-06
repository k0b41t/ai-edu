# Phase 1B handoff — Course Curriculum Overhaul

Paste everything below the line into a new chat in the "AI Education" Project to start Phase 1B.

---

We're starting **Phase 1B** of the AI Education project (repo `k0b41t/ai-edu`): the full overhaul of my three pathway courses, with the Phase 1 AI targets woven in. Phase 1 is done.

**Get oriented first.** Attach and clone `k0b41t/ai-edu` and the three course repos (`k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo`, `k0b41t/apsec-course-repo`; clone one at a time). Read `CLAUDE.md`, `SPEC.md` and this handoff (`handoffs/phase-1b.md`). Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs (in all four repos), outline before drafting, ask before judgment calls, keep updates short.

**Where things stand after Phase 1**

- Website: https://ai-ed.omegabluecs.com/, built from the repo's markdown by `site/build.mjs` and hosted on the Spacefast Space "AI Education" (`spc_665f172efe5c49a9bd38219f78194f7c`). Every push to `main` deploys `site/dist/`, so rebuild with `node site/build.mjs` and commit `site/dist/` with every content change, then check `listSpaceBuilds`. Never create a new Space. Headings now get GitHub-style ids, so `#section` links work.
- Phase 1 deliverables (all published): CTE graduate profile (P1–P8), course targets for AP CSP (CSP-1–7), AP Networking (NET-1–6) and AP Cybersecurity (SEC-1–7), scope and sequence, rationale, four-level rubrics in `resources/rubrics/cte/`, AI tool access best practices, the administrator approval brief, and a started glossary. Every target cites its College Board topic and skill codes and is labeled CB (required) or EXT (pathway extension).
- **Source Library:** every source is registered in `resources/sources/sources.json`. The `fetch-sources` GitHub workflow saves openly licensed documents to `resources/sources/files/`, records Wayback snapshots for all sources in `sources.lock.json`, and rebuilds the Source Library page. Add every new source you use to the register. The Claude workspace can't download from most sites, so the workflow does it. Check the first run's results (download failures, missing snapshots) and fix them.
- Decisions from Phase 1: students use only district-approved, district-provisioned AI tools (the school is piloting a chat assistant and a notebook assistant), named by type, never by product; specific safeguards and warnings go in the lesson plans and projects; deepfakes, voice cloning and AI and jobs are approved topics for these AP courses; the targets build course to course, and students may skip AP Networking with my approval after a practical check of NET-1–NET-5; course work is built inside each course's College Board requirements.

**Phase 1B scope (from SPEC.md)**

- Each course repo gets a **full course overhaul**: every unit, AI and non-AI, following the College Board framework for the course: AP CSP (redesigned, effective fall 2027), AP Networking (national launch 2027–28) and AP Cybersecurity (effective fall 2026). All three run starting in the 2027–28 school year.
- What vs. how: `ai-edu` holds what is taught, why and how it is assessed; the course repos hold how it is taught (units, lessons, labs, projects, handouts). Lessons tag the AI target IDs they teach and link back to the target and rubric in `ai-edu` instead of copying them.
- Every lesson follows `CLAUDE.md`: unit header (grade band, duration, objectives, materials, standards alignment), tool-neutral AI types with a no-AI alternative, safeguards written in, and the attack-lab safety rules (authorization, isolation, consent) for AP Cybersecurity.

**Order of work**

1. **Settle the Phase 1B open questions in SPEC.md § 9 with me first:** the order in which the three courses are rebuilt, the lesson and project template, and how College Board resources (AP Classroom, the AP CSP AI labs) fit alongside new lessons. Also check § 9 for the status of my administrator's approval.
2. Re-check sources and flag anything new, especially the final AP CSP Course and Exam Description (due spring 2027), which may change the CSP target codes, the AI labs and the AI Create Project rules.
3. For the first course, outline the course repo structure and a unit-by-unit plan that shows where each College Board topic and each AI target is taught. Show me the outline before writing anything in full.
4. After I approve, write the units one at a time, committing each to the course repo and noting it on the `ai-edu` site where useful.

**When Phase 1B ends,** follow "Ending a phase" in `CLAUDE.md` and write the next handoff (`handoffs/phase-2.md` for high school AI education, unless we agree otherwise).
