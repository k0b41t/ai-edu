---
title: Phase 1 Outline — CTE Graduate Profile and Course AI Targets
subtitle: Draft for owner review. Not yet approved; not linked from the site.
updated: 2026-12-05
---

> **Status: draft outline for review.** Nothing here is final. Once approved, it is written out in full as the graduate profile, course targets, scope and sequence, rationale and rubrics, and this outline moves to `archive/`.

## How the pieces fit

- **8 graduate profile statements (P1–P8):** what a pathway completer can do with AI at work.
- **19 course targets:** AP CSP (CSP-1 to 6), AP Networking (NET-1 to 6), AP Cybersecurity (SEC-1 to 7). Each target feeds one or more profile statements.
- Each target will get: an "I can…" statement, a plain-language family version, AI4K12 Big Idea(s), AILit domain, UNESCO competency, CTE standard(s), a cited rationale and a 4-level rubric.
- IDs are stable, so lessons in the course repos (Phase 1B) can tag them.

**Big Ideas key:** BI1 Perception · BI2 Representation & Reasoning · BI3 Learning · BI4 Natural Interaction · BI5 Societal Impact.
**AILit domains (final 2026 version):** Engage · Create · Manage · Shape.

## 1. CTE graduate profile (draft)

| ID | I can… | Big Ideas | AILit |
|---|---|---|---|
| P1 | explain how modern AI systems learn from data, represent information and produce output, and where their limits and errors come from. | BI2, BI3, BI4 | Engage |
| P2 | use AI tools to complete technical work tasks (coding, configuring, documenting, troubleshooting), and check and correct the output before I rely on it. | BI4 | Create, Engage |
| P3 | decide when AI should and shouldn't do part of a task, keep a human responsible for the result, and disclose AI use according to policy. | BI5 | Manage |
| P4 | protect personal and organizational data when I use AI tools, following law and workplace policy. | BI5 | Manage |
| P5 | identify risks to AI systems and risks from AI-enabled attacks, and apply security controls against them. | BI3, BI5 | Manage, Shape |
| P6 | evaluate and recommend an AI tool for a workplace need, weighing accuracy, security, privacy, fairness, cost and environmental impact. | BI5 | Shape |
| P7 | design, build and test a simple AI-enabled solution for a real user that is useful, safe and fair. | BI3, BI4 | Create, Shape |
| P8 | explain how AI is changing jobs in IT, networking and cybersecurity, and plan how I will keep my skills current. | BI5 | Engage |

## 2. Course targets (draft)

### AP Computer Science Principles — "How AI works, and working with it"

Lines up with the redesigned AP CSP course (effective fall 2027), especially Unit 4 and the AI Create Project.

| ID | I can… | Feeds | Big Ideas |
|---|---|---|---|
| CSP-1 | explain how a machine learning model learns patterns from training data and uses them to make predictions, and how a generative AI tool turns my prompt into output. | P1 | BI2, BI3, BI4 |
| CSP-2 | explain how choices about data collection and labeling can create bias, and describe who is helped or harmed. | P1, P6 | BI3, BI5 |
| CSP-3 | write and test code with and without an AI assistant, check AI-generated code for errors, and give credit for AI help. | P2, P3 | BI4 |
| CSP-4 | choose how much of a task to hand to AI, and use AI to support my thinking instead of replacing it. | P3 | BI5 |
| CSP-5 | explain what happens to information I enter into an AI tool and keep personal information out of it. | P4 | BI5 |
| CSP-6 | design, build and test an AI application for a real audience, checking that its responses are useful, safe and respectful. | P7 | BI3, BI4 |

### AP Networking — "AI on and for the network"

AP Networking launches nationally in 2027–28. Its framework does not cover AI, so these targets add AI to existing networking skills (design, configure, troubleshoot, protect).

| ID | I can… | Feeds | Big Ideas |
|---|---|---|---|
| NET-1 | explain how AI services use the network (cloud vs. on-device processing, APIs, bandwidth and latency) and plan a network to support them. | P1, P6 | BI4 |
| NET-2 | use an AI assistant to draft a device configuration or read a log, and verify the result in a simulator or lab before using it. | P2, P3 | BI4 |
| NET-3 | explain how machine learning spots unusual network traffic, and interpret its alerts, including false alarms. | P1, P5 | BI1, BI3 |
| NET-4 | identify network information (passwords, keys, internal addresses, configurations) that must never go into an outside AI tool, and follow policy. | P4 | BI5 |
| NET-5 | evaluate an AI-enabled networking tool against a set of requirements and recommend whether to adopt it. | P6 | BI5 |
| NET-6 | describe how AI is changing network support and administration jobs. | P8 | BI5 |

### AP Cybersecurity — "Securing AI, and security with AI"

Builds on the AP Cybersecurity credential skill of assessing threats "with and without the support of artificial intelligence," and on NIST's three areas: securing AI, AI-enabled defense, and AI-enabled attacks.

| ID | I can… | Feeds | Big Ideas |
|---|---|---|---|
| SEC-1 | identify, evaluate and document threats and solutions with and without AI support, and compare the results. | P2, P3 | BI4, BI5 |
| SEC-2 | recognize AI-enabled social engineering (convincing phishing, cloned voices, deepfakes) and plan defenses against it. | P5 | BI1, BI5 |
| SEC-3 | identify weaknesses in AI systems (prompt injection, poisoned training data, data leakage) and apply layered controls. | P5 | BI2, BI3 |
| SEC-4 | use or evaluate AI-assisted detection to find signs of attack, and explain why a human still reviews its findings. | P1, P5 | BI3 |
| SEC-5 | apply privacy law, acceptable-use rules and authorization limits to AI use in security work. | P4, P3 | BI5 |
| SEC-6 | write a recommendation for an organization on an AI security tool or an AI use policy. | P6 | BI5 |
| SEC-7 | explain how AI is changing cybersecurity jobs and make a plan to keep my skills current. | P8 | BI5 |

## 3. Profile × course coverage (scope and sequence preview)

I = introduced · D = developed · M = mastered (assessed at completer level)

| Profile | AP CSP | AP Networking | AP Cybersecurity |
|---|---|---|---|
| P1 How AI works | I (CSP-1, 2) | D (NET-1, 3) | M (SEC-4) |
| P2 Use and verify AI | I (CSP-3) | D (NET-2) | M (SEC-1) |
| P3 Decide and disclose | I (CSP-3, 4) | D (NET-2) | M (SEC-1, 5) |
| P4 Protect data | I (CSP-5) | D (NET-4) | M (SEC-5) |
| P5 Secure AI / AI threats | — | I (NET-3) | M (SEC-2, 3, 4) |
| P6 Evaluate tools | I (CSP-2) | D (NET-1, 5) | M (SEC-6) |
| P7 Design and build | M (CSP-6) | — | — |
| P8 Careers | — | I (NET-6) | M (SEC-7) |

Gaps to discuss: P7 is built only in AP CSP, and P5 and P8 start in AP Networking.

## 4. Proposed formats

- **Rubrics:** one 4-level rubric per target (Beginning, Developing, Proficient, Advanced) with "Proficient" equal to the target. Stored in `resources/rubrics/cte/`.
- **Rationale:** one short cited paragraph per target, in a single `curriculum/cte/rationale.md`, with "last verified" dates.
- **Files:** `graduate-profile-cte.md`, `ap-csp.md`, `ap-networking.md`, `ap-cybersecurity.md`, `scope-and-sequence.md`, `rationale.md` in `curriculum/cte/`.
