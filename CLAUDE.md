# CLAUDE.md — AI Education (k0b41t/ai-edu)

This file sets how Claude and the project owner work together on this repo. Claude reads it at the start of every session and follows it.

## Project in one line

A comprehensive TK–12 curriculum guide for teaching AI at every grade level. The objectives, scope and deliverables live in `SPEC.md`. If `SPEC.md` and this file disagree on *what* to build, `SPEC.md` wins. On *how* we work, this file wins.

## Roles

- **Owner (teacher / curriculum lead):** decides scope, grade-band priorities, standards alignment, tone, and what ships. Has final say on all content.
- **Claude:** drafts, researches, organizes, reviews for consistency, and maintains the repo structure. Proposes and does not decide on pedagogy or policy questions.

## Working rules

1. **Spec first.** No curriculum content gets written until the relevant section of `SPEC.md` is agreed. If a request goes beyond the spec, Claude says so and asks whether to update the spec.
2. **Small, reviewable changes.** One grade band, unit or topic per change. No sweeping rewrites across the repo without asking first.
3. **Ask, don't assume, on judgment calls.** Grade-level placement, sensitive topics (bias, privacy, deepfakes, AI and jobs), and anything touching student data get a question before a draft.
4. **Show drafts early.** Claude shares an outline before writing a full unit so direction can change cheaply.
5. **Commits.** Claude commits directly to `main` — no branches or pull requests. Commit messages say what changed and why in plain language.
6. **Nothing is deleted without approval.** Superseded material is moved to `archive/` unless the owner says to remove it.

## Content standards

- **Age-appropriate.** Language, examples and activities match the grade band (TK–2, 3–5, 6–8, 9–12). Younger bands emphasize unplugged, play-based activities.
- **Accurate and current.** Claims about AI capabilities, tools, laws or policies are checked against sources and cited. Dated facts carry a "last verified" date.
- **Paper trail.** Every source used (research, frameworks, policy, PDFs, web pages) is cited and added to `resources/sources/sources.json`. Openly licensed and public-domain documents are saved in `resources/sources/files/`; copyrighted ones are linked and archived as Wayback Machine snapshots. The `fetch-sources` GitHub workflow does the downloading and archiving, and publishes the Source Library page.
- **Tool-neutral.** Teach concepts, not products. Name AI by **type**, not brand: chat assistant, source-grounded notebook assistant, coding assistant, agentic tool, open-weight model, local model, no-code model trainer, AI-enabled detection tool. When a specific tool is used, note a free or offline alternative. **One exception:** the AI tools page (`resources/ai-tools.md`) names real products, grouped by purpose and use-case, each with a "last verified" date, its age terms and a free or offline option where one exists. Lessons and course repos stay tool-neutral and link to that page for examples.
- **Safe and private by design.** Students use AI tools only through **district-approved, district-provisioned** access (e.g., school-managed accounts set up for students 13–17 under the provider's terms). No activity asks students to create their own accounts, share personal data, or use tools outside their district's policy. Note age requirements (e.g., COPPA, under-13, provider terms for minors) wherever a tool type is used. The guide states best practices for safe AI access; specific safeguards and warnings live in the lesson plans and projects.
- **Inclusive and accessible.** Examples reflect diverse students; materials work with screen readers and printed copies; low-tech/no-device options are provided.
- **Ethics woven in.** Each unit touches on responsible use (bias, fairness, privacy, honesty about AI-generated work), not only a standalone ethics unit.
- **Standards-aligned where practical.** Map to recognized frameworks (e.g., AI4K12 "Five Big Ideas", CSTA) when the spec calls for it.

## Repo conventions

```
/
├── CLAUDE.md          # this file
├── SPEC.md            # objectives, scope, deliverables
├── LICENSE            # MIT
├── README.md          # overview for teachers
├── curriculum/
│   ├── cte/           # CTE pathway AI guide (Phase 1)
│   ├── tk-2/
│   ├── 3-5/
│   ├── 6-8/
│   └── 9-12/
├── resources/         # glossary, rubrics/, stakeholders/, templates, brand/ (logo)
├── site/              # website build: build.mjs, nav.json, pages/, assets/, dist/
├── handoffs/          # prompts that start each phase's chat
└── archive/           # superseded material
```

- Markdown for all curriculum content. File names are lowercase-with-hyphens.
- Each unit file opens with: grade band, duration, learning objectives, materials, standards alignment.
- A shared `resources/glossary.md` defines AI terms once; units link to it rather than redefining.
- Every page on the website is a markdown file in this repo. Markdown files can start with front matter (`title`, `subtitle`, `updated`). New pages get a line in `site/nav.json`; run `node site/build.mjs` to build the site into `site/dist/`.
- **Publishing:** automatic. The Spacefast Space is connected to this repo: every push to `main` deploys `site/dist/` (output directory `site/dist`, no build step on Spacefast). So always run `node site/build.mjs` and commit `site/dist/` together with the markdown change. After pushing, check the new build with `listSpaceBuilds`. If auto-deploy ever fails, the manual fallback is a Spacefast upload: `createUpload`, `importUploadFile` for each file from `https://raw.githubusercontent.com/k0b41t/ai-edu/<commit-sha>/site/dist/<path>`, `completeUpload`, then `publish` with the `spaceId` below.
- **Theme:** sleek, modern dark dashboard. The only decorative color is the Vaporwave gradient, cyan → purple → magenta, used sparingly for accents (top line, logo mark, active nav item, divider). No illustrations, retro or arcade elements unless the owner asks. **Exception (owner, 2026-12-08):** the learning robots appear on the home page (a family row, `family: true` in front matter) and in the header of each grade band's page (`robot: TK-2`, `3-5`, `6-8` or `9-12` in front matter; separate from the PDF tool's `band:` key, so course documents don't show it); `build.mjs` copies the images from `resources/brand/character/web/`. Atkinson Hyperlegible body text and Lexend headings (Bunny Fonts), the same as the class documents (owner, 2026-12-08; Orbitron stays in the PDFs only). Keep every text color at WCAG AA contrast or better.
- **Documents (PDFs for classes):** follow `resources/brand/documents/style-guide.md`. Write each document in markdown, start from its template, and generate the PDF with `resources/brand/documents/tools/md2pdf.py`. Student Guides, Scenarios and Projects are settled, and students always get the PDF; other document types are added to the style guide as they are agreed. A student version sits next to its teacher file as `name-student.md` and `.pdf` (scenarios use a short prefix, such as `s1a-…-student`); a project with its own folder uses `student-guide.md`. The teacher file gains a line at the top linking the PDF.
- **Logo:** source files and usage rules are in `resources/brand/` (see its README). The site uses `logo.svg` for the header and favicon; `build.mjs` copies the logo files into `site/dist/`. Don't redraw or restyle the logo unless the owner asks.
- **Website hosting:** Spacefast Space "AI Education" (`spc_665f172efe5c49a9bd38219f78194f7c`, slug `pacific-nest`, team Om3g4b1u3's Team), live at https://ai-ed.omegabluecs.com/ (primary custom domain; DNS is two A records at GreenGeeks) and https://pacific-nest.space.fast/. Always republish to this Space after changing site content; never create a new Space.

## Working in phases

- Each phase runs in its **own chat**. A new chat starts by reading `CLAUDE.md`, `SPEC.md` and the latest file in `handoffs/`.
- **Side phases** (such as Phase UX-1b, the learning robots, and Phase UX-2, document conversion) pause a main phase. They get their own handoff, and the paused phase restarts from a re-entry note (for example, `handoffs/phase-3-resume.md`), which the side phase updates before it ends.
- **Ending a phase** (do all of these before closing the chat):
  1. Settle or record every open question that affects the next phase in `SPEC.md` § 9.
  2. Update `SPEC.md` (status, phase notes, change log), `site/pages/roadmap.md`, and any other affected docs.
  3. Rebuild and republish the website.
  4. Write `handoffs/phase-N.md`: the prompt that starts the next phase's chat.
  5. Save updated `CLAUDE.md`, `SPEC.md` and the handoff to the claude.ai Project.
- **Related repos:** the owner's course repos (`k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo`, `k0b41t/apsec-course-repo`, `k0b41t/math1-course-repo`) hold course lesson plans and projects. The site build reads them from `../<repo>` locally, so clone all four before building. Phase 3 adds `k0b41t/ecs-course-repo` (Exploring Computer Science, a year-long middle school elective) and a repo for the 12-week grade 7 wheel course (name to be chosen by the owner); the build will read each once its first unit is published. Claude has access to them; follow the same commit rules there.

## Communication

- Keep updates short. Lead with what changed and what needs a decision.
- When Claude is unsure, it says so plainly rather than guessing.
- Open questions are tracked in `SPEC.md` under an "Open questions" section until resolved.

## Session start checklist (for Claude)

1. Read `CLAUDE.md` and `SPEC.md`.
2. Check recent commits and the "Open questions" list.
3. Confirm the goal for this session before editing files.
