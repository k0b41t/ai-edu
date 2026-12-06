---
title: Phase 1 Outline — CTE Graduate Profile and Course AI Targets
subtitle: Draft for owner review (revision 2). Not yet approved; not linked from the site.
updated: 2026-12-05
---

> **Status: draft outline, revision 2.** Changes from revision 1: every course target now maps to its College Board framework (topic and skill codes) and is labeled **CB** (required by College Board) or **EXT** (pathway extension beyond College Board); each target names the **AI type** it needs; AP CSP gains CSP-7 (ethics and effects of AI); AP Networking targets are rebuilt on the AI content that is in its framework; a note covers students who skip AP Networking.

## How the pieces fit

- **8 graduate profile statements (P1–P8):** what a pathway completer can do with AI at work.
- **20 course targets:** AP CSP (CSP-1 to 7), AP Networking (NET-1 to 6), AP Cybersecurity (SEC-1 to 7). Each feeds one or more profile statements.
- **College Board first.** Each course's AI targets are built from the AI content its College Board framework already requires, then extended where the pathway needs more. Targets are taught inside the College Board units, not as separate add-ons.
- Each target will get: an "I can…" statement, a family version, College Board codes, AI4K12 Big Idea(s), AILit domain, UNESCO competency, CTE standard(s), the AI type used, a cited rationale and a 4-level rubric.

**Keys.** Big Ideas: BI1 Perception · BI2 Representation & Reasoning · BI3 Learning · BI4 Natural Interaction · BI5 Societal Impact. AILit: Engage · Create · Manage · Shape. **CB** = required by the College Board framework · **EXT** = pathway extension.

**AI types** (named by type, never by product; students use only district-provisioned access): chat assistant · notebook assistant (answers from sources the student supplies) · coding assistant · agentic tool (takes actions, not just answers) · open-weight or local model (runs on school hardware, no student account) · no-code model trainer · AI-enabled detection tool.

## 1. CTE graduate profile (unchanged)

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

## 2. Course targets

### AP Computer Science Principles (redesigned course, effective fall 2027)

College Board AI requirements: Topic 1.3 Responsible AI and Human Decision Making; AI-tool content in Topics 1.2, 1.5, 2.1, 2.6; Unit 4 Topics 4.3, 4.5 to 4.7; practices 1.C (level of AI automation), 2.A to 2.C and 3.F (code with and without AI), 4.B (attribution), 5.C and 5.E (bias, probabilistic AI); required AI labs; the AI Create Project.

| ID | I can… | College Board | Type | AI type | Feeds |
|---|---|---|---|---|---|
| CSP-1 | explain how AI models are built from training data, how probabilistic algorithms can give different outputs for the same input, and how rule-based systems and trained models compare. | 1.3.A, 4.5.A–B, 4.7.A; practice 5.E | CB | chat assistant; no-code model trainer | P1 |
| CSP-2 | explain how decisions about training data affect accuracy, privacy and bias, and how a diverse team can catch bias in an app. | 1.2.B, 4.7.B; practice 5.C | CB | no-code model trainer | P1, P6 |
| CSP-3 | write, test and debug code with and without an AI coding assistant, verify AI-generated code and test cases, and document and credit AI help. | 1.5.B, 2.1.C–D, 2.6; practices 2.A–C, 3.F, 4.B | CB | coding assistant | P2, P3 |
| CSP-4 | choose the right level of automation or augmentation for a task, keep a human in the loop where errors matter, and use AI to support my thinking instead of replacing it. | 1.3.B; practice 1.C | CB | chat assistant | P3 |
| CSP-5 | explain what happens to data I give an AI tool and protect personal information when using AI. | 4.3, 4.7.B; practice 5.B | CB | chat or notebook assistant | P4 |
| CSP-6 | design, build and test an AI application for a real audience that gives useful, safe and respectful responses. | AI Create Project; required AI labs | CB | chat assistant via approved API, or open-weight/local model | P7 |
| CSP-7 | evaluate an AI system against ethical design criteria and explain how AI affects society, the economy, culture and computing careers. | 4.6.A–B; optional 5.4–5.5 | CB (+EXT for careers) | none required | P6, P8 |

### AP Networking (national launch 2027–28)

College Board AI requirements: EK 1.1.A.7 (AI suggestions used alongside traditional diagnostics and verified by hand); LO 2.4.A (evaluate AI-generated design, configuration or troubleshooting suggestions); EK 3.2.D (evaluate AI-suggested topologies and segmentation); skills 2.A–2.B and 3.A–3.B "with and without the support of AI" (Topics 3.5, 3.6, 4.1, 4.2, 4.5, 4.6); Collaborate skill (implement AI as a collaboration tool). The framework does not cover machine learning.

| ID | I can… | College Board | Type | AI type | Feeds |
|---|---|---|---|---|---|
| NET-1 | troubleshoot device and network problems with and without AI support, explain how AI tools help diagnose problems, and verify every AI suggestion with standard tools before acting. | 1.1.A.7; skills 3.A–3.B (3.6, 4.1, 4.2, 4.6) | CB | chat assistant | P2, P3 |
| NET-2 | write a detailed prompt (users, devices, budget) for a network design or configuration and evaluate the AI's suggestion for errors, gaps or overcomplication before using it in a simulator or lab. | 2.4.A, 3.2.D | CB | chat assistant; agentic tool in a sandbox only | P2, P6 |
| NET-3 | choose security controls and mitigations with and without AI support, and compare the results. | skills 2.A–2.B (3.5, 4.1, 4.5) | CB | chat assistant | P2, P5 |
| NET-4 | use AI as a team collaboration tool on a network project while keeping passwords, keys, internal addresses and configurations out of outside AI tools. | Collaborate skill; 2.2 (documentation) | CB + EXT | chat or notebook assistant | P3, P4 |
| NET-5 | explain how machine learning flags unusual network traffic, and interpret its alerts, including false alarms. | 4.5 (extends monitoring) | EXT | AI-enabled detection tool (open-source, local) | P1, P5 |
| NET-6 | explain how AI services use the network (cloud vs. local processing, bandwidth, latency) and how AI is changing network support jobs. | 3.1, 4.6 (extends design for growth) | EXT | none required | P1, P8 |

### AP Cybersecurity (effective fall 2026)

College Board AI requirements: Topic 1.4 AI-Based Cybersecurity Attacks (voice cloning and impersonation, AI-generated phishing, prompt extraction, data poisoning, AI-driven reconnaissance, AI-enhanced malware); Topic 1.5 Leveraging AI in Cyber Defense (human review required); LO 3.5.B (AI threat detection: probabilistic scores, alert thresholds); skills 1.A, 1.C, 1.D "with and without the support of AI," 2.C–2.D, 3.D; Collaborate 4.C (implement AI as a collaboration tool); Scenarios 1D and 1E. The credential validates assessing threats "with and without the support of artificial intelligence."

| ID | I can… | College Board | Type | AI type | Feeds |
|---|---|---|---|---|---|
| SEC-1 | identify, evaluate and document threats, vulnerabilities and solutions with and without AI support, and use AI as a team collaboration tool. | skills 1.A, 1.C, 1.D, 4.C | CB | chat or notebook assistant | P2, P3 |
| SEC-2 | recognize AI-enabled attacks (voice cloning, impersonation, AI-written phishing, AI-driven reconnaissance and malware) and plan protections. | 1.4; Scenario 1D | CB | none required (teacher-led demonstrations) | P5 |
| SEC-3 | explain attacks on AI systems (prompt extraction and injection, data poisoning) and apply layered controls, including limiting what an AI agent is allowed to do. | 1.4; 5.1, 5.2, 5.5 (extends) | CB + EXT | open-weight/local model in a sandbox; agentic tool in a sandbox | P5 |
| SEC-4 | use AI to support defense (reviewing firewall rules, analyzing code, sorting events, suggesting detection rules) and explain why a human reviews its findings. | 1.5; Scenario 1E; skill 3.D | CB | chat or coding assistant | P2, P5 |
| SEC-5 | explain how AI threat detection scores activity as likely malicious and set an alert threshold that balances missed attacks and false alarms. | 3.5.B | CB | AI-enabled detection tool | P1, P5 |
| SEC-6 | apply privacy law, acceptable-use rules and authorization limits to AI use in security work, and recommend an AI tool or AI use policy for an organization. | skills 2.C–2.D (extends) | EXT | notebook assistant | P4, P6 |
| SEC-7 | explain how AI is changing cybersecurity jobs and make a plan to keep my skills current. | (none) | EXT | none required | P8 |

## 3. Profile × course coverage (scope and sequence preview)

I = introduced · D = developed · M = mastered (assessed at completer level)

| Profile | AP CSP | AP Networking | AP Cybersecurity |
|---|---|---|---|
| P1 How AI works | I (CSP-1, 2) | D (NET-5, 6) | M (SEC-5) |
| P2 Use and verify AI | I (CSP-3) | D (NET-1, 2, 3) | M (SEC-1, 4) |
| P3 Decide and disclose | I (CSP-3, 4) | D (NET-1, 4) | M (SEC-1) |
| P4 Protect data | I (CSP-5) | D (NET-4) | M (SEC-6) |
| P5 Secure AI / AI threats | — | I (NET-3, 5) | M (SEC-2, 3, 4, 5) |
| P6 Evaluate tools | I (CSP-2, 7) | D (NET-2) | M (SEC-6) |
| P7 Design and build | M (CSP-6) | — | — |
| P8 Careers | I (CSP-7) | D (NET-6) | M (SEC-7) |

## 4. Students who skip AP Networking

The AP Cybersecurity targets assume the AP Networking AI targets. Proposal: the owner's skip approval also checks NET-1 to NET-5 (a short practical check, reusing the NET rubrics). AP Cybersecurity Topics 1.4 and 1.5 come early in the course and reintroduce the essentials anyway.

## 5. Proposed formats

- **Rubrics:** one 4-level rubric per target (Beginning, Developing, Proficient, Advanced); Proficient equals the target. Stored in `resources/rubrics/cte/`.
- **Rationale:** one short cited paragraph per target in `curriculum/cte/rationale.md`, with "last verified" dates.
- **AI access best practices:** a short page, `curriculum/cte/ai-tool-access.md`, covering AI types, district provisioning, age terms for 13–17, data rules and sandboxing for agentic and attack labs.
- **Files:** `graduate-profile-cte.md`, `ap-csp.md`, `ap-networking.md`, `ap-cybersecurity.md`, `scope-and-sequence.md`, `rationale.md`, `ai-tool-access.md` in `curriculum/cte/`.
