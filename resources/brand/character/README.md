# Learning robots: character guide

The guide's learning robots, one family that grows up from TK to grade 12. This folder holds the approved art, the tools that make it, and the rules for using it. First full version 2026-12-08 (Phase UX-1b); the owner may revise it in a later pass.

Reference sheet: [`reference-sheet.png`](reference-sheet.png) (front views, poses and a whiteboard drawing guide), made by `tools/reference_sheet.py`.

## 1. The family at a glance

Each grade gets a new robot (a new "kernel") with more built-in features, named for its band and numbered by grade.

| Band | Robot | Versions | Upgrade | Screen | Approved poses |
|---|---|---|---|---|---|
| TK–2 | **Blip** | Blip TK, Blip K, Blip 1, Blip 2 | The base: a monitor on peg legs, one antenna | Icons, dark ink | confused, learning, sorting, retrained |
| 3–5 | **Ping** | Ping 3, 4, 5 | Treads and a dish antenna; a card slot | Icons, dark ink | ping, learning, sorting, retrained |
| 6–8 | **Jank** | Jank 6, 7, 8 | Senses: a two-lens camera pod and a speaker grille | Icons, light ink on a blue screen | v1, listening, testing, v2 |
| 9–12 | **Proto** | Proto 9–12 | Every input and output upgraded: sensor array, mic grilles, ports, hover base, big curved screen | Faces (eyes) | ready, scanning, error, upgraded |

**One family, growing up.** Every robot is a screen-faced machine with a cyan rim light on one side and magenta on the other. No robot has arms. Hover and the big curved screen stay Proto's. Ping's working image has a dish and a whip antenna; Jank's has a whip antenna and no dish, and is posed as drawn until more Jank art arrives.

**Where the robots appear.** In class materials, and on the website: the home page shows the family and each grade band's page shows its robot in the header (`tools/web_images.py` makes the web copies in `web/`). Robot names are used in labs, lessons and documentation where they help. Titles on paper never name the robot: a document's title bar shows the band's robot with only the grade band under it ("GRADES 6–8"); see `../documents/style-guide.md`.

## 2. Same brain, different shells

Within a band, each grade's robot gets a slightly different **shell**: Ping 3, Ping 4 and Ping 5 look a little different, and the same goes for Blip, Jank and Proto. Each new grade adds or swaps a part (for example, one grade adds treads, the next adds a second antenna), the way Bot Builder's parts stack.

The **brain** is what the student taught the robot: their instructions and best examples, and from grade 6 their model card. The brain carries over into the new shell; the shell does not carry over. So:

- **Upgrade day** (start of each year) is a lesson in moving your instructions to a new model and comparing the two.
- **Export and wipe** (end of each year, grade 3 and up): students export their file, then wipe the robot, so deleting data is a deliberate step.
- Students keep a robot about as long as a phone, so attachment has nowhere to build. The thing worth keeping is their own work.

The portable file by band: a picture card (TK–2), a model card (6–8), a config file in a repo (9–12); the 3–5 format is still to be settled.

## 3. Personality rules

The robots are machines that learn from examples. They are never a friend, a pet with feelings, or someone to chat with.

1. **It learns from examples, and only from examples.** It is as good as what it was shown. When it is wrong, the fix is better examples or clearer instructions, never "trying harder."
2. **"Does it know you?" Always no.** It doesn't know your name, remember you, like you, or miss you. A new year means a new robot with your brain file loaded, not an old friend.
3. **It shows its confidence.** A guess comes with how sure it is (a bar, a percentage, a question mark). Low confidence is normal and useful.
4. **Mistakes are plain, not dramatic.** A wrong label, a red X, a low score. No crying, sulking or embarrassment, because there is no one inside to feel them.
5. **It has no wants.** It doesn't want treats, want to win, or want to please you. It runs.
6. **Attitude comes from the pose and a sticker,** never from a face (below grade 9), a voice or a backstory.

## 4. Do's and don'ts

| Do | Don't |
|---|---|
| Show icons on Blip's, Ping's and Jank's screens | Give Blip, Ping or Jank a face, eyes or mouth (only Proto has eyes) |
| Write Jank with its number (Jank 6, Jank 7) | Write "Janky," or Jank with no number in running text |
| Show mistakes as wrong labels, low confidence or failed tests | Show a robot broken, dented, taped, rusty or smoking |
| Keep moves small in poses (a lean, an antenna sway) | Add arms, hands, ears, fur or a tail |
| Use the band's robot for that band's materials | Show smoke, steam, vapor or exhaust (an exhaust cloud reads as smoking) |
| Keep names out of titles on paper (grade band only) | Reference other characters, brands or artists in prompts or materials |
| Make new art from the owner's images, cut and posed with the tools here | Let students use image generators to make robot art (13+ terms) |

## 5. How lessons talk about the robots

Talk about the robot the way you'd talk about a calculator that learns: what it was shown, what it did, how sure it was, what to change.

| Band | Say | Avoid |
|---|---|---|
| TK–2 | "Blip sorted the red one into the blue bin. What picture could we show it so it learns?" | "Blip is sad it got it wrong." |
| 3–5 | "Ping 4 is only 40% sure. Which examples would help it?" | "Ping wants to get it right for you." |
| 6–8 | "Jank 7 failed one test. Check the model card: what didn't we give it?" | "Jank likes you" / "Jank's being lazy." |
| 9–12 | "Proto 10 flagged two open ports. Verify them before you trust the scan." | "Proto thinks…" as if it has beliefs; use "Proto's output says…" |

Words to avoid for any band: *feels, wants, likes, knows you, remembers you, friend, buddy, happy, sad, scared*. Prefer: *was shown, guessed, is sure / isn't sure, matched, sorted, tested, output, retrained, wiped*.

## 6. Screen states (approved 2026-12-08, open to revision)

Each robot shows the same 8 screen states across all its grades, so students learn one set of signals. Blip, Ping and Jank show these as icons; Proto shows them as faces plus short text.

| # | State | Icon (Blip, Ping, Jank) | Proto |
|---|---|---|---|
| 1 | Ready | blinking cursor | open eyes |
| 2 | Not sure | question mark | tilted eyes, "?" |
| 3 | Learning | dots with a loading bar | scanning eyes |
| 4 | Sorting | a dot dropping into two bins | eyes looking down |
| 5 | Correct | check mark | happy-arc eyes |
| 6 | Wrong / alert | X or exclamation mark | X eyes, error code |
| 7 | Upgraded | check with "v2" | arc eyes, version label |
| 8 | Export and wipe | a file leaving a box, then an empty screen | eyes closing, "WIPED" |

The owner approved these on 2026-12-08 and may revise them in a later pass. The approved poses already use states 2–7; sprite sheets should draw all 8.

## 7. Parts, sprite sheets and file names

The owner is making **modular sprite sheets**, with the parts drawn separately: the shell, the antennas or sensors, and the legs or treads. Each robot also gets the 8 screen states above.

- Cut each sheet with `tools/cut_sheet.py` (measure the rows and columns first; the script's header explains how).
- Save each part with its version in the name: `ping-3-shell.png`, `ping-4-treads.png`, `ping-5-antenna-2.png`, `blip-k-shell.png`. Screen states: `ping-screen-ready.png` and so on.
- Record each part's **connection points** (where it attaches to the shell) in a small JSON file next to the parts, as Bot Builder's parts do, so parts stack.
- Parts go in `<robot>/parts/`, posed art in `<robot>/poses/`.

### The approved art in this folder

- **Blip:** `blip/poses/` confused, learning, sorting, retrained. `blip/parts/blip-source.png` (owner's image) and `blip-cutout.png`.
- **Ping:** `ping/poses/` ping, learning, sorting, retrained, with a flat ground shadow; the "ping" pose adds cyan signal rings off the dish. `ping/parts/ping-source.png` and `ping-cutout.png` (`cutout.py … 14 36 55 45`). The dish stays still in every pose (turning it shows a seam).
- **Jank:** `jank/poses/` v1 (a wrong guess with a low-confidence label), listening, testing, v2, with a flat ground shadow. `jank/parts/jank-source.png` (working image, 2026-12-08) and `jank-cutout.png` (`cutout.py … 34 43 65 30`).
- **Proto:** `proto/poses/` ready, scanning, error, upgraded, with a cyan thruster pad. `proto/parts/proto-source.png` and `proto-cutout.png`.

### How the art is made

1. The owner explores looks in an image generator (13+ terms; students never use it) and picks one, or draws a sprite sheet.
2. `tools/cutout.py` removes the background (pass the background color for navy images).
3. `tools/blip_pose.py`, `ping_pose.py`, `jank_pose.py` and `proto_pose.py` split each robot into parts, clear the screen and pose the parts with new screen content. Keep moves small so seams don't show; a pose that needs a new angle needs a new image.

**Rights note:** the art starts from AI-generated pictures, which generally can't be copyrighted under current U.S. Copyright Office guidance; the owner's selection and edits may be protected to the extent of the human contribution. The owner chose this approach on 2026-12-07. The art is shared with the guide under its MIT License. Re-check the guidance when the art is final.

## 8. Drawing the robots on a whiteboard

Four steps, the same for every robot; the reference sheet shows them.

1. **Box:** a rounded rectangle, a little wider than tall.
2. **Screen:** a second rounded rectangle inside, with the icon (or Proto's eyes).
3. **Base:** two peg legs (Blip), two treads (Ping, Jank) or a hover pad with a glow line (Proto).
4. **Top:** one antenna with a ball (Blip); a dish and an antenna (Ping); a two-lens camera on a stalk and a round speaker on the front (Jank); a sensor bar (Proto).

Add a short line on one side and a dashed line on the other for the cyan and magenta rim lights.
