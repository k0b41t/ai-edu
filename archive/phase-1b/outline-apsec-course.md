---
title: AP Cybersecurity Course Rebuild — Outline for Review
subtitle: Repo structure and unit-by-unit plan for k0b41t/apsec-course-repo. Draft for owner approval; nothing is written in full yet.
updated: 2026-12-06
---

**Framework basis:** College Board *AP Cybersecurity Course and Exam Description*, effective fall 2026. This is the final CED. The course launched in 2026–27, and the first exam is May 2027.

- **Units:** five units with suggested class periods: Unit 1 ~10, Unit 2 ~21, Unit 3 ~26, Unit 4 ~23, Unit 5 ~30 (about 110 periods of required content).
- **Skills:** 1 Analyze Risk, 2 Mitigate Risk, 3 Detect Attacks, 4 Collaborate.
- **Exam:** 2 hours 10 minutes. Section I is 60 multiple-choice questions (70%, all five units). Section II is one free-response question, Device Security Analysis (30%).

**Source check (2026-12-06):** NIST's Cyber AI Profile (IR 8596) is still a preliminary draft, so it stays on the watch list.

**AI targets:** SEC-1 to SEC-7 in `ai-edu/curriculum/cte/ap-cybersecurity.md`, linked by ID, never copied.

**Conventions:** the same as AP CSP and AP Networking (folder per unit, templates, AI by type with a no-AI path, College Board resources named not copied, drafts published on the site), plus the **attack-lab safety rules** (authorization, isolation, consent) written into every hands-on lab.

## 1. Repo structure

```
apsec-course-repo/
├── README.md, CLAUDE.md, LICENSE
├── course-guide/
│   ├── pacing.md
│   ├── standards-map.md         # every CB topic/LO and SEC target → lessons
│   ├── cb-resources.md          # AP Classroom, unit scenarios, exam format
│   ├── ai-in-this-course.md     # AI types, access, safeguards
│   ├── attack-lab-safety.md     # authorization, isolation, consent; lab agreement; what is never allowed
│   ├── lab-platform.md          # isolated cyber lab: MikroTik gear, virtual lab (Linux and RouterOS VMs), local model server; Pis for small projects
│   └── templates/
├── handouts/                    # risk report template, AI-use log, finding-verification log, lab agreement
└── units/
    ├── 01-introduction-to-security/
    ├── 02-securing-spaces/
    ├── 03-securing-networks/
    ├── 04-securing-devices/
    ├── 05-securing-applications-and-data/
    └── 06-after-the-exam/       # SEC-6 recommendation and SEC-7 career plan (proposed)
```

## 2. Year at a glance (about 175 days)

| When | Block | CB periods | Our days (est.) |
|---|---|---|---|
| Aug–Sep | Unit 1 · Introduction to Security (plus lab safety and virtual lab orientation) | ~10 | ~16 |
| Sep–Oct | Unit 2 · Securing Spaces | ~21 | ~24 |
| Nov–Jan | Unit 3 · Securing Networks | ~26 | ~34 |
| Jan–Mar | Unit 4 · Securing Devices | ~23 | ~30 |
| Mar–Apr | Unit 5 · Securing Applications and Data | ~30 | ~40 |
| May | Exam review and AP Exam | — | ~10 |
| After the exam | Unit 6 (proposed): SEC-6 AI recommendation, SEC-7 career plan, capstone | — | ~15 |
| — | Buffer | — | ~6 |

The extra days beyond the College Board's periods go to hands-on labs, the AI targets and the unit scenarios.

## 3. Unit-by-unit plan

### Unit 1 · Introduction to Security (~16 days)

| # | Lesson | CB topic (LOs) | AI targets |
|---|---|---|---|
| 1.0 | Course launch: attack-lab safety (authorization, isolation, consent), professional norms and laws, AI rules; lab accounts and virtual lab orientation | — | SEC-6 (norms introduced) |
| 1.1 | Understanding social engineering | 1.1 (1.1.A–C) | — |
| 1.2 | Suspicious website logins | 1.2 (1.2.A–C) | — |
| 1.3 | Best practices for public networks | 1.3 (1.3.A–C) | — |
| 1.4 | AI-based cybersecurity attacks: voice cloning, impersonation, AI-written phishing, AI recon and malware; prompt extraction and data poisoning | 1.4 (1.4.A, 1.4.B) | **SEC-2**, SEC-3 (intro) |
| 1.5 | Leveraging AI in cyber defense | 1.5 (1.5.A, 1.5.B) | **SEC-4** (intro) |
| Lab | Spot the AI-enabled attack: messages and recordings (synthetic or consented samples only) | 1.4 | **SEC-2** (assessed) |
| Scenarios | 1A–1E as short in-class cases (1D: AI-powered cyberattacks; 1E: AI-powered cyber defense) | 1.1–1.5 | SEC-1, SEC-2, SEC-4 |

### Unit 2 · Securing Spaces (~24 days)

| # | Lesson | CB topic (LOs) | AI targets |
|---|---|---|---|
| 2.1 | Cyber foundations: social engineering, adversaries, attack phases, risk assessment and management, control types, defense in depth | 2.1 (2.1.A–G) | **SEC-1** (risk with and without AI) |
| 2.2 | Physical vulnerabilities and attacks | 2.2 (2.2.A–C) | SEC-1 |
| 2.3 | Protecting physical spaces | 2.3 (2.3.A, 2.3.B) | SEC-6 (privacy of cameras and facial recognition) |
| 2.4 | Detecting physical attacks | 2.4 (2.4.A–C) | — |
| Project | **Scenario 2A · Securing Xtensr Labs:** risk report with your own analysis, an AI-assisted analysis, and what each caught or missed (team) | 2.1–2.4 | **SEC-1** (assessed) |

### Unit 3 · Securing Networks (~34 days)

| # | Lesson | CB topic (LOs) | AI targets |
|---|---|---|---|
| 3.1 | Network vulnerabilities and attacks; risk documentation (vulnerability scanning only against the lab's target virtual machines) | 3.1 (3.1.A–C) | SEC-1 |
| 3.2 | Managerial controls and wireless security (MikroTik access point) | 3.2 (3.2.A, 3.2.B) | — |
| 3.3 | Segmentation | 3.3 (3.3.A, 3.3.B) | — |
| 3.4 | Firewalls: types, ACLs, placement, configuration (MikroTik) | 3.4 (3.4.A–D) | **SEC-4** (AI reviews a rule set; students verify) |
| 3.5 | Detecting network attacks: automated tools, SIEM, NIDS/NIPS, **AI threat detection and alert thresholds**, log and packet-capture analysis (Wireshark on lab traffic) | 3.5 (3.5.A–E; EK 3.5.B.1–4) | **SEC-5** |
| Lab | AI reviews our firewall rules: confirm, reject or "needs evidence" for each finding | 3.4 | **SEC-4** (assessed) |
| Lab | Set the threshold: scored events, missed attacks vs. false alarms (builds on the AP Networking anomaly lab) | 3.5 | **SEC-5** (assessed) |
| Project | Choose from Scenario 3A (patient medical data), 3B (secure wireless network) or 3C (naval submarine network) | 3.1–3.5 | SEC-1, SEC-6 |

### Unit 4 · Securing Devices (~30 days)

| # | Lesson | CB topic (LOs) | AI targets |
|---|---|---|---|
| 4.1 | Device vulnerabilities and attacks; malware types | 4.1 (4.1.A–D) | SEC-2 (AI-assisted malware) |
| 4.2 | Authentication: hashing, password attacks (cracking only lab-made hashes of made-up passwords), authentication types, login settings | 4.2 (4.2.A–D) | — |
| 4.3 | Protecting devices: managerial controls, anti-malware, updates, host firewall (on a Linux lab VM) | 4.3 (4.3.A–D) | SEC-4 |
| 4.4 | Detecting attacks on devices: EDR, password-attack indicators in logs | 4.4 (4.4.A–D) | SEC-4, SEC-5 |
| Project | Scenario 4A (connected farm equipment), 4B (authentication settings) or 4C (log analysis for indicators of compromise); practice for the Device Security Analysis free-response question | 4.1–4.4 | SEC-1 |

### Unit 5 · Securing Applications and Data (~40 days)

| # | Lesson | CB topic (LOs) | AI targets |
|---|---|---|---|
| 5.1 | Application and data vulnerabilities and attacks | 5.1 (5.1.A–C) | SEC-3 (attacks on AI apps as application attacks) |
| 5.2 | Data states and classification, managerial and access controls, Linux permissions (`ls -l`, `getfacl`, `chmod`) | 5.2 (5.2.A–D) | SEC-6 |
| 5.3 | Protecting stored data: symmetric encryption | 5.3 (5.3.A, 5.3.B) | — |
| 5.4 | Asymmetric cryptography | 5.4 (5.4.A–C) | — |
| 5.5 | Protecting applications: secure by design and by default; input sanitization, including for AI apps | 5.5 (5.5.A, 5.5.B) | **SEC-3** |
| 5.6 | Detecting attacks on data and applications: honeypots, hashes, log analysis | 5.6 (5.6.A–E) | SEC-4 |
| Lab | Prompt injection against a sandboxed AI app on a **local model**, then layered controls (input handling, least privilege for the agent, human approval) until the attack fails | 5.1, 5.5 | **SEC-3** (assessed) |
| Project | Scenario 5A (protecting sensitive data) or 5B (sending encrypted messages) | 5.1–5.6 | SEC-1 |

### Unit 6 · After the Exam (proposed, ~15 days)

| # | Lesson | AI targets |
|---|---|---|
| 6.1 | Law, policy and AI in security work: privacy law, acceptable use, authorization limits | SEC-6 |
| 6.2 | Recommendation: an AI security tool or AI use policy for a scenario organization | **SEC-6** (assessed) |
| 6.3 | AI and cybersecurity careers; NICE work roles; credential and next steps | **SEC-7** (assessed) |
| 6.4 | Capstone presentations | All |

## 4. Coverage check

- All 24 College Board topics (1.1–1.5, 2.1–2.4, 3.1–3.5, 4.1–4.4, 5.1–5.6) have a lesson.
- All 7 SEC targets are assessed once:

| Target | Where assessed |
|---|---|
| SEC-1 | Unit 2 project |
| SEC-2 | Unit 1 lab |
| SEC-3 | Unit 5 lab |
| SEC-4 | Unit 3 firewall-review lab |
| SEC-5 | Unit 3 threshold lab |
| SEC-6 | Unit 6 recommendation |
| SEC-7 | Unit 6 career plan |

- The skip-check students (from AP CSP) get the AI essentials again in Topics 1.4–1.5.

## 5. Attack-lab safety (in every hands-on lab)

1. **Authorization:** attack techniques run only against systems the class owns: the lab's target virtual machines, lab MikroTik gear, and the local-model sandbox. Never school systems, outside services or other people.
2. **Isolation:** attack labs run on the lab Wi-Fi or lab network with no route to the school network or the Internet during the lab. AI models and agents used for attack practice run locally.
3. **Consent:** no one's real voice, face or identity is cloned or imitated. Demonstrations use synthetic examples or the teacher's own consented samples.
4. **What's never allowed:** using course techniques outside the lab, keeping copies of attack tools on personal devices, attacking another team's virtual machines unless the teacher has set up that exercise, and sharing captured data.

## 6. Decisions (settled 2026-12-06)

1. **Lab platform:** MikroTik equipment (routers, switches, access points) and an isolated virtual lab: Linux and RouterOS virtual machines and target containers on a teacher-managed host, reset from snapshots. Raspberry Pis are used for small projects when needed.
2. **Isolation (best practice):** a dedicated lab network with no route to the school network. Lab Wi-Fi uses WPA2/WPA3 with lab-only SSIDs at low power. Any Internet access goes through one teacher-controlled gateway, and it's off during attack labs.
3. **Local model:** a small open-weight model on a teacher-managed lab server inside the isolated lab, reached through a classroom web page with no student accounts. Prompts and logs stay on the server. A mock version makes the lab work with no model.
4. **Unit 6 after the exam:** yes (SEC-6, SEC-7, capstone).
5. **Pacing:** as proposed; minor tweaks are fine.
