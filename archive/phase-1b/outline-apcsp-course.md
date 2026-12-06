---
title: AP CSP Course Rebuild — Outline for Review
subtitle: Repo structure and unit-by-unit plan for k0b41t/apcsp-course-repo. Draft for owner approval; nothing is written in full yet.
updated: 2026-12-05
---

**Framework basis:** College Board *AP CSP Course Framework, effective fall 2027* (preview). Topic and practice codes may change when the final Course and Exam Description comes out in spring 2027. When it does, the codes here get checked first (SPEC § 9, item 2).

**AI targets:** CSP-1 to CSP-7 in `ai-edu/curriculum/cte/ap-csp.md`. Lessons tag the target ID and link back to the target and its rubric. They don't copy either one.

## 1. Repo structure

```
apcsp-course-repo/
├── README.md                  # course overview, unit map, how to use this repo
├── CLAUDE.md                  # short: points to ai-edu/CLAUDE.md rules + course specifics
├── LICENSE                    # (existing)
├── course-guide/
│   ├── pacing.md              # year calendar: units, AI Create Project window, exam
│   ├── standards-map.md       # every CB topic → unit/lesson; every AI target → lessons
│   ├── cb-resources.md        # AP Classroom topic questions, Progress Checks, AI labs, by unit
│   ├── ai-in-this-course.md   # AI types used, district-provisioned access, classroom
│   │                          #   safeguards, attribution rules (links to ai-edu ai-tool-access)
│   └── templates/             # unit-readme.md, lesson.md, lab.md, project.md
├── units/
│   ├── 01-purposeful-apps/
│   ├── 02-selection-and-iteration/
│   ├── 03-lists-and-procedures/
│   ├── 04-internet-data-and-ai/
│   └── 05-computing-technologies/
│       (each: README.md, lesson-NN-*.md, labs/, projects/, handouts/)
└── projects/
    └── ai-create-project/     # cross-unit: student guide, milestones, test log,
                               #   AI-use log, teacher notes (links to CB rules)
```

**Each lesson file has:** objectives · CB topic, LO and practice codes · AI target IDs (linked) · AI type used and the no-AI alternative · safeguards · materials · sequence (warm-up, instruction, practice, check) · the CB resource to use, if any · assessment · accessibility and print notes.

## 2. Year at a glance (about 175 instructional days)

| When | Block | Days (est.) |
|---|---|---|
| Aug–Sep | Unit 1 · Creating Purposeful Apps and Programs | 30 |
| Oct–Nov | Unit 2 · Building Solutions Using Selection and Iteration | 30 |
| Dec–Jan | Unit 3 · Developing with Abstraction Using Lists and Procedures | 25 |
| Feb–mid Mar | Unit 4 · Making Data-Driven Decisions Using the Internet and AI | 30 |
| mid Mar–Apr 30 | AI Create Project (at least 9 class hours; submit by April 30) | 20 |
| May | Exam review, AP Exam | 15 |
| After exam | Unit 5 · Exploring Computing Technologies (optional, not on exam) | 15–20 |

The day counts are my estimates. The preview framework gives no unit weights or pacing.

## 3. Unit-by-unit plan

### Unit 1 · Creating Purposeful Apps and Programs (~30 days)

| # | Lesson | CB topic | AI targets |
|---|---|---|---|
| 1 | Course launch: what this course is, AI ground rules, district tool login, attribution log | — | CSP-5 (applied) |
| 2 | Programs have a purpose: investigating apps and their users | 1.1 | — |
| 3 | Teams build better apps: collaboration roles; diverse teams catch bias | 1.2 | CSP-2 |
| 4 | How AI decides, and when people should: rule-based vs trained models; probabilistic outputs | 1.3 (1.3.A) | CSP-1 |
| 5 | Automate, augment or do it yourself: choosing the level of automation | 1.3 (1.3.B) | CSP-4 |
| 6 | Bits and binary: representing numbers, text, images | 1.4 | — |
| 7 | Sequencing: order matters, solved first without AI, then with a coding assistant | 1.5 | CSP-3 |
| 8 | Variables | 1.6 | CSP-3 |
| 9 | Mathematical expressions | 1.7 | CSP-3 |
| Lab | AI lab 1: same prompt, different answers (CB AI lab where it fits) | 1.3 | CSP-1, CSP-4, CSP-5 |
| Project | Mini app for a real user, with an attribution note | 1.1–1.7 | CSP-3 |

### Unit 2 · Building Solutions Using Selection and Iteration (~30 days)

| # | Lesson | CB topic | AI targets |
|---|---|---|---|
| 1 | Program design and development: plan, build, test; documenting AI help | 2.1 (2.1.C, 2.1.D) | CSP-3 |
| 2 | Boolean expressions | 2.2 | — |
| 3 | Selection | 2.3 | — |
| 4 | Iteration | 2.4 | — |
| 5 | Algorithm development: designing before coding; checking AI-proposed algorithms | 2.5 | CSP-3 |
| 6 | Errors: syntax, runtime, logic; fixing bugs in AI-written code | 2.6 | CSP-3 |
| Lab | Debug the AI: find and fix planted errors in AI-generated code and test cases | 2.6 | CSP-3 |
| Project | Paired build: the same task without AI, then with AI; a reflection compares the two | 2.1–2.6 | CSP-3, CSP-4 |

### Unit 3 · Developing with Abstraction Using Lists and Procedures (~25 days)

| # | Lesson | CB topic | AI targets |
|---|---|---|---|
| 1 | Lists | 3.1 | — |
| 2 | Traversing and processing lists | 3.1 | — |
| 3 | Procedures and parameters | 3.2 | — |
| 4 | Return values and procedural abstraction | 3.2 | — |
| 5 | Using existing code and libraries: crediting libraries, sources and AI | 3.3 | CSP-3 |
| Lab | Calling an AI through a district-approved interface: first look at an AI app's parts | 3.3 | CSP-6 (intro) |
| Project | Practice project: a list-and-procedure program built to AI Create Project standards | 3.1–3.3 | CSP-3, CSP-6 |

### Unit 4 · Making Data-Driven Decisions Using the Internet and AI (~30 days)

| # | Lesson | CB topic | AI targets |
|---|---|---|---|
| 1 | How the Internet works: packets, protocols, routing (bridge to AP Networking) | 4.1 | — |
| 2 | Effects of technology: benefits, harms, the digital divide | 4.2 | — |
| 3 | Privacy and security: where your data goes, including in AI tools | 4.3 | CSP-5 |
| 4 | Data analysis: cleaning, filtering, visualizing; extracting knowledge from data | 4.4 | — |
| 5 | AI algorithm development: how models are built from data | 4.5 (4.5.A, 4.5.B) | CSP-1 |
| 6 | Machine learning: training, testing, accuracy | 4.7 (4.7.A) | CSP-1 |
| 7 | Data, bias and privacy in ML | 4.7 (4.7.B) | CSP-2, CSP-5 |
| 8 | Ethics and effects of AI: evaluating a real system against ethical criteria, including a deepfake/voice-clone case (detection and harms only, no creation) | 4.6 (4.6.A, 4.6.B) | CSP-7 |
| 9 | AI and computing jobs (pathway extension) | 4.6 | CSP-7 (EXT) |
| Lab | Train a classifier with a no-code model trainer; change the training data and explain the results | 4.5, 4.7 | CSP-1, CSP-2 |
| Lab | Data audit: who or what is missing from a training set; predict, test, fix | 4.7 | CSP-2 |
| Lab | Prompt privacy rewrite: read the tool's data terms and the district policy, then remove personal information from prompts | 4.3 | CSP-5 |

### AI Create Project (mid March to April 30)

Run from `projects/ai-create-project/`. The milestones are proposal and user research, design, build, a test log covering unsafe and unhelpful responses, an AI-use and attribution log, and the final submission. Uses a chat assistant through a district-approved interface or an open-weight/local model. **CSP-6** is assessed here, and CSP-3, CSP-4 and CSP-5 are applied. The official rules are linked from the College Board, not copied. They come with the final CED.

### Unit 5 · Exploring Computing Technologies (optional, after the exam, ~15–20 days)

| # | Lesson | CB topic | AI targets |
|---|---|---|---|
| 1 | Hardware: inside a computer (hands-on teardown) | 5.1 | — |
| 2 | Software: operating systems, apps, updates | 5.2 | — |
| 3 | Troubleshooting: a method for fixing systems (bridge to AP Networking) | 5.3 | — |
| 4 | Emerging technology | 5.4 | CSP-7 |
| 5 | Career exploration: computing and AI careers in the pathway | 5.5 | CSP-7 (EXT) |

## 4. Coverage check

- **All 28 CB topics** (1.1–1.7, 2.1–2.6, 3.1–3.3, 4.1–4.7, 5.1–5.5) have at least one lesson.
- **All 7 AI targets** are placed: CSP-1 (U1, U4) · CSP-2 (U1, U4) · CSP-3 (U1–U3, project) · CSP-4 (U1, applied) · CSP-5 (launch, U4) · CSP-6 (U3 intro, AI Create Project) · CSP-7 (U4, U5).
- **Practices:** 1.C (automation level) in U1 L5; 4.C (AI attribution) from the launch onward; 5.C (data sets for bias) in U4; 5.E (probabilistic AI) in U1 L4 and Lab 1.
- **CB resources:** each unit README lists that unit's AP Classroom topic questions, its Progress Check and its AI labs. The AI labs replace our lab when they cover the same ground.

## 5. Decisions (settled 2026-12-05)

1. **Unit 5:** taught after the AP Exam.
2. **Programming language:** Python. Check it against the College Board's approved text-based language list when that comes out in summer 2027.
3. **AI Create Project:** one block, mid March to April 30.
4. **Deepfakes and voice cloning (Unit 4):** detection and harms only. Students do not create them.
