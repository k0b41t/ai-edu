---
title: AP Networking Course Rebuild — Outline for Review
subtitle: Repo structure and unit-by-unit plan for k0b41t/apnet-course-repo. Draft for owner approval; nothing is written in full yet.
updated: 2026-12-06
---

**Framework basis:** College Board *AP Networking Course Framework* for the 2026–27 pilot. Checked against the owner's pilot copy (dated February 2026): same 22 topics and 60 learning objectives, word for word, and the same AI content (EK 1.1.A.7, LOs 2.4.A and 3.2.D). 2026–27 is the third and final pilot, and the course launches nationally in 2027–28. A final Course and Exam Description for the national launch hasn't been published yet. Exam format and weightings are also unpublished, and the framework's class-period counts are placeholders. Codes below are from V.1 and get rechecked when the final version comes out.

**AI targets:** NET-1 to NET-6 in `ai-edu/curriculum/cte/ap-networking.md`, linked by ID, never copied.

**Same conventions as AP CSP:** a folder per unit; a unit README with the header; one file per lesson; `labs/`, `projects/` and `handouts/` folders; course guide pages; AI by type with a no-AI path and written safeguards; College Board resources named, not copied; drafts published on the site.

## 1. Repo structure

```
apnet-course-repo/
├── README.md, CLAUDE.md, LICENSE
├── course-guide/
│   ├── pacing.md
│   ├── standards-map.md        # every CB topic/LO and NET target → lessons
│   ├── cb-resources.md         # AP Classroom, Progress Checks, unit scenarios
│   ├── ai-in-this-course.md    # AI types, access, safeguards; network-data redaction rule (NET-4)
│   ├── lab-safety-and-setup.md # lab network isolation, equipment, cabling safety, simulator setup
│   ├── skip-check.md           # practical check of NET-1–NET-5 for students skipping this course (proposed)
│   └── templates/              # same four templates as AP CSP
├── units/
│   ├── 01-my-connections/
│   ├── 02-my-shared-connections/
│   ├── 03-many-connections/
│   └── 04-global-connections/
└── handouts/                   # course-wide: troubleshooting log (from CSP Unit 5), AI-use log, redaction checklist
```

## 2. Year at a glance (about 175 days)

| When | Unit | Topics | Days (est.) |
|---|---|---|---|
| Aug–Sep | 1 · Managing My Connections | 1.1–1.4 | ~30 |
| Oct–Dec | 2 · Managing My Shared Connections | 2.1–2.6 | ~45 |
| Jan–Mar | 3 · Managing Many Connections | 3.1–3.6 | ~50 |
| Mar–Apr | 4 · Managing Our Global Connections | 4.1–4.6 | ~40 |
| May | Exam review, AP Exam (May 2028 for the first national cohort) | — | ~10 |

The day counts are my estimates, because the framework's period counts are placeholders. Each unit ends with the College Board's unit scenario as its project.

## 3. Unit-by-unit plan

### Unit 1 · Managing My Connections (~30 days)

| # | Lesson | CB topic (LOs) | Skills | AI targets |
|---|---|---|---|---|
| 1.0 | Course launch: lab rules, AI and network-data rules, troubleshooting log | — | 4.A, 4.B | NET-4 (rules introduced) |
| 1.1 | Fixing what's slowing me down: troubleshooting my device | 1.1 (1.1.A–C) | 3.A–3.D | **NET-1** (EK 1.1.A.7: AI as a troubleshooting aid, verified by hand) |
| 1.2 | Connecting and optimizing my device (secure Wi-Fi, speed and reliability) | 1.2 (1.2.A, 1.2.B) | 1.A–1.D | — |
| 1.3 | What could go wrong: device security needs | 1.3 (1.3.A, 1.3.B) | 2.A, 2.B | NET-3 (intro) |
| 1.4 | Locking it down: passwords, account security, wireless security | 1.4 (1.4.A–C) | 2.C, 2.D | — |
| Lab | Troubleshoot with and without AI: faults set up on lab devices | 1.1 | 3.A–3.D | **NET-1** (assessed) |
| Project | **Scenario 1A · The Case of the Sluggish Device:** device recovery walkthrough | 1.1–1.4 | all | NET-1 |

### Unit 2 · Managing My Shared Connections (~45 days)

| # | Lesson | CB topic (LOs) | Skills | AI targets |
|---|---|---|---|---|
| 2.1 | Missed connection: troubleshooting a small office/home office (SOHO) network | 2.1 (2.1.A, 2.1.B) | 3.A–3.D | NET-1 |
| 2.2 | Identification needed: MAC and IP addresses, IPv4 types, documenting a network | 2.2 (2.2.A–D) | 1.A, 1.C | **NET-4** (documentation drafted with AI plus a redaction check) |
| 2.3 | Smart moves: endpoints, transmission media, static vs. dynamic addressing | 2.3 (2.3.A–C) | 1.B | — |
| 2.4 | Leveling up: evaluating AI network designs; configuring a media server | 2.4 (2.4.A, 2.4.B) | 1.B, 1.C | **NET-2** |
| 2.5 | Guarding my network: SOHO vulnerabilities and controls | 2.5 (2.5.A, 2.5.B) | 2.A, 2.B | NET-3 |
| 2.6 | Applying defense: firewalls and segmentation | 2.6 (2.6.A, 2.6.B) | 2.B, 2.C | — |
| Lab | Prompt for a SOHO design, then critique and build it in the lab or simulator | 2.4 | 1.B–1.D | **NET-2** (assessed) |
| Project | **Scenario 2A · Computer Lab Disconnected:** network troubleshooting incident report, written as a team using AI as a collaboration tool | 2.1–2.6 | 4.A–4.D | **NET-4** (assessed) |

### Unit 3 · Managing Many Connections (~50 days)

| # | Lesson | CB topic (LOs) | Skills | AI targets |
|---|---|---|---|---|
| 3.1 | Planning a network: devices and connections for a scenario | 3.1 (3.1.A, 3.1.B) | 1.B | NET-6 (what AI services need from a network) |
| 3.2 | Switching and topologies; evaluating an AI-generated LAN configuration | 3.2 (3.2.A–D) | 1.A, 1.B | **NET-2** (LO 3.2.D) |
| 3.3 | Connecting, configuring and verifying: IP addresses, same network or not, building a LAN (cabling), guest and internal wireless | 3.3 (3.3.A–D) | 1.C, 1.D | — |
| 3.4 | Building the boundaries: segmentation threats and controls, subnetting | 3.4 (3.4.A–C) | 2.A–2.C | NET-3 |
| 3.5 | Controlling the traffic: MAC filtering, choosing firewalls, firewall rules | 3.5 (3.5.A–C) | 2.B–2.D | **NET-3** (mitigations with and without AI) |
| 3.6 | Restored connections: documenting, diagnosing and fixing a segmented LAN | 3.6 (3.6.A–C) | 3.A–3.D | NET-1, NET-4 |
| Lab | Cable and build a LAN (cabling safety); subnetting practice | 3.3, 3.4 | 1.C, 1.D | — |
| Lab | Mitigation plans: your own vs. AI-assisted, for a segmented LAN | 3.4, 3.5 | 2.B | **NET-3** (assessed) |
| Project | **Scenario 3A · Game Day Network Design:** event network document (team) | 3.1–3.6 | all | NET-2, NET-4, NET-6 |

### Unit 4 · Managing Our Global Connections (~40 days)

| # | Lesson | CB topic (LOs) | Skills | AI targets |
|---|---|---|---|---|
| 4.1 | When networks break or fail: the CIA triad, the cost of downtime | 4.1 (4.1.A, 4.1.B) | 2.A, 3.A | NET-1 |
| 4.2 | Protocols and the OSI and TCP/IP models; troubleshooting by layer | 4.2 (4.2.A–C) | 3.B | NET-1 |
| 4.3 | Tools of network analysts: the command line (navigating; secure file transfer with sftp) | 4.3 (4.3.A, 4.3.B) | 1.C | — |
| 4.4 | How data travels the Internet: routing, metrics, tracing paths | 4.4 (4.4.A–C) | 1.A, 3.A | — |
| 4.5 | Monitoring and defending a large network: threats, controls, IDS/IPS logs, VLANs | 4.5 (4.5.A–D) | 2.A–2.B, 3.A | **NET-5** (how machine learning flags unusual traffic; false alarms), NET-3 |
| 4.6 | Designing for reliability and growth: IPv6, availability | 4.6 (4.6.A, 4.6.B) | 3.B | **NET-6** (AI on the network: cloud vs. local, bandwidth, latency) |
| Lab | IDS alerts: sort true alarms from false ones on recorded lab traffic, using an AI-enabled detection tool run locally | 4.5 | 3.A | **NET-5** (assessed) |
| Lesson | AI in network jobs (pathway extension) | — | — | **NET-6** (assessed: plan note plus career brief) |
| Project | **Scenario 4A · Grocery Store Downtime:** incident evidence and impact report | 4.1–4.2 | all | NET-1 |

## 4. Coverage check

- All 22 College Board topics (1.1–1.4, 2.1–2.6, 3.1–3.6, 4.1–4.6) have a lesson. Every LO in the framework is placed (3.4 ends at 3.4.C; 4.3 has 4.3.A and 4.3.B only).
- All 6 NET targets are placed and assessed:

| Target | Where assessed |
|---|---|
| NET-1 | Unit 1 lab |
| NET-2 | Unit 2 lab |
| NET-3 | Unit 3 lab |
| NET-4 | Unit 2 project |
| NET-5 | Unit 4 IDS lab |
| NET-6 | Unit 4 plan note and career brief |

- The four "with or without AI" skills (1.B, 2.B, 3.B and Collaborate 4.C) each get explicit with/without-AI activities.

## 5. Safety rules (written into every lab)

- Labs run only on an **isolated lab network** or in a **network simulator**, never on the live school network or a home network.
- No scanning, sniffing or configuration changes outside the lab. Packet captures happen only on lab traffic.
- **Network data stays out of outside AI tools** (NET-4): no passwords, keys, real internal addresses or configurations. Students redact first, or use a local model.
- **Agentic tools** run only inside a simulator or isolated lab, with no access to real accounts.
- **Cabling and hardware:** safety gear, no work on powered equipment, and the console cable and power rules from the lab safety page.

## 6. Decisions (settled 2026-12-06)

1. **Lab equipment:** MikroTik hardware (routers, switches, access points) running RouterOS, plus RouterOS in virtual machines (Cloud Hosted Router) for individual practice and larger topologies. The College Board's examples use generic or other vendors' commands, so lessons map them to RouterOS equivalents.
2. **Raspberry Pis:** used for small servers and projects (for example, a media server, an SFTP server, a log or monitoring host). Industry equipment is used for routing, switching and wireless.
3. **Skip check:** included in this repo as `course-guide/skip-check.md`.
4. **Pacing:** about 30 / 45 / 50 / 40 days by unit, as proposed.
