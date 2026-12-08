# Outline: Exploring Computer Science (grade 8 CTE) and the AI Unit (approved, pending Phase X)

Approved by the owner on 2026-12-07, pending Phase X (character design). The structure below is settled. The AI Unit's name, the robot-pet character and how it threads through the lessons will be decided in Phase X and added when the lessons are written. ECS will be built in `k0b41t/ecs-course-repo` and the AI Unit in `curriculum/6-8/ai-unit/`, one unit at a time.

**Decisions since draft 2:** HTML/CSS and Python both use CodeHS, for ease of use (middle school funding is an open question; the setup guide will include a no-cost fallback). The owner prefers the working title "Teach an AI" and a robot-pet theme that keeps the character clearly a machine; both are settled in Phase X.

## Who this is written for

The course is moving to a middle school whose teacher may be new to these tools. So every unit includes:

- **A teacher guide with each lesson:** step by step, what to say and do, what students produce, and what to do when something goes wrong.
- **A setup guide for each tool** (Google Sites, CodeHS, spreadsheets and slides, RoboBlocky, the no-code model trainer), written for someone using it for the first time.
- **Ready-to-use materials:** handouts, project briefs, checklists and rubrics, all printable.
- **The fewest possible tools:** Google Sites for the portfolio and CodeHS for all coding, so the teacher learns a small set well.

---

# Part A · Exploring Computer Science (grade 8 CTE elective, one year)

| | |
|---|---|
| **Grade** | 8 (CTE elective), one year, about 170 hours (about 5 hours a week, two 18-week semesters, finals in week 18) |
| **Approach** | Project-based. Each unit is one project (or a few linked builds) that ends in something students add to their portfolio website. |
| **Pacing** | Based on the owner's ECS pacing guide and teaching practice. The guide's topics are kept as the skills inside each project; the order and the project framing follow the owner's course. The guide itself is not copied into the repo. |
| **Tools** | Google Sites (portfolio), the district's spreadsheet and slide software, CodeHS (HTML/CSS and Python, district accounts), Barobo robots with RoboBlocky (CSTEM Challenge), a no-code model trainer that needs no account (AI Unit) |
| **Milestones** | All eight end-of-grade-8 milestones (G1–G8), assessed with the grade 6–8 rubrics. Most are assessed in the AI Unit; the other units reinforce them. |
| **AI rules** | Hands-on AI only with district tools provisioned for under-13 use; otherwise teacher demonstrations or unplugged activities. Model training uses objects, drawings or sounds, never faces or voices. Students don't use coding assistants; they check AI-written code the teacher shows them. Students don't make AI images or video; those are taught as detection and harms only. Every AI activity has a no-AI alternative. |

## Semester 1

### Unit 1 · Portfolio Website (weeks 1–5, about 25 hours)

**Project:** a personal portfolio site in Google Sites that grows all year. HTML and CSS basics are learned in CodeHS so students see how web pages are built.

| Skills (from the guide's Web Design unit) | AI woven in | Milestones |
|---|---|---|
| HTML, CSS, links and navigation, page layout, graphic design, image galleries | The class AI rule and a one-sentence disclosure frame, used all year; a "How I use AI" page on every portfolio | G5·8 |
| | Image credit: where did this image come from? Clues that an image may be AI-made (detection only) | G4·8 |
| | Teacher demonstration: AI-written HTML; students find what's wrong or missing | G3·8, G4·8 |

### Unit 2 · PC Hardware and Productivity (weeks 6–11, about 30 hours)

**Project:** three PC builds documented in spreadsheets, each with parts, prices and reasons. Build 3 is a client scenario: a graphic designer's workstation on a $5,000 budget, presented with slides. All three go on the portfolio.

| Skills (from the guide's Human Computer Interaction unit) | AI woven in | Milestones |
|---|---|---|
| Computer parts and what they do; spreadsheets (formulas, charts); slides and presenting | Where AI actually runs: processors, graphics cards and AI chips in a PC vs data centers | G1·8, G8·8 |
| | Price vs performance: graph the parts, fit a trend line, predict, and say how sure the prediction is | G2·8 |
| | Teacher demonstration: ask a chat assistant for a build, then check its parts, prices and compatibility | G3·8, G4·8 |
| | Power use: compare a PC's wattage with a data center's | G8·8 |
| | A disclosure slide in the Build 3 presentation | G5·8 |

### Unit 3 · Cybersecurity, Cyber Hygiene and CyberPatriot (weeks 12–17, about 30 hours)

> **Note for administrators and teachers:** the owner added this unit and the CyberPatriot introduction so that middle school ECS lines up with the high school Digital Technology pathway (AP CSP → AP Networking → AP Cybersecurity). It is a pathway choice, not a recommendation drawn from AI-education research.

**Project:** a "cyber safety guide" for a younger student or family member (a portfolio page), plus CyberPatriot-style practice: securing a practice computer with a checklist. Schools may also field an optional CyberPatriot Middle School Division team.

| Skills | AI woven in | Milestones |
|---|---|---|
| Passwords and multifactor sign-in, updates, phishing and social engineering, personal information online, securing a computer (CyberPatriot-style checklists) | AI-made phishing and scams; voice cloning and impersonation (detection and harms only, fictional examples) | G6·8, G4·8 |
| | What apps and AI tools collect about users (fictional profiles); why a chatbot is a program and not a friend or counselor | G6·8 |

Week 18: semester 1 finals and portfolio update.

## Semester 2

### Unit 4 · Python Programming (weeks 1–8, about 40 hours)

**Project:** an image-filter app in CodeHS. Advanced students extend it with extra filters or an interactive interface.

| Skills (from the guide's Python unit) | AI woven in | Milestones |
|---|---|---|
| Output, variables, input, operators, conditionals, loops, functions, strings, lists | Comments that disclose any AI help, using the class frame | G5·8 |
| | Conditionals: write a rule-based classifier | G1·8 |
| | Loops: **check the AI's code**, finding bugs in AI-written loops the teacher shows | G4·8 (CSTA MS-PRO-RD-18) |
| | Image filters: pixels are numbers, which is also how an AI model "sees" a picture | G1·8 |

### Unit 5 · The AI Unit (weeks 9–11, about 15 hours)

The shared AI Unit from Part B. In ECS, students can add an optional Python extension: compare their rule-based classifier from Unit 4 with the trained model.

### Unit 6 · Robotics and the CSTEM Challenge (weeks 12–17, about 30 hours)

**Project:** Barobo robots programmed in RoboBlocky, timed to the district's CSTEM Challenge. Robotics gives up about a week and a half to make room for the AI Unit.

| Skills (from the guide's Robotics unit) | AI woven in | Milestones |
|---|---|---|
| Robot hardware, movement, sensors, sequences, challenge tasks | Sensors and perception: how a robot senses the world compared with how a trained model recognizes things | G1·8 |
| | Rule-based autonomy vs a learned model: which would you trust for this task, and why? | G1·8 |
| | Automation and jobs: what robots and AI create, change or replace | G8·8 (MS-SOC-CE-45) |

Week 18: semester 2 finals and the final portfolio.

### What changed from the pacing guide

- **Web Design moves first** so the portfolio holds every later project.
- **Problem Solving (the guide's Unit 2)** is not a separate unit. Its time goes to Build 3 presentations and the Cybersecurity unit. Its AI-related ideas (rules versus data, sorting versus classifying) move into the Python unit and the AI Unit.
- **Data Analysis** is replaced by the AI Unit, which covers data collection, accuracy and analysis inside an AI project. Data and prediction (G2) also appear in the PC build spreadsheets.
- **Robotics** uses Barobo robots and RoboBlocky for the CSTEM Challenge instead of Lego NXT.

---

# Part B · The AI Unit (working title "Teach an AI"; final name in Phase X)

| | |
|---|---|
| **Where it lives** | `ai-edu/curriculum/6-8/ai-unit/`, course-neutral, so ECS, a wheel elective or any middle school class can use it |
| **Length** | 15 class sessions of about an hour (about 3 weeks) |
| **Students** | Mixed grades 6–8 in the wheel; grade 8 in ECS. Designed for students under 13. |
| **Devices** | Works with **one teacher computer and a projector**. Student devices are optional. |
| **AI used** | A no-code model trainer that needs no account and trains on the device (teacher demonstration, or students on school devices), and one teacher demonstration of a chat assistant. Every activity has an unplugged version. |
| **Milestones** | Aims at the end-of-grade-8 milestones for G1–G8, scored on the grade 6–8 rubrics (a sixth grader at Developing is on track) |

**The project:** teams pick a sorting problem at school, such as recycling vs trash vs compost from pictures of objects, hand-drawn signs, or everyday sounds. They sort it first with rules, then teach a machine with examples, test it, find what it gets wrong, retrain it, write a "model card," decide whether the school should use it, and present.

| Day | Session | Milestones |
|---|---|---|
| 1 | What counts as AI? Spot AI in everyday tools | G1 |
| 2 | Rules vs examples: an unplugged sorting game, with people as the "machine" | G1 |
| 3 | Pick a problem and plan the examples. Why we never use faces or voices | G6, G7 |
| 4 | Collect examples (objects, drawings or sounds) | G2 |
| 5 | Train version 1 and try it | G1 |
| 6 | Test on new cases; accuracy as a rate; how sure is it? | G2 |
| 7 | Who or what does it get wrong? Lopsided examples | G7 |
| 8 | Retrain with better examples and compare | G7 |
| 9 | Teacher demonstration: ask a chat assistant why the model fails, then check its answer | G3, G4 |
| 10 | Write a model card: what it's for, what it gets wrong, what it should not be used for | G7 |
| 11 | Should our school use it? Benefits, harms, energy and water | G8 |
| 12 | Jobs: whom would this help or replace? | G8 |
| 13 | Build the presentation, including an AI-use disclosure | G5 |
| 14 | Presentations | all |
| 15 | Reflection and rubric self-check; catch-up | all |

**No-AI path:** the whole project runs unplugged, with card decks and students acting as the "model." The teacher can also run all training as a demonstration.

**Teacher materials:** a day-by-day guide with scripts, a printable sorting deck, an example tracker, an accuracy table, a model card template, a presentation checklist and the rubric.

---
