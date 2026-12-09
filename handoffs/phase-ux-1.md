# Phase UX-1 handoff — Character design

Paste everything below the line into a new chat in the "AI Education" Project to start Phase UX-1.

---

We're starting **Phase UX-1** of the AI Education project (repo `k0b41t/ai-edu`): a short side phase to design the guide's **learning-robot character**, a robot "pet" that students teach with examples. Phase 3 (grades 8 down to TK) is paused partway through and resumes after this phase with `handoffs/phase-3-resume.md`.

**Get oriented first.** Attach and clone `k0b41t/ai-edu`. Read `CLAUDE.md`, `SPEC.md` (§ 6 "Phase UX-1" and "Phase 3", § 9 item 7) and this handoff. Also read `archive/phase-3/outline-ecs-and-ai-unit.md`, the approved outline of the AI Unit the character first appears in. Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, show options before finishing anything, ask before judgment calls, keep updates short. To build the site, clone the four course repos to `../<repo>` (`k0b41t/apcsp-course-repo`, `apnet-course-repo`, `apsec-course-repo`, `math1-course-repo`) and run `cd site && npm ci` once.

**Why a character.** The AI Unit ("Teach an AI" is the owner's working title) is a three-week, project-based unit for mixed grades 6–8, run inside the grade 8 ECS elective and as a stand-alone wheel elective. Students teach a small model with objects, drawings or sounds, test it, find what it gets wrong, retrain it and write a model card. Many students are under 13, and some are sixth graders, so a robot-pet theme makes the idea of "training" concrete and fun. The character may later thread through grades 3–5 and TK–2, which Phase 3 still has to write.

**Guardrails for the character (from the conversation that started Phase UX-1):**

- **A machine, not a friend.** It learns from examples and matches patterns. It has no feelings, doesn't chat, doesn't say it likes or misses anyone, and is never a companion. It must support the G6 lesson that a chatbot is a program, not a friend or counselor. One planned moment asks students, "Does it know you?" and the answer is no.
- **Robot, not animal.** The owner chose a robot pet to keep emotional content at a distance and stay closer to a machine.
- **Original.** No resemblance to existing characters, mascots or toys, and no brand names in the materials (for example, the 1990s digital-pet toys are trademarks). Students may design their own versions.
- **Richer than a gear.** "Cog" was considered and set aside: the owner wants a design that can be drawn well and expressively, not just a gear.
- **Works everywhere:** black-and-white printouts and coloring sheets for young students, slides for middle school, accessible (simple shapes, clear contrast), and simple enough for a teacher to sketch on a whiteboard.
- **Fits the brand** when shown in color: the site's dark theme and the Vaporwave gradient (cyan → purple → magenta), used sparingly. See `resources/brand/`.

**Art and rights.** The owner may explore looks in an image generator such as Midjourney (its terms require users to be 13 or older, so students don't use it). Under current U.S. Copyright Office guidance, purely AI-generated images generally can't be copyrighted, so the final character is drawn as **original vector art (SVG)** committed to the repo under the guide's license. Re-check the guidance when the art is final.

**Order of work**

1. **Talk it through with the owner first:** name options, personality rules, two or three visual directions, and whether the character is TK–8 only (with a one-time high school callback, the suggestion so far), middle school only, or TK–12. Ask rather than assume.
2. **Show concepts** (SVG sketches, and the owner's image-generator explorations if any) and iterate until the owner picks one.
3. **Deliver:** the name; a short character guide (personality rules, do's and don'ts, how lessons talk about it); a reference sheet (front and side views; poses such as learning, confused, sorting and retrained; a simple drawing guide); color and black-and-white versions; and the AI Unit's final name. Suggested homes: art in `resources/brand/character/`, the guide in `resources/brand/character/README.md`.
4. **Decide where it appears:** classroom materials only, or also the website. The website is an exception to `CLAUDE.md`'s no-illustrations rule, so if the owner says yes, update that rule.

**When Phase UX-1 ends,** follow "Ending a phase" in `CLAUDE.md`: settle § 9 item 7 in `SPEC.md`, record Phase UX-1 as complete in `SPEC.md` and `site/pages/roadmap.md`, rebuild and republish the site, update `handoffs/phase-3-resume.md` with the character's name and any decisions that change the AI Unit or ECS, and save `CLAUDE.md`, `SPEC.md` and the handoffs to the claude.ai Project.
