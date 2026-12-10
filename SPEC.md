# SPEC.md — AI Education K–12 Curriculum Guide

**Status:** v0.44 — Phase 3 resumed; grade 7 wheel and ECS redesigned as an intern-to-startup pathway (outlines next); Lab Sheet and Handout styles wait for a later side phase (`handoffs/phase-ux-3.md`)
**Last updated:** 2026-12-10

## 1. Purpose

Build a vertically aligned TK–12 AI curriculum guide. Every grade level builds on the one before it, and each step is easy to trace from transitional kindergarten (TK) through graduation.

The guide must be readable and useful to **every stakeholder**: teachers, administrators, students, parents and families, and community/industry partners.

## 2. Design approach: backward design (12 → TK)

We start at graduation and plan backward:

1. **Define the graduate.** What does an AI-literate graduate know, do and value at the end of grade 12?
1. **Set band milestones.** Working down from grade 12: what must be true at the end of grades 8, 5 and 2 for students to reach that graduate profile?
2. **Map the progression.** Lay out a scope and sequence showing how each strand develops band by band.
3. **Then write units.** Lessons are written only after the profiles and scope are agreed (a later phase).

### Grade bands

| Band | Grades | Emphasis |
|---|---|---|
| Early | TK–2 | Unplugged, play-based. Noticing AI, patterns, people vs. machines |
| Elementary | 3–5 | Simple data and rules, how machines "learn", fairness basics |
| Middle | 6–8 | Training data, bias, building simple models, media and deepfakes |
| High | 9–12 | How modern AI works, responsible use, designing AI solutions, careers |

## 3. Two graduate profiles

The guide defines **two separate exit profiles**. The CTE profile is its own track of workforce-focused learning targets, not a layer on top of the general profile, so the two can be built independently.

### 3a. General graduate profile (all students)

Every graduate can understand, use and question AI as a citizen, learner and consumer. This covers how AI works at a conceptual level, using AI tools honestly and effectively, checking AI output, recognizing bias and misinformation, protecting privacy, and judging AI's effects on society.

**No overlap with the CTE profile.** The general profile covers AI for every student as a learner and citizen, with no workplace targets. CTE students are students too, so they meet the general profile; the CTE profile adds only what future employees need to use AI in ICT careers. General students do not need the CTE targets.

### 3b. CTE graduate profile (workforce-ready)

For students in Career Technical Education pathways. These graduates can apply AI tools to real workplace tasks in their industry sector, meet professional and ethical standards for AI use on the job, evaluate AI tools for a workplace need, and explain how AI is changing roles in their field.

**First sector: Information and Communication Technologies (ICT) → Digital Technology.** California is updating its CTE Model Curriculum Standards to align with the Advance CTE National Career Clusters, and the ICT sector becomes the **Digital Technology** career cluster. The profile is written for Digital Technology and maps to the current ICT standards in the meantime. When the new Digital Technology standards are adopted, we update the mapping.

Current ICT pathways for reference: Information Support and Services; Software and Systems Development; Games and Simulation; Networking.

**Lead pathway: the combined Systems + Networking pathway.** The guide is planned for this pathway as it will run starting next school year, since that is when the guide will first be used. (Before the merge, the school ran two pathways: Exploring CS → AP CSP, and AP Networking → AP Cybersecurity.)

| Course | Typical grade | Window |
|---|---|---|
| AP Computer Science Principles | 9 or 10 | 9–10 |
| AP Networking | 10 or 11 | 10–11 |
| AP Cybersecurity | 11 or 12 | 11–12 |

**Course sequence:** the AI targets build from AP CSP to AP Networking to AP Cybersecurity. Exception: with the owner's approval, a student who has already shown the needed skills may skip AP Networking and go straight to AP Cybersecurity.

**AI tool access:** courses use AI tools the district approves and provisions; the school is currently piloting a chat assistant and a source-grounded notebook assistant with students. The guide names AI by type (chat, notebook, coding, agentic, open-weight, local), not by product, and states best practices for safe access.

**Built-in flexibility:** students can take each course in either of two grades. AP students carry a heavy junior year and handle it differently, so the pathway does not assume a fixed grade for any course. This shapes the design:

- AI outcomes for the CTE profile are tied to **courses, not grade levels**.
- CTE learning targets are **self-contained**. They don't assume any general AI literacy instruction, so the pathway works whether or not students have had it.
- Course outcomes stand on their own, so a student taking AP Networking in grade 10 or 11 gets the same experience.

The CTE profile's "I can…" statements are mapped to these three courses, so each course has clear AI outcomes and the sequence builds toward the CTE profile. Exploring CS is kept in view as an on-ramp for the general profile. Other ICT pathways (Information Support and Services, Games and Simulation) may follow later.

Other CTE sectors may follow in later versions.

Both profiles are written as clear "I can…" statements. Each statement also gets a plain-language version for families.

## 4. Frameworks and research base

The curriculum aligns primarily to **AI4K12's Five Big Ideas**. Current research and policy also inform it:

- **AI4K12 Five Big Ideas** (primary alignment): Perception; Representation & Reasoning; Learning; Natural Interaction; Societal Impact.
- **OECD / European Commission AILit Framework** (final, June 2026): *Empowering Learners for the Age of AI*, an international reference for primary and secondary AI literacy. Four domains: Engage with AI, Create with AI, Manage AI, Shape AI (19 competences).
- **UNESCO AI Competency Framework for Students** (2024): 12 competencies across four dimensions (human-centred mindset, ethics of AI, AI techniques and applications, AI system design) at three levels (Understand, Apply, Create).
- **CSTA PK–12 Computer Science Standards** (2026 revision, released July 2026), which integrate AI, informed by the CSTA/AI4K12 *AI Learning Priorities for All K–12 Students* (2025).
- **College Board course frameworks** (Phase 1): each course's AI targets are mapped to and taught within its College Board requirements: AP CSP (redesigned, effective fall 2027), AP Networking (national launch 2027–28) and AP Cybersecurity (effective fall 2026).
- **NIST cybersecurity workforce and AI sources** (Phase 1): the NICE Workforce Framework's AI Security Competency Area and the draft NIST Cyber AI Profile (IR 8596).
- **California CTE standards:** current ICT Model Curriculum Standards, and the Digital Technology career cluster standards now being developed by CDE.
- **California Common Core State Standards for Mathematics** (Phase 2): the Integrated Math 1 content standards and the Standards for Mathematical Practice, for the integrated math AI lessons.
- **California context:** AB 2876 (AI literacy in state curriculum frameworks), CDE AI guidance (Dec 2025), the CDE model AI policy (June 2026), AB 1159 (2026, limits on using student data to train AI) and SB 1119 (2026, "Adam's Law", child safety for companion chatbots). Brookings' *Redesigning California's education systems for an AI world* (Nov 2026) is registered for the Phase 2 rationale.

Each framework claim in the guide cites its source and carries a "last verified" date. Every source is also recorded in the **Source Library** (`resources/sources/`): openly licensed documents are saved in the repo and every source gets a permanent web-archive snapshot, so decision makers can follow the paper trail.

**Living research base.** AI and the research on teaching it change quickly. The frameworks above are a starting point, not a fixed list:

- New research, frameworks or policy that would change an outcome is flagged to the owner and adopted if agreed.
- Sources are re-checked at the start of each phase, and "last verified" dates are updated.
- When research changes an outcome, the change and its source are recorded in the change log.

## 5. Delivery model: both integrated and standalone

- **Integrated:** short AI lessons embedded in ELA, math, science, history–social science and the arts, in every grade.
- **Standalone:** dedicated AI units in upper grades, plus pathway-specific modules for CTE.

The scope and sequence shows, for each milestone, where it is taught (which subject or standalone unit).

## 6. Build order and deliverables

The design still runs backward from grade 12, and the build order follows the owner's teaching load, starting where the guide can be used first.

### Phase 0 — Foundation and website

Before any guide content is built, everything gets a home:

- **Website:** every document is published to a public website hosted on Spacefast at https://ai-ed.omegabluecs.com/.
- **Status: complete (2026-12-05).** Repo, website, custom domain, theme and logo are in place; see `handoffs/phase-1.md` for the handoff.
- **Style:** Medium-style article pages (clean, readable, single column) with a left navigation panel that groups pages by phase. On phones, the panel opens from a menu button.
- **Single source:** the markdown files in this repo are the source for the site. `site/build.mjs` turns them into web pages, and `site/nav.json` sets the order of the left panel. Adding a page means writing markdown and adding one line to `nav.json`.

### Phase 1 — CTE pathway AI guide (first priority)

The AI guide for the combined Digital Technology pathway: AP CSP → AP Networking → AP Cybersecurity.

**Order of work:** (1) outline the CTE graduate profile and per-course AI targets for the owner to review, (2) write them in full with rationale and rubrics, (3) write the administrator approval brief that summarizes them.

**Course repositories:** the owner's course repos (`k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo`, `k0b41t/apsec-course-repo`) are available to Claude. Phase 1 sets the AI targets only; the courses themselves are overhauled in Phase 1B. **What vs. how:** this repo (`ai-edu`) holds what is taught, why and how it is assessed (profile, targets, rationale, rubrics, scope and sequence). The course repos hold how it is taught.

**Status: complete (2026-12-05).** 8 graduate profile statements (P1–P8) and 20 course targets (CSP-1–7, NET-1–6, SEC-1–7), each mapped to its College Board framework and labeled CB (required) or EXT (pathway extension): 16 draw on College Board requirements, 4 are extensions. All published on the website.

| Deliverable | Location |
|---|---|
| CTE graduate profile | `curriculum/cte/graduate-profile-cte.md` |
| AI targets per course | `curriculum/cte/ap-csp.md`, `ap-networking.md`, `ap-cybersecurity.md` |
| Pathway scope and sequence | `curriculum/cte/scope-and-sequence.md` |
| Rationale with citations | `curriculum/cte/rationale.md` |
| Rubrics (four levels per target) | `resources/rubrics/cte/` |
| AI tool access best practices | `curriculum/cte/ai-tool-access.md` |
| Administrator approval brief | `resources/stakeholders/admin-brief-cte.md` |
| Glossary (started) | `resources/glossary.md` |
| Source Library | `resources/sources/` (register, saved copies, snapshots) |
| Approved outline (archived) | `archive/phase-1/outline-cte-targets.md` |

### Phase 1B — Course curriculum overhaul

Runs right after Phase 1, once the AI targets and rubrics are approved. Each course repo gets a **full course overhaul**: every unit, AI and non-AI, with the Phase 1 AI targets woven in.

| Repo | Holds |
|---|---|
| `ai-edu` | What is taught, why and how it is assessed: CTE profile, course targets, rationale, rubrics, scope and sequence |
| `k0b41t/apcsp-course-repo` | The full AP CSP course: units, lessons, labs, projects, handouts |
| `k0b41t/apnet-course-repo` | The full AP Networking course |
| `k0b41t/apsec-course-repo` | The full AP Cybersecurity course |

Lessons in the course repos tag the AI target IDs they teach and link back to the target and rubric in `ai-edu`, rather than copying them.

**Status: complete (2026-12-06).** All three courses were rebuilt in full and approved by the owner. Every College Board topic and every AI target is mapped in each course's `course-guide/standards-map.md`. The courses are published on the website as course sections, built from the course repos.

| Course | Repo | Contents |
|---|---|---|
| AP CSP | `k0b41t/apcsp-course-repo` | Units 1–5 (Unit 5 after the AP Exam), the AI Create Project, course guide (pacing, standards map, College Board resources, AI in this course, templates); Python; about 171 days |
| AP Networking | `k0b41t/apnet-course-repo` | Units 1–4, lab safety and setup, the skip check (NET-1 to NET-5), handouts (troubleshooting log, AI-use log, redaction checklist); MikroTik and RouterOS labs; about 175 days |
| AP Cybersecurity | `k0b41t/apsec-course-repo` | Units 1–5, Unit 6 after the AP Exam (SEC-6, SEC-7, capstone), attack-lab safety, lab platform, handouts; tested Python lab tools, including a mock vulnerable AI app for the SEC-3 prompt-injection lab; about 169 days plus buffer |
| Approved outlines (archived) | `ai-edu` | `archive/phase-1b/outline-apcsp-course.md`, `outline-apnet-course.md`, `outline-apsec-course.md` |

### Phase 2 — High school AI education (second priority)

AI literacy for all 9–12 students, with math as the first subject for integrated lessons.

**Order of work:** (1) outline the general graduate profile for the owner to review, (2) write and approve the profile, (3) derive the grade 9–12 milestones from it, (4) write the integrated math lessons.

**First math course: Integrated Math 1.** It is the course nearly every 9th grader takes, so the lessons reach every student. The lessons map to the CA CCSS for Mathematics (Integrated Math 1 content standards and the Standards for Mathematical Practice) alongside AI4K12, AILit and UNESCO. Following the Phase 1B split, `ai-edu` holds what is taught, why and how it is assessed (the math AI targets, rationale and rubrics), and the new course repo `k0b41t/math1-course-repo` holds the lessons. The course is published on the website as a course section, like the AP courses.

| Deliverable | Location |
|---|---|
| General graduate profile | `curriculum/graduate-profile-general.md` |
| Grade 9–12 milestones | `curriculum/milestones.md` |
| Integrated Math 1 AI targets, rationale and rubrics | `curriculum/9-12/math/`, `resources/rubrics/9-12/math/` |
| The full Integrated Math 1 course, with AI lessons woven in | `k0b41t/math1-course-repo` |
| Administrator brief (with the four purposes for AI in a school), family guide, student guide | `resources/stakeholders/admin-brief-general.md`, `family-guide-general.md`, `student-guide-general.md` |
| AI tools by purpose and use-case | `resources/ai-tools.md` |

**General graduate profile: approved and published (2026-12-06).** Eight statements, G1–G8, mapped to AI4K12, all 19 AILit competences and UNESCO's student competencies. G6 includes healthy chatbot use; deepfakes are taught as detection and harms only. Approved outline archived in `archive/phase-2/outline-graduate-profile-general.md`. Rationale (`curriculum/rationale-general.md`) and four-level rubrics (`resources/rubrics/general.md`) published 2026-12-06; the rationale records that AI literacy is integrated into subjects, not a separate course.

**Grade 9–12 milestones: published (2026-12-06).** 24 milestones in `curriculum/milestones.md`: three checkpoints per statement (end of grades 9, 10 and 12; grades 11–12 share one), with the end-of-grade-12 milestone matching Proficient in the rubric. Integrated Math 1, 2 and 3 carry the high school milestones, including G6; other subjects are listed as suggested homes. Approved outline archived in `archive/phase-2/outline-milestones.md`.

**Status: complete (2026-12-06).** All Phase 2 deliverables are published and approved by the owner. Integrated Math 1 is written in full (six units, about 157 days; every Mathematics I standard and M1 target mapped; assessment blueprints for Omega Assessment). Integrated Math 2 and 3, which carry the grade 10 and grade 12 milestones, are not yet built (§ 9 item 8).

### Phase 3 — Grades 8 down to TK

Work backward band by band: 6–8, then 3–5, then TK–2. Each band gets milestones and a scope and sequence that lead into the band above.

**Setup (settled 2026-12-07).**

- **Band order:** 6–8, then 3–5, then TK–2. Each band's milestones are approved by the owner before its lessons are written, as in Phase 2.
- **Grades 6–8 have two routes,** because middle schools in the district may use either one:
  - **Math 6, 7 and 8** carry the milestones in every school, including schools that offer ECS. Their AI lessons live in this repo under `curriculum/6-8/` and slot into any adopted math program; there is no full-course rewrite.
  - **Exploring Computer Science (ECS)**, a grade 8 elective, in its own course repo `k0b41t/ecs-course-repo`, built like the other course repos (whole course, AI and non-AI). It carries all eight end-of-grade-8 milestones and goes deeper. ECS is moving out of the district's high schools, so the course is an AI-integrated version of the owner's own ECS course, adapted over eight years of teaching it. The original course hub was archived there on 2026-12-07.
  - **Checkpoints:** end of grades 6, 7 and 8. The end-of-grade-8 milestone matches Proficient on one grade 6–8 rubric per statement, the same rubric whether a student got there through three years of math or the one-year ECS elective.
  - **Model training:** a teacher demonstration in math. In ECS, students may train small models in a no-account browser tool that trains on the device, using objects, drawings or sounds, never students' faces or voices.
  - Privacy, safety and healthy chatbot use (G6 topics) stay in advisory or health time.
- **Students under 13:** every AI activity works as an unplugged activity or a teacher demonstration. Students use AI hands-on only with tools the district provisions for under-13 use under COPPA, and every such activity has a no-AI alternative.
- **Standards:** Phase 3 milestones and lessons map to specific CSTA 2026 standard IDs, alongside AI4K12, AILit and UNESCO. Grades 9–12 stay at the framework level for now.
- **Open source first (owner, 2026-12-10):** courses use open-source tools whenever a comparable one exists (for example, Inkscape for vector design and GIMP for image editing), within the under-13 rules.

**Grade 6–8 milestones: approved and published (2026-12-07).** 24 milestones in `curriculum/6-8/milestones.md` (three checkpoints per statement), mapped to CSTA 2026 middle school standard IDs and the CA CCSS for Mathematics, grades 6–8. One four-level rubric per statement in `resources/rubrics/6-8/general.md`, Proficient at the end of grade 8. Approved outline archived in `archive/phase-3/outline-milestones-6-8.md`.

**ECS course and AI Unit: outlined and approved (2026-12-07); ECS redesign approved 2026-12-10 (see "Grade 7 wheel and ECS redesign" below).** The ECS parts of this outline are being replaced; the AI Unit (Teach an AI) stays. The outline is archived in `archive/phase-3/outline-ecs-and-ai-unit.md`. Its robot is Jank (Phase UX-1a); its art and the unit name, **Teach an AI**, were settled in Phase UX-1b (2026-12-08).

- **ECS follows the owner's project-based course** and the owner's ECS pacing guide (topics and hours; the guide itself is not copied into any repo). It is written for a middle school teacher who may be new to these tools: step-by-step teacher guides, a first-time setup guide for each tool, and printable materials.
- **Order (about 170 hours):** Semester 1: (1) Portfolio Website, (2) PC Hardware and Productivity (three spreadsheet builds; Build 3 is a graphic designer's $5,000 workstation presented with slides), (3) Cybersecurity, Cyber Hygiene and CyberPatriot. Semester 2: (4) Python (an image-filter app), (5) the AI Unit, (6) Robotics with Barobo robots and RoboBlocky for the district's CSTEM Challenge. The pacing guide's Problem Solving and Data Analysis units are not separate units; their AI-related ideas move into Python, the PC builds and the AI Unit.
- **Tools:** Google Sites for the portfolio (GitHub requires users to be 13 or older); CodeHS for HTML/CSS and Python, for ease of use; the district's office suite; RoboBlocky.
- **Cybersecurity and CyberPatriot:** an in-class introduction, with an optional Middle School Division team. The unit carries a note that the owner added it to align with the high school Digital Technology pathway, not as a research-based recommendation.
- **The AI Unit** is a three-week (about 15 sessions), project-based unit in `curriculum/6-8/ai-unit/`, course-neutral, so it works as ECS Unit 5 and as a stand-alone wheel elective for mixed grades 6–8. It is designed for students under 13 and can run with one teacher computer and a projector, or fully unplugged. Students train, test and retrain a small model with objects, drawings or sounds, write a model card, decide whether the school should use it, and present. Robotics gives up about a week and a half in ECS to make room for it.
- **Theme:** a robot-pet character that students "teach," kept clearly a machine (no feelings, no chatting, no friend role) so it supports, rather than blurs, the G6 lesson that a chatbot is not a friend. The unit is named "Teach an AI" and its robot is Jank (art approved in Phase UX-1b).
- **Lab companies (owner, 2026-12-08):** ECS's cybersecurity unit uses the same made-up companies as AP Cybersecurity, **Snapgram** and, for brick-and-mortar store cases, **WorstBuy** (rules in `apsec-course-repo/course-guide/lab-company.md`), so students meet them before high school.

**Grade 7 wheel (added 2026-12-08).** Phase 3 builds two middle school CTE courses: the year-long **ECS** elective (above) and a new **12-week wheel course for grade 7**. The wheel is one of three spokes 7th graders rotate through (the others are woodshop and animatronics), and the owner has a free hand with its content.

- **Goal:** AI-related and very fun: hands-on, engaging, and a good preparation for ECS.
- **Home:** its own course repo, named by the owner after discussion. Built like the other course repos and published as its own course section.
- **Process:** start by brainstorming many ideas with the owner, then narrow them by age (most 7th graders are 12, so the under-13 rules apply: unplugged activities, teacher demonstrations, and hands-on AI only with district tools provisioned for under-13 use, always with a no-AI alternative), by resources (equipment, budget, room, devices), and by the limits the owner calls the "walls" (district policy, safety, privacy). The narrowed list becomes an outline the owner approves before any lessons are written.
- **Fit:** it carries grade 7 milestones (`curriculum/6-8/milestones.md`) and leads into ECS. How it relates to the Teach an AI unit (shared activities or entirely separate) is decided during the brainstorm.

**Grade 7 wheel and ECS redesign (approved by the owner, 2026-12-10).** The brainstorm led to one pathway from grade 7 to AP CSP. The owner may redo parts or all of ECS so that grade 7 → grade 8 ECS → AP CSP lines up. New outlines for both courses come to the owner for approval before any lessons are written.

- **The wheel is a feeder.** It is a 12-week elective rotation (the school's wheel lets students take three electives a year instead of two). About 90 students a year come through in three rotations of about 30; the goal is about 30 choosing grade 8 ECS, then AP CSP. All three rotations are designed the same.
- **Grade 7: interns.** Students intern at an established robot company, rotating through its departments (engineering, software, AI, security, design) and earning certifications. Working design, "the Factory," built on the owner's Barobo Linkbots (30+) and RoboBlocky, with Arduino as a stretch: Unbox → Kernel (shell and rule-based moves) → Game brain (a cups-and-beads learner against a rule-coded strategy) → Sorting brain (decision trees) → Safety check (Snapgram) → Challenge prep (RoboPlay-style missions with graphed test data) → Model card and showcase page → Challenge day, showcase and retirement (export, then wipe). Every stage has a floor (template and starter code), a Proficient target and a stretch, with scaffolds as needed, and every stage previews an ECS unit. Teach an AI is not reused in the wheel.
- **Grade 8 ECS: founders.** Each group launches its own robot company, and every unit builds toward launch day: brand and website (from templates), parts design (graphic design), equip the studio (PC hardware; Build 3 is the design department's $5,000 workstation), the generator (a custom Bot Builder per group in Python; the image-filter app makes product imagery), security review (cybersecurity and CyberPatriot, with the Snapgram and WorstBuy rules), the product's brain (Teach an AI; the model card is the product spec sheet), prototype (robotics and Arduino), and launch day (a pitch to a panel, with an AI disclosure). Students use industry vocabulary (objectives, specs, functions, deliverables, project guides, sprints, Kanban) and departments rather than "CEO" roles. Each unit's deliverable carries its CS or AI standard, roles rotate, and every student is scored individually.
- **The grade 6–8 robot becomes the platform.** Companies build on one reference robot and name and brand their own products, so the band's robot is renamed to suit a solid base to build on (§ 9).
- **Recommended limits ("walls"), for the owner to confirm with the charter's director:** no class license until the vendor signs a California Student Data Privacy Agreement (Ed Code 49073.1); school-authorized accounts only, never student-created ones (COPPA); a written vendor promise of no AI training on student data (AB 1159, from January 1, 2027); the principal's written consent for any tool that uses a microphone or camera (Ed Code 51512), and never faces or voices; no student chatbots or image generators, only teacher demonstrations; ANSI eye protection and a hazard sheet on build days (Ed Code 32030–32034), no opening batteries, and e-waste through facilities; a family letter each rotation listing the tools and the data they keep. The charter follows the same laws as a district; its own board adopts the policies.

### Phase UX-1a — Character design and document style (side phase, complete 2026-12-08)

Phase 3 pauses after the ECS and AI Unit outlines so the guide's learning-robot character can be designed in its own chat, then Phase 3 resumes. Started 2026-12-07 as "Phase X" and renamed Phase UX-1 on 2026-12-08, when it took on a uniform document style (Student Guides first, then rules for all documents). Handoff in `handoffs/phase-ux-1.md`, re-entry note in `handoffs/phase-3-resume.md`. **Closed 2026-12-08 as Phase UX-1a;** the remaining character work moved to Phase UX-1b and the document conversion to Phase UX-2 (below).

- **Deliverables:** the character's name; personality rules (a machine that learns from examples, never a friend or companion); the look and a style that fits the site theme and prints well in black and white; a reference sheet (views, a few poses such as learning, confused, sorting and retrained) simple enough for teachers and students to draw; versions for TK–2 through grade 8; the AI Unit's final name; where the character appears (classroom materials only, or also the website, which would be an exception to the no-illustrations rule); and how far it reaches (TK–8 with a high school callback was suggested, not decided).
- **Art:** concept sketches may be explored by the owner in an image generator (Midjourney's terms require users to be 13 or older, so students don't use it). Under current U.S. Copyright Office guidance, purely AI-generated images generally can't be copyrighted, which is why original vector art was planned. **Changed 2026-12-07:** the owner chose to build the final art from their own image-generator pictures instead (background removed, split into parts and posed; see below). Check the guidance again when the art is final.
- "Cog," a gear-themed name, was considered and set aside because the owner wants a richer design than a gear.

**Decisions so far (2026-12-07)**

- **Reach: TK–12, as a core thread.** Not a single mascot: a family of learning robots, one per grade band, named for the band and numbered by grade: **Blip** (TK–2), **Ping** (3–5), **Jank** (6–8), **Proto** (9–12). Names get more playful-to-technical with age. Jank is always written with its number (Jank 6); never "Janky," and prompts and materials never reference other characters, brands or artists. "Glitch" was set aside because an existing kids' coding app uses it for a character.
- **A new robot every year.** Each grade gets a new "kernel" with more built-in features; the teacher's demo robot is the same kernel plus a few additions. Students keep a bot about as long as a phone, so attachment has nowhere to build. What carries forward is the student's own work: their instructions, best examples and notes, kept in one portable file (a picture card in TK–2, a model card in 6–8, a config file in a repo in 9–12). Upgrade day is a lesson in moving instructions to a new model and comparing models.
- **End-of-year retirement** (grade 3 and up): students export their file, then wipe the bot, so deleting data is a deliberate step.
- **High school:** students start from a small open-weight model and add to it (base plus layers, like forking a repo or a container image), up to small bots that scan lab machines for vulnerabilities in AP Cybersecurity, inside the existing attack-lab rules. Adding this to the finished AP courses is a later, separate pass.
- **Look: one family, growing up.** Every robot is a screen-faced machine with a cyan rim light on one side and magenta on the other. Blip is a basic monitor on peg legs with one antenna; Proto is the same body plan with every input and output upgraded (sensor array, mic grilles, ports, hover instead of legs). Ping and Jank sit between them. **Faces:** only Proto shows eyes on its screen; Blip, Ping and Jank show icons only.
- **Art:** built from the owner's image-generator pictures, cut into parts and posed so every pose is the same robot. Blip (confused, learning, sorting, retrained) and Proto (ready, scanning, error, upgraded) are approved and saved in `resources/brand/character/`. Ping and Jank are next.
- **Document style (Student Guides, 2026-12-08):** written in markdown and generated as PDFs with `resources/brand/documents/tools/md2pdf.py`; rules in `resources/brand/documents/style-guide.md`, with a template. Screen-first US Letter with 0.375 in side margins; a Night title bar with the logo tile, an Orbitron title and the band's robot; a cyan mission box first; Lexend headings with a gradient heading rule; 12 pt Atkinson Hyperlegible body, nothing below 9 pt; JetBrains Mono code; lavender tips, pink heads-ups; tables with striped rows; scoring tables with a cyan-to-purple header and the guide's levels (Beginning, Developing, Proficient, Advanced); fillable reflection boxes. A Student Guide states goals, rules, checkpoints and scoring and never walks through steps; the teacher guide holds the walkthrough. The fonts are the official open-license files. The gradient logo mark's crossbar fix was approved the same day.
- **Bot Builder:** a set of 24 Proto parts (heads, bodies, bases) and a 3-period team project built from them, in `k0b41t/apcsp-course-repo` (`projects/bot-builder/`). The owner will first teach it to ECS students learning Kanban.

### Phase UX-1b — Finish the learning robots (side phase, complete 2026-12-08)

Ping and Jank art (from the owner's image-generator pictures, cut and posed like Blip and Proto), their marks in the document title bar, the character guide and reference sheet, Blip's TK and K version labels, the AI Unit's final name, and whether the robots appear on the website. Handoff: `handoffs/phase-ux-1b.md`. Phase 3 resumes after it.

**Decisions (2026-12-08)**

- **Ping (3–5)** approved: cut from the owner's image and posed as ping, learning, sorting and retrained, with dark screen icons like Blip's. **Jank (6–8)** approved from the owner's working image: v1 (a wrong guess with a low-confidence label), listening, testing and v2, with light icons on its blue screen. Jank's working image has a whip antenna and no dish; more Jank art comes in later phases. Art in `resources/brand/character/`.
- **Same brain, different shells:** within a band, each grade's robot has a slightly different shell (Ping 3, 4 and 5 differ a little), while the brain (what the student taught it: instructions, examples, later the model card) carries into the new shell. The owner's modular sprite sheets draw the shell, sensors and legs or treads as separate parts, each grade adding or swapping one, and each robot gets the same 8 screen states (icons for Blip, Ping and Jank; faces for Proto only). Parts are saved with their version in the name (`ping-4-shell.png`) with connection points, as Bot Builder's are.
- **Blip's versions:** Blip TK, Blip K, Blip 1, Blip 2.
- **Titles on paper:** a document's title bar shows the band's robot with only the grade band under it ("GRADES 6–8"), never its name; names are used in labs and documentation where needed. Ping and Jank added to the PDF tool.
- **AI Unit name:** Teach an AI.
- **Website:** the robots appear on the home page (the family) and in each grade band page's header, an exception to the no-illustrations rule.
- **Character guide** (`resources/brand/character/README.md`) and **reference sheet** approved: personality rules (a machine that learns from examples, never a friend; "Does it know you?" is always no), do's and don'ts, how lessons talk about each robot, the 8 screen states, parts and file naming, and a whiteboard drawing guide. The owner may revise them in a later pass.
- Still open, carried to Phase UX-2 (§ 9 item 7): styles for other document types and whether the website adopts the document fonts.

### Phase UX-2 — Convert course documents to the new style (side phase, complete 2026-12-08)

Student documents, always shared as PDFs, for the course scenarios and projects, one course at a time with owner review. Student versions state goals and limits; steps stay in the teacher versions. Handoff: `handoffs/phase-ux-2.md`.

**Converted (2026-12-08)**

- **AP Networking, 4 Scenarios:** S1A - The Sluggish Laptop, S2A - Lab Down Mid-Class, S3A - Game Day Network (with made-up event details), S4A - Grocery Downtime. Each has a made-up organization.
- **AP Cybersecurity, 4 Scenarios and the capstone:** S2A - Snapgram Labs; S3, S4 and S5, each one document listing its College Board cases with made-up organizations; the capstone as a Project ("Secure It, End to End"). Attack-lab safety rules are in a Heads up box in each.
- **AP CSP, 4 Projects:** the Unit 1 mini app, the Unit 2 paired build, the Unit 3 practice project, and the AI Create Project's student guide, restyled as a Project and checked against its README and teacher notes (the earlier guide is in the course repo's `archive/`).
- **Integrated Math 1, 1 Project:** the data and AI project.

**Decisions (2026-12-08)**

- **Naming:** a student version sits next to its teacher file as `name-student.md` and `.pdf`; scenarios use a short prefix (`s1a-…-student`); a project in its own folder uses `student-guide.md`. The teacher file gains a Student version line linking the PDF.
- **Titles:** scenario titles start with their code ("S1A - The Sluggish Laptop"); titles are kept to about 22 characters by hand so they clear the robot (no automatic shrinking).
- **Scoring:** each student document has a full four-level scoring table; rows that score an AI target follow that target's rubric.
- **Lab companies (AP Cybersecurity):** **Snapgram**, a made-up photo- and video-sharing company, is the default for scenarios, projects and labs; **WorstBuy**, a made-up electronics store chain, is used for brick-and-mortar store cases. College Board cases that neither fits keep their setting with a made-up name. Rules and the name check are in `apsec-course-repo/course-guide/lab-company.md`. Names rejected for conflicts: Evil Corp (a fictional TV brand and a real sanctioned cybercrime group), ClipClop (an existing trademark for educational materials), MeTube (a real video platform and app), FaceTube (a real adult face-swap app).
- **Choose-one scenarios:** AP Cybersecurity Scenarios 3–5 are one student document per unit; each case keeps its own setting with a made-up name.
- **Capstone:** teams secure Snapgram, or WorstBuy if they want a store (this replaces choosing an organization from Lesson 6.2).
- **Website fonts:** the site's headings changed from Space Grotesk to Lexend, so the site and the PDFs share Lexend and Atkinson Hyperlegible; Orbitron stays in the PDFs.

**Left for later:** a Lab Sheet type (labs and math activities: numbered steps, safety notes, a results table; some labs are tools or teacher setup and need no student version) and a Handout type (logs, checklists, reference cards), each agreed with the owner and added to the style guide with a template before converting (handoff `handoffs/phase-ux-3.md`). Possible extras the owner has not asked for yet: a made-up evidence packet for AP Networking S4A, and Snapgram versions of the College Board materials teachers hand out.

### Built alongside every phase

These are produced with each phase, not saved for the end:

- **Rationale:** why each outcome is included, with citations to research and policy.
- **Rubrics:** for assessing each outcome. They live in `resources/rubrics/`.
- **Stakeholder documents:** an administrator approval brief first, then short, cited documents for administrators, families and students. They explain what is being taught, why, and how AI is used safely. They live in `resources/stakeholders/`.
- **Glossary:** `resources/glossary.md`, grown as terms are introduced.

**Not in scope for now:** teacher PD materials.

## 7. Accessibility for all stakeholders

**First audience: the CTE administrator.** She approves the guide before it is adopted, so each phase starts with an administrator-facing approval brief: what is being taught, why (with citations), how it is assessed, and how student safety and privacy are protected. Documents for teachers, students and families follow.


- Plain language first; technical terms link to the glossary.
- Each major document opens with a short "What this means for…" summary for students, families and administrators.
- Works in print, on phones and with screen readers.
- Translation-ready (simple sentences, no idioms); Spanish is a likely first translation.
- **Open source:** the guide is public and released under the MIT License (see `LICENSE`), so any school can use and adapt it.

## 8. Success criteria for v1

- A parent can read the general graduate profile and understand what their child will learn.
- A teacher can find their grade and see what students should already know, what to teach now, and what comes next.
- Every grade 12 outcome traces back to TK–2 foundations in the scope and sequence (once Phase 3 is complete).
- Every outcome has a written rationale with citations and a rubric.
- Every outcome maps to at least one AI4K12 Big Idea.

## 9. Open questions

1. **Administrator approval (owner action):** the owner presents the approval briefs: the CTE brief (`resources/stakeholders/admin-brief-cte.md`) and the Phase 2 brief (`resources/stakeholders/admin-brief-general.md`). Neither presented yet (checked 2026-12-07). Any changes requested are made in the targets first, then carried into the course lessons.
2. **Final AP CSP Course and Exam Description (spring 2027):** re-verify CSP topic and practice codes against the final CED, and read the required AI labs and AI Create Project rules, which the fall 2027 preview did not include. The approved text-based language list is due summer 2027. Also check CSP-1's College Board codes: it cites LO 1.3.A, which in the preview covers the human decisions behind AI tools, while the target's rule-based vs. trained and probabilistic content matches 4.5.A/4.5.B and practice 5.E. Course lessons follow the preview's exam pseudocode (zero-based lists, `=` assignment, lowercase `and`/`or`/`not`, `procedure`, `return`, `random(a, b)`); recheck it against the final reference sheet.
3. **Saving California documents:** CDE documents are linked and archived, not saved as copies, because their reuse terms were not confirmed. The owner may decide to save copies.
4. **Source Library gaps:** some newer sources (CSTA 2026 standards and AI priorities, NICE v2.1.0 changes, the NIST AI workforce post, MikroTik CHR licensing) have no Wayback snapshot yet; check the next `fetch-sources` run.
5. **Watch list:** the final NIST Cyber AI Profile (still a preliminary draft as of 2026-12-07); California Digital Technology standards (Phase Three, State Board approval proposed November 2027 per CDE's page last reviewed 2026-09-22), which will need a new mapping; any revision of the California mathematics framework under AB 2876 (none started as of 2026-12-07); SB 1119 (in force January 1, 2027, most requirements July 1, 2027); follow-up to CDE's AI legislative report, which was posted in November 2026 with six recommendations to the Legislature, including statewide K–12 AI literacy standards and stronger student data privacy protections. Its Recommendation 4 asks the CDE to develop statewide K–12 AI literacy standards and grade-span learning progressions (how AI works, data and algorithms, bias and fairness, privacy, academic integrity, responsible use, human judgment, workforce implications, societal impacts); G1–G8 already cover each area. If the state adopts them, map the guide to them.
6. **Instructional materials adoption (watch):** the district is adopting new math materials for next year. Once a program is chosen, add its sections by topic to the Integrated Math 1 lessons and check the unit order.
7. **Document styles (later side phase):** Lab Sheet and Handout styles, then teacher guides and family and administrator documents. Agree each style with the owner before converting (`handoffs/phase-ux-3.md`). The website-fonts part was settled in Phase UX-2.
8. **Grade 7 wheel and ECS (Phase 3):** the wheel's course and repo names; the grade 6–8 robot's new name (Kern recommended, Rig as runner-up; trademark check after the pick; renaming updates the character guide, art file names, the PDF tool and this spec); whether the 80-minute blocks meet daily or every other day; an ECS preview day, since elective sign-ups come late in the year; whether RoboBlocky accounts for students under 13 are covered by a privacy agreement; overlap with the animatronics spoke; and whether the mixed grade 6–8 Teach an AI wheel is still wanted.

### Resolved

- **Course document conversion and website fonts (Phase UX-2):** the course scenarios and projects have student PDFs (naming `name-student.md`/`.pdf`, scenario codes in titles, full scoring tables); AP Cybersecurity's lab companies are Snapgram and WorstBuy; the website's headings use Lexend, like the PDFs. (2026-12-08)
- **Learning robots (Phase UX-1b):** Ping and Jank art and poses approved; Blip's versions are Blip TK, Blip K, Blip 1 and Blip 2; the AI Unit keeps the name **Teach an AI**; the robots appear on the website's home page and on each grade band's page (an exception to the no-illustrations rule, recorded in `CLAUDE.md`); titles on paper show only the grade band, never the robot's name; the character guide, reference sheet and 8 screen states are approved, open to a later pass by the owner. (2026-12-08)
- **Phase 3 setup:** band order 6–8, then 3–5, then TK–2, with each band's milestones approved before its lessons. Grades 6–8 have two routes: AI lessons for Math 6, 7 and 8 in `curriculum/6-8/`, and the Exploring Computer Science elective in `k0b41t/ecs-course-repo`, rebuilt from existing ECS curricula with AI integrated. Students under 13 get unplugged activities and teacher demonstrations; hands-on use only with district-provisioned tools built for under-13 use under COPPA, always with a no-AI alternative. G6 topics stay in advisory or health time. (2026-12-07)
- **CSTA 2026 standard IDs:** Phase 3 milestones and lessons map to specific CSTA 2026 standard IDs; grades 9–12 stay at the framework level for now. (2026-12-07)
- **Integrated Math 2 and 3:** built after Phase 3, as the next phase. (2026-12-07)
- **AI tools page upkeep:** `resources/ai-tools.md` is re-verified at the start of each phase and each semester. (2026-12-07)
- **Integrated Math 1 course decisions:** the district is in an instructional-materials adoption cycle, so the course is program-neutral (original problems; the adopted program's sections are added by topic after adoption) and keeps the common Mathematics I unit order: 1 Relationships Between Quantities (~25 days), 2 Linear and Exponential Relationships (~35), 3 Reasoning with Equations (~18), 4 Descriptive Statistics (~32), 5 Congruence, Proof and Constructions (~32), 6 Connecting Algebra and Geometry Through Coordinates (~15). Unit assessments are built by the teacher in Omega Assessment from a blueprint in each unit. Tools are named by type. The course is published as a course section. (2026-12-06)
- **AI tools page:** a new guide page, `resources/ai-tools.md`, lists real AI products grouped by the four purposes and then by use-case, each with a last-verified date, age terms and free or offline options. It is the one exception to the tool-neutral rule; lessons stay tool-neutral and link to it. (2026-12-06)
- **Integrated Math 1:** eight AI targets (M1-1 to M1-8), one per grade 9 milestone, built on Math I standards. `k0b41t/math1-course-repo` holds the entire course (every unit, AI and non-AI), like the AP course repos. AI lessons take about 12–15 class days, mostly inside regular lessons. Model training is a teacher demonstration, with notes for adapting to student training. Later courses use M2-x and M3-x. Approved outline archived in `archive/phase-2/outline-integrated-math-1-targets.md`. (2026-12-06)
- **Grade 9–12 milestones:** three checkpoints per statement (9, 10, 11–12). Math is the high school home for all eight statements, including G6 (math teachers in the owner's setting also teach basic CS); other subjects are suggested homes until their lessons are written. For TK–8, G6 topics (privacy, safety, healthy chatbot use) are planned for advisory or health time (carry into Phase 3). The guide is written as one complete TK–12 plan for administrator review, so grade 9 milestones assume the grade 6–8 foundations rather than no prior instruction. (2026-12-06)
- **Four purposes for AI in a school:** the Phase 2 administrator brief opens with the four purposes (running the school, teaching, learning, specialized learning) and the pitfalls of one tool or policy for all of them. A district's general-purpose assistant should be the floor for every class; CTE, AP and advanced electives may need specialized tools of their field. Purposes 1 and 2 are described only; teacher PD and district policy stay out of scope. Written before the G1–G8 rationale and rubrics, which come before the milestones. (2026-12-06)
- **General graduate profile:** eight statements (G1–G8) approved. No separate design statement for every student (design is at the evaluate-and-improve level in G7). G6 includes healthy chatbot use (emotional reliance and companionship, turning to trusted adults). Deepfakes: detection and harms only, no student creation. AI and jobs is in G8 for all students. The general and CTE profiles do not overlap (§ 3a). (2026-12-06)
- **Phase 2 setup:** Integrated Math 1 gets integrated AI lessons first. The lessons live in a new course repo, `k0b41t/math1-course-repo`, published on the website as a course section; `ai-edu` keeps the math AI targets, rationale and rubrics. They map to the CA CCSS for Mathematics alongside AI4K12, AILit and UNESCO. The general graduate profile is approved before the grade 9–12 milestones are drafted. (2026-12-06)
- **Phase 1B close:** all three courses approved by the owner. Course pages are published on the website as regular course sections (no draft labels). The site rebuilds only on pushes to `main`; no scheduled rebuilds. (2026-12-06)
- **AP Cybersecurity course decisions:** labs use MikroTik equipment and an isolated virtual lab (Linux and RouterOS virtual machines and target containers, reset from snapshots); Raspberry Pis are for small projects. Attack labs follow authorization, isolation and consent rules on a lab network with no route to the school network. The prompt-injection lab uses a small open-weight model on a teacher-managed lab server, with a mock fallback. SEC-6, SEC-7 and a capstone come after the AP Exam (Unit 6). Pacing about 16 / 24 / 34 / 30 / 40 days, plus about 15 after the exam. Approved outline archived in `archive/phase-1b/outline-apsec-course.md`. (2026-12-06)
- **AP Networking course decisions:** labs use MikroTik equipment running RouterOS, plus RouterOS in virtual machines; Raspberry Pis are used for small servers and projects. The practical check of NET-1 to NET-5 for students who skip AP Networking lives in the AP Networking course repo. Unit pacing is about 30 / 45 / 50 / 40 days. The course follows the College Board's 2026–27 pilot framework, checked against the owner's pilot copy (February 2026). Approved outline archived in `archive/phase-1b/outline-apnet-course.md`. (2026-12-06)
- **AP CSP course decisions:** Python is the course language (check it against the College Board's approved list, due summer 2027); optional Unit 5 is taught after the AP Exam; the AI Create Project runs mid March to April 30; deepfakes and voice cloning are taught as detection and harms only, with no student creation. Approved outline archived in `archive/phase-1b/outline-apcsp-course.md`. (2026-12-05)
- **Phase 1B setup:** courses are rebuilt in pathway order, AP CSP → AP Networking → AP Cybersecurity. Each course repo has a folder per unit (`units/NN-name/`) with a unit README (header, College Board topics, AI target IDs), one file per lesson, and `labs/`, `projects/` and `handouts/` folders. College Board resources (AP Classroom topic questions, Progress Checks, the AP CSP AI labs) are used as published: lessons name the resource to use by topic without copying it, and new lessons cover the rest. (2026-12-05)
- **Student AI accounts:** students use district-approved, district-provisioned AI tools; the guide names AI by type, not product, and states best practices. Safeguards and warnings go in lesson plans. (2026-12-05)
- **Course sequence:** AI targets build course to course; AP Networking may be skipped with owner approval when a student has shown the needed skills. (2026-12-05)
- **Sensitive topics in AP courses:** deepfakes, voice cloning and AI's effect on jobs are in scope for these AP courses; safeguards live in lessons and projects. (2026-12-05)
- **College Board alignment:** each course's AI targets map to its College Board framework and are taught within it. (2026-12-05)

- **Course curriculum overhaul:** its own phase (Phase 1B), right after Phase 1. Each course repo holds the whole course, AI and non-AI. `ai-edu` holds what, why and how assessed; course repos hold how taught, linking back by target ID. (2026-12-05)
- **Auto-deploy:** the Spacefast Space is connected to `k0b41t/ai-edu`; every push to `main` publishes `site/dist/`. (2026-12-05)
- **Phase 1 order:** outline the CTE graduate profile and course targets first; the admin approval brief comes after and summarizes them. (2026-12-05)
- **Working in phases:** each phase runs in its own chat and ends with a handoff (see `CLAUDE.md`). (2026-12-05)
- **Research base:** start with AI4K12, AILit and UNESCO; stay open to new research and update outcomes as it emerges. (2026-12-05)
- **Audience priority:** the CTE administrator comes first, since she approves adoption. (2026-12-05)
- **Sharing and licensing:** fully open source and public, under the MIT License. (2026-12-05)
- **TK or K?** The guide starts at TK. Planning still runs backward from grade 12. (2026-12-05)
- **First CTE sector:** ICT, which is transitioning to the Digital Technology career cluster. (2026-12-05)
- **Lead pathway:** the combined AP CSP → AP Networking → AP Cybersecurity pathway, planned as it runs starting next school year. (2026-12-05)
- **Website:** Phase 0 publishes everything to a Spacefast-hosted site with Medium-style articles and a left nav, live at ai-ed.omegabluecs.com. (2026-12-05)
- **CTE independence:** CTE learning targets are a separate track from the general guide, so Phase 1 (CTE) goes first without waiting for the general profile. (2026-12-05)
- **Build order:** Phase 1 CTE pathway, Phase 2 high school (math first), Phase 3 grades 8 down to TK; rationale, rubrics and stakeholder docs built alongside. (2026-12-05)
- **Course grade windows:** AP CSP 9–10, AP Networking 10–11, AP Cybersecurity 11–12; outcomes tied to courses, not grades. (2026-12-05)

## 10. Change log

- 2026-12-05 — v0.1 initial draft from kickoff conversation.
- 2026-12-05 — v0.2 guide starts at TK; first CTE profile targets ICT → Digital Technology.
- 2026-12-05 — v0.3 CTE profile leads with the combined AP CSP → AP Networking → AP Cybersecurity pathway.
- 2026-12-05 — v0.4 planned for next year's combined pathway; flexible two-grade window per course.
- 2026-12-05 — v0.5 phased build order; rationale, rubrics and stakeholder docs now in scope.
- 2026-12-05 — v0.6 CTE profile is a self-contained track, separate from the general profile.
- 2026-12-05 — v0.7 resolved open questions: living research base, admin-first audience, MIT License.
- 2026-12-05 — v0.8 added Phase 0: website on Spacefast built from repo markdown.
- 2026-12-05 — v0.9 Phase 0 complete: website live at ai-ed.omegabluecs.com with dashboard theme and logo; Phase 1 order set; course repos noted.
- 2026-12-05 — v0.10 Phase 1 started. Settled open question 1: course overhaul is Phase 1B (whole course per repo); what-vs-how split between `ai-edu` and course repos.
- 2026-12-05 — v0.11 Sources re-checked: added CSTA 2026 standards, College Board course frameworks, NICE AI Security and NIST Cyber AI Profile; AILit domains updated to final names. Course sequence builds (AP Networking skippable with owner approval). Students use district-provisioned AI tools, named by type.
- 2026-12-05 — v0.12 Added the Source Library: cited sources are saved in the repo when licensing allows, and archived as snapshots otherwise.
- 2026-12-05 — v0.13 Phase 1 complete: CTE graduate profile, 20 course targets mapped to College Board frameworks, scope and sequence, rationale, rubrics, AI tool access, administrator brief and Source Library published. Open questions for Phase 1B recorded.
- 2026-12-05 — v0.14 Phase 1B started. Settled the Phase 1B setup question: build order (CSP → Networking → Cybersecurity), folder-per-unit lesson template, and use of College Board resources. Source Library archiver can now try backup download links.
- 2026-12-05 — v0.15 AP CSP course outline approved and course repo set up; Unit 1 drafted for owner review.
- 2026-12-06 — v0.16 AP CSP course drafted in full (Units 1–5 and the AI Create Project) in `k0b41t/apcsp-course-repo`, and published as draft pages on the website. Added the BLS Occupational Outlook Handbook to the Source Library.
- 2026-12-06 — v0.17 AP Networking course drafted in full (Units 1–4, lab safety and setup, skip check) in `k0b41t/apnet-course-repo`, and published as draft pages on the website. Added MikroTik's CHR licensing page to the Source Library.
- 2026-12-06 — v0.18 AP Cybersecurity course drafted in full (Units 1–6, attack-lab safety, lab platform, tested Python lab tools including a mock vulnerable AI app for the SEC-3 prompt-injection lab) in `k0b41t/apsec-course-repo`, and published as draft pages on the website. All 24 College Board topics and SEC-1 to SEC-7 are mapped. SEC-6 and SEC-7 "Where taught" now point to Unit 6 (after the AP Exam), as approved in the outline.
- 2026-12-06 — v0.19 Phase 1B complete: all three courses approved and published as course sections on the website. Open questions for Phase 2 recorded (§ 9 items 5 and 7).
- 2026-12-06 — v0.20 Saved the final AILit Framework PDF (CC BY 4.0, from the owner) to the Source Library, with the framework site's download link added. The left navigation now folds into collapsible sections.
- 2026-12-06 — v0.21 Phase 2 started. Settled the Phase 2 setup: Integrated Math 1 first, lessons in a new course repo (`k0b41t/math1-course-repo`) published as a course section, mapped to the CA CCSS for Mathematics; general graduate profile approved before the milestones.
- 2026-12-06 — v0.22 Sources re-checked for Phase 2 (no changes to AI4K12, AILit, UNESCO or CSTA 2026; CDE's AI legislative report not yet posted). Added AB 1159, SB 1119, AB 2876, the Brookings California report and the CA CCSS for Mathematics to the Source Library. General graduate profile (G1–G8) approved and published; the general and CTE profiles do not overlap.
- 2026-12-06 — v0.23 Started the Phase 2 administrator brief (`resources/stakeholders/admin-brief-general.md`) with "Four purposes for AI in a school" and the pitfalls of one solution for every purpose. Order set: G1–G8 rationale and rubrics before the milestones.
- 2026-12-06 — v0.24 Published the rationale and four-level rubrics for G1–G8. Corrected the profile's AB 2876 wording: the law directs the commission to *consider* adding AI literacy when frameworks are next revised.
- 2026-12-06 — v0.25 Published the grade 9–12 milestones (24, carried by Integrated Math 1–3). Recorded for Phase 3: G6 topics live in advisory or health time in TK–8.
- 2026-12-06 — v0.26 Published the Integrated Math 1 AI targets (M1-1 to M1-8) and rubrics. The math course repo will hold the entire Integrated Math 1 course.
- 2026-12-06 — v0.27 Set up `k0b41t/math1-course-repo` (course guide, templates, Unit 1 drafted) and published it as the Integrated Math 1 Course section. Added the AI tools page as the one exception to the tool-neutral rule (CLAUDE.md updated).
- 2026-12-06 — v0.28 Published the AI tools page (`resources/ai-tools.md`): real products grouped by the four purposes and use-case, with age terms, school-account availability and free or offline options, all verified 2026-12-06. Published Integrated Math 1 Unit 2.
- 2026-12-06 — v0.29 Integrated Math 1 course written in full in `k0b41t/math1-course-repo` (Units 1–6, about 157 days, every Mathematics I standard and M1 target mapped) and published as the Integrated Math 1 Course section. Units 1, 3 and 4 reviewed by the owner; Units 2, 5 and 6 drafted.
- 2026-12-06 — v0.30 Phase 2 complete: administrator brief finished (request, outcomes, reasons, assessment, safety, what approval involves), family and student guides published, three glossary terms added. Open questions for Phase 3 recorded (§ 9 items 1, 3, 6, 8–10). Handoff written in `handoffs/phase-3.md`. Fixed two site-build link bugs: root-relative links (such as `/ap-csp-course/`) were sent to GitHub instead of the site page, and links to folders without a page (such as `handouts/`) went to missing files; they now point to the folder on GitHub.
- 2026-12-07 — v0.31 Phase 3 started. Settled the Phase 3 setup: band order with approval per band; two routes for grades 6–8 (Math 6–8 AI lessons in this repo, and the Exploring Computer Science elective in `k0b41t/ecs-course-repo`); under-13 use limited to unplugged activities, teacher demonstrations and COPPA-compliant district tools; CSTA 2026 standard IDs for Phase 3; Integrated Math 2 and 3 after Phase 3; AI tools page re-verified each phase and semester. Archived the original ECS course hub in the ECS repo.
- 2026-12-07 — v0.32 Phase 3 source check. No changes to AI4K12 (charts unchanged since 2024), AILit (final June 2026), UNESCO (2024) or the NIST Cyber AI Profile (still a draft). CDE's AI legislative report is now posted (watch list updated). CSTA 2026 "AI in the Foundational Standards" list added for Phase 3 standard IDs. COPPA's amended rule has applied since April 22, 2026. AI tools page age terms re-verified: the Gemini app and NotebookLM are open to all ages on Workspace for Education accounts, Copilot Student sign-ups reopened June 17, 2026, and a new note lists the tools that allow students under 13.
- 2026-12-07 — v0.33 Grade 6–8 setup: three checkpoints (end of grades 6, 7 and 8) with one grade 6–8 rubric, Proficient at the end of grade 8 for both routes. Math 6–8 carries the milestones in every school; ECS is a grade 8 elective built from the owner's own ECS course, where students may train small models with no-account, on-device tools (no faces or voices).
- 2026-12-07 — v0.34 Published the grade 6–8 milestones (24) and rubrics, with CSTA 2026 IDs confirmed against the full standards. Read CDE's AI legislative report (November 9, 2026): its K–12 AI literacy standards recommendation covers the same areas as G1–G8, and it urges protecting younger students' relational learning, which supports the unplugged-first approach. Added "classification" and "phishing" to the glossary.
- 2026-12-07 — v0.35 ECS course and AI Unit outlined and approved, pending the character: ECS follows the owner's project-based course (portfolio, PC builds, cybersecurity and CyberPatriot, Python, the AI Unit, robotics for the CSTEM Challenge) with Google Sites and CodeHS; the three-week AI Unit lives in `curriculum/6-8/ai-unit/` and also runs as a wheel elective for grades 6–8. Phase 3 paused for Phase UX-1, a side phase to design the guide's learning-robot character. Fixed a misplaced paragraph in the Phase 3 setup list.
- 2026-12-07 — v0.36 Phase UX-1 decisions so far: a TK–12 family of learning robots (Blip, Ping, Jank, Proto), a new robot each year with students carrying their own instructions forward, end-of-year export and wipe, faces for Proto only, and art built from the owner's image-generator pictures (Blip and Proto approved). Added the Bot Builder team project and its 24 parts to the AP CSP course.
- 2026-12-08 — v0.37 Renamed Phase X to Phase UX-1 and added a uniform document style to its scope, starting with Student Guides.
- 2026-12-08 — v0.38 Settled the Student Guide document style (style guide, template, fonts and PDF tool in `resources/brand/documents/`) and rebuilt the Bot Builder student guide with it. Fixed the gradient logo mark so its crossbar renders. CLAUDE.md now points documents to the style guide.
- 2026-12-08 — v0.39 Added Scenario and Project templates to the document style (a story box for scenarios; requirements, milestones and an AI-use box for projects). Students always get the PDF.
- 2026-12-08 — v0.40 Closed Phase UX-1a (robot family, Blip and Proto, Student Guide, Scenario and Project styles). Split the rest into Phase UX-1b (finish the robots) and Phase UX-2 (convert course documents), each with a handoff; Phase 3 resumes after UX-1b.
- 2026-12-08 — v0.41 Closed Phase UX-1b: Ping and Jank art and poses, both added to the document title bar, which now shows only the grade band under each robot; the character guide and reference sheet with 8 screen states; "same brain, different shells" and modular sprite sheets; Blip TK and Blip K; the AI Unit keeps the name Teach an AI; the robots appear on the website home page and grade band pages. Phase 3 resumes; Phase UX-2 can run before or after it.
- 2026-12-08 — v0.42 Closed Phase UX-2: student PDFs for AP Networking's 4 scenarios, AP Cybersecurity's 4 scenarios and capstone, AP CSP's 3 unit projects and the AI Create Project, and the Integrated Math 1 data project; naming and title rules added to the style guide; Snapgram and WorstBuy named as AP Cybersecurity's lab companies; the website's headings now use Lexend. Lab Sheet and Handout styles wait for Phase UX-3; Phase 3 resumes.
- 2026-12-08 — v0.43 Phase 3 scope: ECS's cybersecurity unit uses the Snapgram and WorstBuy lab companies; Phase 3 also builds a 12-week grade 7 wheel course (one of three spokes, with woodshop and animatronics), AI-related, hands-on and a preparation for ECS, in its own repo named later, starting with a brainstorm narrowed by age, resources and limits.
- 2026-12-10 — v0.44 Phase 3 resumed. Grade 7 wheel and ECS redesigned as one pathway: the wheel is a 12-week feeder (about 90 students a year, goal of about 30 into ECS) where students intern at a robot company, built on the owner's Linkbots ("the Factory"); ECS becomes a year in which groups launch their own robot companies; the grade 6–8 robot becomes the platform they build on and will be renamed. Open source first for course tools. Recommended limits recorded for the charter's director. New outlines for both courses come next.
