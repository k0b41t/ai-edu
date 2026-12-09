# Learning-robot characters (in progress)

Phase UX-1 is designing the guide's learning robots. This folder holds the art as it is approved. The full character guide (personality rules, do's and don'ts, how lessons talk about the robots) comes at the end of Phase UX-1.

## The robots, one per grade band

Each grade gets a new robot with more built-in features, named for its band and numbered by grade. Students carry their own instructions and examples forward, not the robot.

| Band | Robot | Versions | Status |
|---|---|---|---|
| TK–2 | **Blip** | Blip TK, K, 1, 2 (labels to be settled) | Look approved 2026-12-07 |
| 3–5 | **Ping** | Ping 3, 4, 5 | Look and poses approved 2026-12-08 |
| 6–8 | **Jank** | Jank 6, 7, 8 | Working image and poses approved 2026-12-08; more art later |
| 9–12 | **Proto** | Proto 9–12 | Look approved 2026-12-07 |

Always write Jank with its number (Jank 6). Never "Janky," and never reference other characters, brands or artists in prompts or materials.

**One family, growing up.** Every robot is a screen-faced machine with a cyan rim light on one side and magenta on the other. Each band upgrades the hardware: Blip is a basic monitor on peg legs with one antenna; Proto is the same body plan with every input and output upgraded (a sensor array, mic grilles, ports, hover instead of legs). Ping and Jank sit between them: Ping adds treads and a dish antenna; Jank keeps those and adds **senses** (a two-lens camera pod on top and a speaker grille on the front), so it can see, hear and talk back. Hover and the big curved screen stay Proto's. No robot has arms.

**Faces:** only Proto (grades 9–12) shows eyes on its screen. Blip, Ping and Jank show icons only, never a face, so younger students see a machine, not a friend.

## Blip

- `blip/poses/`: confused, learning, sorting and retrained (transparent PNG, 1024 px). Expressions are icons on the screen, never a face.
- `blip/parts/blip-source.png`: the owner's image-generator picture the art comes from. `blip-cutout.png`: the same picture with the background removed.

## Ping

- `ping/poses/`: ping, learning, sorting and retrained (transparent PNG, trimmed), with a flat ground shadow. Screen icons are dark ink, like Blip's, so they print in black and white; the "ping" pose adds cyan signal rings off the dish.
- `ping/parts/ping-source.png`: the owner's image-generator picture. `ping-cutout.png`: the background-free cutout (`cutout.py … 14 36 55 45`); `tools/ping_pose.py` also removes the painted ground.
- The dish stays still in every pose (turning it shows a seam); poses lean the whole robot and sway the whip antenna.

## Jank

- `jank/poses/`: v1 (a wrong guess with a low-confidence label), listening, testing and v2 (transparent PNG, trimmed), with a flat ground shadow. Jank's screen is mid-blue, so its icons are light ink; they still print in black and white.
- `jank/parts/jank-source.png`: the owner's working image (2026-12-08). `jank-cutout.png`: the background-free cutout (`cutout.py … 34 43 65 30`); `tools/jank_pose.py` also removes the painted ground and clears the screen.
- This image has a whip antenna and no dish; it is posed as drawn. Jank is always clean and working, never broken.

## Proto

- `proto/poses/`: ready, scanning, error and upgraded (transparent PNG, 1024 px), with a cyan thruster pad and a flat ground shadow.
- `proto/parts/proto-source.png` and `proto-cutout.png`: the owner's picture and the background-free cutout.

## How the art is made

1. The owner explores looks in an image generator (age 13+ tools; students don't use them) and picks one.
2. `tools/cutout.py` removes the background. `tools/blip_pose.py`, `tools/ping_pose.py`, `tools/jank_pose.py` and `tools/proto_pose.py` split each robot into parts (antenna or sensors, body, legs), clear the screen and pose the parts with new screen content.

**Rights note:** the art starts from AI-generated pictures, which generally can't be copyrighted under current U.S. Copyright Office guidance; the owner's selection and edits may be protected to the extent of the human contribution. The owner chose this approach on 2026-12-07. The art is shared with the guide under its MIT License. Re-check the guidance when the art is final.
