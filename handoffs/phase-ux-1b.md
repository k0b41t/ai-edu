# Phase UX-1b handoff — Finish the learning robots

Paste everything below the line into a new chat in the "AI Education" Project to start Phase UX-1b.

---

We're starting **Phase UX-1b** of the AI Education project (repo `k0b41t/ai-edu`): finishing the guide's family of learning robots. Phase UX-1a (2026-12-07 to 12-08) named the family, approved Blip and Proto, and settled the document style. Phase 3 (grades 8 down to TK) stays paused until this phase ends and resumes with `handoffs/phase-3-resume.md`. Phase UX-2 (converting course documents to the new style) is separate and may run before or after this one.

**Get oriented first.** Attach and clone `k0b41t/ai-edu` (push access). Read `CLAUDE.md`, `SPEC.md` (§ 6 "Phase UX-1a" and "Phase UX-1b", § 9 item 7), `resources/brand/character/README.md` and this handoff. Follow `CLAUDE.md` exactly: commit straight to `main` with no branches or PRs, show options before finishing anything, ask before judgment calls, keep updates short. To rebuild the site, clone the four course repos to `../<repo>` (`k0b41t/apcsp-course-repo`, `apnet-course-repo`, `apsec-course-repo`, `math1-course-repo`), run `cd site && npm ci` once, then `node site/build.mjs`; check `listSpaceBuilds` after pushing.

**What's settled (don't reopen without the owner)**

- **The family:** **Blip** (TK–2), **Ping** (3–5), **Jank** (6–8), **Proto** (9–12). Each grade gets a new robot ("kernel") with more built-in features, numbered by grade (Ping 4, Jank 7). Students carry their own instructions and examples forward, not the robot; from grade 3 up, the year ends with export-and-wipe. Always write Jank with its number, never "Janky," and never reference other characters, brands or artists in prompts or materials.
- **The look:** one family growing up. Every robot is a screen-faced machine with a cyan rim light on one side and magenta on the other. Blip is a basic monitor on peg legs with one antenna; Proto is the same body plan with every input and output upgraded and a hover base. **Only Proto shows a face;** Blip, Ping and Jank show icons on their screens.
- **How art is made:** the owner makes the look in an image generator (13+ terms, so never students). Claude removes the background (`resources/brand/character/tools/cutout.py`), splits the robot into parts and poses them with new screen content (`blip_pose.py`, `proto_pose.py` are the models). Keep moves small so seams don't show; a pose that needs a new angle needs a new image. Rights note is in the character README.
- **Approved:** Blip (confused, learning, sorting, retrained) and Proto (ready, scanning, error, upgraded) in `resources/brand/character/`.

**New since the handoff was written (2026-12-08)**

- **Ping's look is chosen:** `resources/brand/character/ping/parts/ping-source.png` (the owner's image). Cut and pose it in step 1; no new prompt needed.
- **"Same brain, different shells":** within a band, each grade's robot gets a slightly different shell (Ping 3, Ping 4 and Ping 5 differ a little; the same for Blip, Jank and Proto), while the "brain" (what the student taught it: their instructions, examples and later their model card) carries over into the new shell. The owner is making sprite sheets with these versions; when one arrives, cut each version out as its own set, with the version number in the file name (`ping-3-...`, `ping-4-...`). Record this idea in the character guide and in `SPEC.md`.
- **Modular sprite sheets:** the owner prefers sheets with the parts drawn separately: the shell, the antennas or sensors, and the tracks or legs. Each grade adds or swaps a part (for example, the next grade adds tracks, the one after adds a second antenna), the same way the Bot Builder parts stack. Each robot also gets **the same 8 screen states** across its grades. For Blip, Ping and Jank these are icons (question mark, loading, check, alert…), never faces; only Proto's screen states are faces. Cut sheets with `resources/brand/character/tools/cut_sheet.py` (measure the rows and columns first), save each part with its version in the name, and add each robot's connection points so the parts stack, as Bot Builder's did.

**Order of work**

1. **Ping.** The look is chosen (above). Cut it out, pose it (suggested: sending a ping, learning, sorting, retrained), and show the owner. Save like Blip. If the owner's sprite sheet of Ping 3, 4 and 5 shells has arrived, cut those too.
2. **Jank.** The owner chose a working image (2026-12-08): `resources/brand/character/jank/parts/jank-source.png`, on a dark navy background, so cut it with `cutout.py` using that background color. Jank's upgrade is **senses**: Ping's treads and dish antenna carry over, plus a two-lens camera pod on top and a round speaker grille with a cyan ring on the front. Hover and the big curved screen stay Proto's, and no robot has arms. Jank is clean and working, never broken; its attitude comes from the pose and a sticker. Pose it from this image (suggested: v1 wrong with a low-confidence label, listening, testing, v2). The owner will add more Jank art in later phases.
3. **Robot marks in documents:** add Ping (3–5) and Jank (6–8) to `ROBOTS` in `resources/brand/documents/tools/md2pdf.py`, so documents for those bands show their robot in the title bar.
4. **Character guide** in `resources/brand/character/README.md`: personality rules (a machine that learns from examples, never a friend; "Does it know you?" is always no), do's and don'ts, how lessons talk about each robot, and a simple reference sheet (front view, poses, a drawing guide simple enough for a whiteboard). Show the owner an outline first.
5. **Settle with the owner:** Blip's version labels for TK and K (Blip 0 and Blip K? Blip TK and Blip K?), the AI Unit's final name ("Teach an AI" is the working title), and whether the robots appear on the website beyond the Bot Builder page (that would change the no-illustrations rule in `CLAUDE.md`).

**Prompts for the owner** (attach the Blip image as a style reference; Midjourney's `--sref`):

Ping (3–5), the first upgrade:

```
original robot character design, an early upgrade of a small boxy monitor-shaped robot, same body plan as the monitor robot but slightly larger, chunky monitor body with a bright screen face showing a single simple cyan icon, no eyes, no face, a small satellite dish and one short antenna on top sending signal rings, a card slot on the front below the screen, small rugged treads instead of legs, a few simple panels and one side vent, thick clean outlines, flat vector illustration, simple geometric shapes, dark navy background, cyan rim light on one side and magenta on the other, centered, full body, three-quarter view, character sheet --ar 1:1 --style raw --no eyes, face, mouth, arms, hands, humanoid, fur, ears, tail, logo, text, scuff marks
```

Jank (6–8), the "senses" upgrade (the prompt behind the chosen image):

```
original robot character design, upgraded version of a boxy monitor-shaped robot on treads, same small dish antenna and treads as before, new compact two-lens camera pod mounted on top of the monitor, new round speaker grille built into the front of the body with a glowing cyan ring, screen face showing a sound wave icon, sleek molded panels, a few clean cyan light strips, one or two small stickers on the case, clean and working, confident sporty pose, no eyes, no face, no arms, thick clean outlines, flat vector illustration, simple geometric shapes, dark navy background, cyan rim light on one side and magenta on the other, centered, full body, three-quarter view, character sheet --ar 1:1 --style raw --no eyes, face, mouth, arms, hands, humanoid, broken, damaged, dents, tape, rust, cracks, smoke, steam, vapor, exhaust, clouds, logo, scuff marks
```

No smoke, steam or exhaust on any robot (an exhaust cloud kept reading as smoking), and Jank is never shown broken: earlier prompts with dents and tape read as damaged instead of upgraded (2026-12-08).

**When Phase UX-1b ends,** follow "Ending a phase" in `CLAUDE.md`: settle § 9 item 7 in `SPEC.md`, record the phase as complete in `SPEC.md` and `site/pages/roadmap.md`, rebuild and republish the site, update `handoffs/phase-3-resume.md` with anything that changes the AI Unit or ECS, and save `CLAUDE.md`, `SPEC.md` and the handoffs to the claude.ai Project.
