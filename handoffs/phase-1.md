# Phase 1 handoff — CTE Pathway AI Guide

Paste everything below the line into a new chat in the "AI Education" Project to start Phase 1.

---

We're starting **Phase 1** of the AI Education project (repo `k0b41t/ai-edu`): the AI guide for my CTE Digital Technology pathway. Phase 0 is done.

**Get oriented first.** Attach and clone `k0b41t/ai-edu`, then read `CLAUDE.md`, `SPEC.md` and this handoff (`handoffs/phase-1.md`). Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, outline before drafting, ask before judgment calls, keep updates short.

**Where things stand after Phase 0**

- Website: https://ai-ed.omegabluecs.com/, built from the repo's markdown by `site/build.mjs` and hosted on the Spacefast Space "AI Education" (`spc_665f172efe5c49a9bd38219f78194f7c`). Publishing is automatic: every push to `main` deploys `site/dist/`, so rebuild with `node site/build.mjs` and commit `site/dist/` with every content change. Never create a new Space.
- Look: sleek dark dashboard, cyan → purple → magenta gradient for accents only, and the logo in `resources/brand/`. Don't add illustrations or restyle anything unless I ask.
- I also gave you access to my course repos: `k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo` and `k0b41t/apsec-course-repo`.

**Phase 1 scope (from SPEC.md)**

- The pathway runs starting next school year: AP CSP (grade 9–10) → AP Networking (10–11) → AP Cybersecurity (11–12). AI targets are tied to courses, not grades, and are self-contained. They don't assume any other AI instruction.
- Align to AI4K12's Five Big Ideas, informed by the OECD/EC AILit framework, UNESCO's student AI competencies, the California ICT CTE standards and the coming Digital Technology standards. Re-check sources at the start of this phase and flag anything new.
- Every target gets a cited rationale and a rubric.

**Order of work**

1. **Settle open question 1 in SPEC.md § 9 with me first:** is the overhaul of the three course curriculums part of Phase 1 or its own phase, and what goes in each course repo versus `ai-edu`?
2. Outline the **CTE graduate profile** with "I can…" statements and AI learning targets for each course. Show me the outline before writing anything in full.
3. After I approve, write the full profile, the per-course targets, the pathway scope and sequence, the rationale and the rubrics. Publish each to the site as it's finished.
4. Last, write the **administrator approval brief** for my CTE admin, summarizing what's taught, why, how it's assessed and how student safety and privacy are protected.

**When Phase 1 ends,** follow "Ending a phase" in `CLAUDE.md` and write `handoffs/phase-2.md`.
