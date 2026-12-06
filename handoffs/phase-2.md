# Phase 2 handoff — High School AI Education

Paste everything below the line into a new chat in the "AI Education" Project to start Phase 2.

---

We're starting **Phase 2** of the AI Education project (repo `k0b41t/ai-edu`): AI education for all grade 9–12 students, with math as the first subject for integrated lessons. Phases 1 and 1B are done.

**Get oriented first.** Attach and clone `k0b41t/ai-edu`. Read `CLAUDE.md`, `SPEC.md` and this handoff (`handoffs/phase-2.md`). Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, outline before drafting, ask before judgment calls, keep updates short. The three course repos (`k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo`, `k0b41t/apsec-course-repo`) aren't needed for Phase 2. Clone them only if a task touches them, and clone them to `../<repo>` because the site build reads them from there.

**Where things stand after Phase 1B**

- Website: https://ai-ed.omegabluecs.com/, built from the repo's markdown by `site/build.mjs` and hosted on the Spacefast Space "AI Education" (`spc_665f172efe5c49a9bd38219f78194f7c`). Every push to `main` deploys `site/dist/`, so rebuild with `node site/build.mjs` and commit `site/dist/` with every content change, then check `listSpaceBuilds`. Never create a new Space. There are no scheduled rebuilds; the site rebuilds only on pushes.
- The site also publishes the three course repos as course sections (`nav.json` → `"courses"`). `build.mjs` reads them from `.courses/<dir>` (CI) or `../<dir>`. If they aren't cloned locally, a local build leaves those pages out, so clone all three before building, or the course pages will disappear from `site/dist/`.
- Before every commit, check links: `build.mjs` warns about broken links, and one bad course-relative link once emptied `dist/`. Look at the build output before you push.
- Phase 1 (CTE pathway AI targets, rubrics, rationale, admin brief, Source Library) and Phase 1B (all three AP courses rebuilt and approved, with every College Board topic and AI target mapped) are complete. See `SPEC.md` § 6 for deliverables.
- **Source Library:** register every source you use in `resources/sources/sources.json`. The `fetch-sources` workflow saves openly licensed files, records Wayback snapshots and rebuilds the Source Library page. Known gaps are in `SPEC.md` § 9 item 5.
- Standing decisions that carry into Phase 2: students use only district-approved, district-provisioned AI tools, named by type, never by product; every AI activity has a no-AI alternative; safeguards and warnings go in the lessons; age requirements (COPPA, under-13, provider terms for minors) are noted wherever a tool type is used.

**Phase 2 scope (from SPEC.md § 6)**

| Deliverable | Location |
|---|---|
| General graduate profile (what every graduate should know and do with AI) | `curriculum/graduate-profile-general.md` |
| Grade 9–12 milestones | `curriculum/milestones.md` |
| Integrated AI lessons in high school math | `curriculum/9-12/math/` |

Rationale, rubrics, glossary terms and stakeholder documents (an administrator brief first) are built alongside. The general profile is separate from the CTE profile but should be consistent with it; CTE students meet both.

**Order of work**

1. **Settle the Phase 2 setup questions in `SPEC.md` § 9 with me first** (item 7): which math courses get AI lessons first, where those lessons live, which standards they map to, and whether the general graduate profile is approved before the milestones. Also check § 9 for the status of my administrator's approval (item 1).
2. Re-check sources and flag anything new: AI4K12, AILit (final framework), UNESCO's student AI competency framework, CSTA 2026 standards, California guidance, and the watch list in § 9 item 6.
3. Outline the general graduate profile and show it to me before writing anything in full.
4. After I approve, write the profile, then the milestones, then the math lessons, one at a time, committing each and publishing it on the site.

**When Phase 2 ends,** follow "Ending a phase" in `CLAUDE.md` and write the next handoff (`handoffs/phase-3.md` for grades 8 down to TK, unless we agree otherwise).
