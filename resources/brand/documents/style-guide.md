# Document style guide

How AI Education documents look and read. It starts with **Student Guides** (agreed 2026-12-08, Phase UX-1); other document types will be added here as they are settled.

| File | What it is |
|---|---|
| `student-guide-template.md` / `.pdf` | Every component on placeholder text. Copy the `.md` to start a new guide. |
| `tools/md2pdf.py` | Turns a guide's markdown into the branded PDF. The style lives in its code. |
| `fonts/` | The four font families (official, unmodified files) and their Open Font Licenses. |
| `images/` | Placeholder images for the template. |

**First example in use:** the Bot Builder student guide in `k0b41t/apcsp-course-repo` (`projects/bot-builder/student-guide.md` and `.pdf`).

## How to make a Student Guide

1. Copy `student-guide-template.md` next to the project it belongs to, as `student-guide.md`.
2. Fill in the front matter and replace the placeholder text. Leave out optional sections; don't rename them.
3. Generate the PDF: `python3 resources/brand/documents/tools/md2pdf.py path/to/student-guide.md` (needs Python 3 with `reportlab`, `markdown-it-py` and `Pillow`).
4. Commit the `.md` and the `.pdf` together. The `.md` is also the guide's web page, so it is the accessible version for screen readers.

Images in a guide use their full `https://raw.githubusercontent.com/...` address, so they show on GitHub, on the website and in the PDF.

## What a Student Guide is

A Student Guide is what a teacher hands to students or teams. It states **goals, limits, checkpoints and how work is scored**, and leaves the plan to students. It never walks through the steps: the walkthrough and hints live in the matching **teacher guide** (the project's `README.md`).

**Voice:** "you" and "your team." Short sentences. Bold a key term the first time it appears, and use bold leads in rule lists. Plain words, no idioms, so guides are ready to translate (Spanish runs about 25% longer; every box grows to fit).

**Section order** (same names in every guide; optional sections are left out, never renamed):

| # | Section | |
|---|---|---|
| 1 | **Your mission** (the mission box) | Required, always first |
| 2 | What you get (parts, data, starter files) | Optional |
| 3 | Rules | Optional |
| 4 | Checkpoints | Required |
| 5 | Questions to plan with | Optional |
| 6 | Toolbox | Optional |
| 7 | Turn in | Required |
| 8 | Reflection | Optional |
| 9 | How you'll be scored | Required, always last |
| 10 | Credits line | Required |

## Page

- US Letter, made for screens first. Side margins 0.375 in; top and bottom 0.7 in. Every page also prints cleanly in grayscale. The mission box starts 0.31 in below the title bar's gradient bar, so it doesn't crowd it.
- **Title bar (page 1):** Night background, 1.55 in tall, with a 5 pt brand gradient bar below it. Left to right: the logo tile; a label in Lexend 9 pt cyan capitals ("AI EDUCATION · STUDENT GUIDE"); the title in Orbitron Bold 27 pt white; the meta line in Atkinson Hyperlegible 11 pt lavender (#c9c4f5). Meta fields always in this order: **type · time · grouping · course**.
- **Band robot:** the grade band's robot sits on the right of the title bar, centered on the logo's line, with a label below it ("PROTO · GRADES 9–12"). Set by `band` in the front matter. Only Proto (9–12) shows a face; Blip, Ping and Jank show icons only.
- **Later pages:** a 6 pt brand gradient bar at the top edge, then the title (left) and document type (right) in 9 pt muted gray.
- **Footer (every page):** a thin rule, then "Title · Document type · Course" on the left and "Updated [date] · Page n of N" on the right, 9 pt muted gray.

## Type

| Role | Font | Size |
|---|---|---|
| Title | Orbitron Bold | 27 pt (title bar and key numbers only) |
| Section headings | Lexend SemiBold | 16 pt |
| Subheadings | Lexend SemiBold | 13 pt |
| Box labels | Lexend SemiBold, capitals, letter-spaced | 15 pt (mission), 11 pt (callouts) |
| Body | Atkinson Hyperlegible | 12 pt, 16.8 pt leading |
| Mission text | Atkinson Hyperlegible | 12.5 pt |
| Tables | Atkinson Hyperlegible; headers Lexend | 10 pt |
| Captions, footer | Atkinson Hyperlegible | 9–9.5 pt, muted gray |
| Code | JetBrains Mono | 9.5 pt blocks, 10.2 pt inline |

- **Nothing smaller than 9 pt.**
- Capital, letter-spaced labels only for 1–3 words (box labels, the title bar label).
- Orbitron only at large sizes. It's a display font, not for reading.

## Color

| Token | Hex | Use |
|---|---|---|
| Night | `#0f1020` | Title bar, all heading and body text |
| Cyan | `#22d3ee` | Mission box line, bullets, checkboxes, code-block edge, title bar label |
| Purple | `#a78bfa` | Tip callouts |
| Magenta | `#f472d0` | Heads-up callouts |
| Brand gradient | cyan → purple → magenta | Title bar bar, page-top bar, heading rule, mission box edge, key-number accents |
| Muted gray | `#5b6078` | Captions, footer, running header |
| Rule gray | `#dfe1ee` | Table lines, borders |
| Link purple | `#6d28d9` | Links, underlined |
| Tints | cyan `#f2fcfe`, lavender `#f8f6ff`, pink `#fef6fb` | Box backgrounds |
| Table header / stripe | `#eefafd` / `#f1f0f9` | Tables |
| Scoring header | `#0b4a5c` → `#2a1a6b` gradient | The scoring table only |

- The bright brand colors decorate; they are never used for text on white. Every text color meets WCAG AA contrast.
- Color is never the only signal: callouts have labels, bug cards say "Bug."
- **Cyan belongs to the mission.** Keep other boxes in lavender or pink so the mission stays the first thing students see.

## Components

| Component | How to write it in markdown | Look |
|---|---|---|
| **Mission box** | `> **Your mission**` then paragraphs | Cyan tint, 6 pt gradient left edge, capital label, thin cyan line fading out over 60% of the box. One per guide, always first. |
| **Key numbers** | `stats:` in front matter, `"number \| label"`, up to 4 | White tiles under the mission box, Orbitron numbers. Optional. |
| **Section heading** | `## Heading` | Lexend 16 pt with the **heading rule**: a 1.8 pt line running the full brand gradient and fading to white over 66% of the page width. Never left alone at the bottom of a page. |
| **Subheading** | `### Heading` | Lexend 13 pt, no rule. |
| **Bullets / numbers** | `-` / `1.` | Cyan dots; cyan Lexend numerals. |
| **Callouts** | `> **Tip**`, `> **Heads up**`, `> **Note**` | Tip and Note: lavender tint, purple edge. Heads up: pink tint, magenta edge. About two per page at most. |
| **Code block** | ```` ```text Label ```` | Light gray-blue box, cyan left edge, optional capital label. |
| **Inline code** | `` `code` `` | JetBrains Mono on a light gray tint. |
| **Figure** | `![Figure 1. Caption.](raw URL)` | Up to 82% of the text width and 2.2 in tall; caption below in 9.5 pt gray with a bold "Figure n." |
| **Table** | Markdown table | Tinted header row, every other row striped, 10 pt. Tables with 3 or more columns get a bold first column. Long tables continue on the next page with the header repeated. |
| **Scoring table** | A table whose header includes "Proficient" | Cyan-to-purple gradient header with white text; levels **Beginning, Developing, Proficient, Advanced**, left to right, matching the guide's rubrics. |
| **Checklist** | `- [ ] item` | Cyan checkbox squares. Used for "Turn in." |
| **Answer boxes** | A numbered list under `## Reflection` | Fillable text boxes students type into. |
| **Credits** | Last paragraph | Who made the materials, their license, and a link to the guide. |

## Accessibility

- The markdown file is the accessible version (it becomes a web page). The PDF has real text, links and fillable fields, but it is not tagged for screen readers.
- Images need captions that say what they show.
- Keep line length readable: 12 pt body text on the narrow margins gives about 100 characters per line; don't go smaller.

## Fonts and licenses

Orbitron, Lexend, Atkinson Hyperlegible and JetBrains Mono are all under the SIL Open Font License (texts in `fonts/`). The files here are the official releases, unmodified. Orbitron's license reserves its name for unmodified files, so don't edit or convert these fonts; download a new official file instead.

## Still to decide

- Styles for other documents: teacher guides, handouts, family and administrator documents.
- Whether the website adopts these document fonts (it uses Space Grotesk headings today).
- Robot marks for Ping (3–5) and Jank (6–8) once their art is approved.
