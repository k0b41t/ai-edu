"""Build the learning-robot reference sheet. Usage: python3 -I reference_sheet.py CHARACTER_DIR OUT.png

Three bands on one white, printable page: the family side by side, every approved pose, and a
four-step whiteboard drawing guide with each robot's base and top drawn as simple lines.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

D, OUT = sys.argv[1], sys.argv[2]
W, H = 2400, 3040
NIGHT, INK, MUTED = (15, 16, 32), (20, 26, 46), (90, 96, 120)
CYAN, PURPLE, MAG = (34, 211, 238), (139, 92, 246), (236, 72, 153)

def font(sz, bold=True):
    f = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{f}", sz)

S = Image.new("RGBA", (W, H), (255, 255, 255, 255))
d = ImageDraw.Draw(S)

def gradient_bar(y, h=10):
    for x in range(W):
        t = x / (W - 1)
        a, b, u = (CYAN, PURPLE, t * 2) if t < 0.5 else (PURPLE, MAG, t * 2 - 1)
        d.line((x, y, x, y + h), fill=tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)))

def fit(im, box_w, box_h):
    im = im.copy()
    im.thumbnail((box_w, box_h), Image.LANCZOS)
    return im

def heading(y, text, sub):
    d.text((80, y), text, font=font(54), fill=INK)
    d.text((80, y + 70), sub, font=font(30, False), fill=MUTED)

# ---- title ----
d.rectangle((0, 0, W, 170), fill=NIGHT)
d.text((80, 50), "Learning robots: reference sheet", font=font(64), fill=(255, 255, 255))
d.text((W - 80, 85), "AI Education", font=font(34), fill=CYAN, anchor="rm")
gradient_bar(170)

ROBOTS = [("Blip", "TK–2", "blip", ["confused", "learning", "sorting", "retrained"], "Peg legs, one antenna"),
          ("Ping", "3–5", "ping", ["ping", "learning", "sorting", "retrained"], "Treads, dish, card slot"),
          ("Jank", "6–8", "jank", ["v1", "listening", "testing", "v2"], "Camera pod, speaker, treads"),
          ("Proto", "9–12", "proto", ["ready", "scanning", "error", "upgraded"], "Hover, sensors, faces")]

# ---- 1. the family ----
heading(230, "1  One family, growing up", "Each grade gets a new shell; the student's work (the brain) carries over. Only Proto shows a face.")
cw = (W - 160) // 4
for i, (name, band, folder, poses, note) in enumerate(ROBOTS):
    x = 80 + i * cw
    im = fit(Image.open(os.path.join(D, folder, "poses", f"{folder}-{poses[1 if folder != 'proto' else 0]}.png")), cw - 60, 520)
    S.alpha_composite(im, (x + (cw - im.width) // 2, 900 - im.height))
    d.text((x + cw // 2, 940), name, font=font(48), fill=INK, anchor="mm")
    d.text((x + cw // 2, 995), f"Grades {band}", font=font(30, False), fill=MUTED, anchor="mm")
    d.text((x + cw // 2, 1040), note, font=font(28, False), fill=MUTED, anchor="mm")

# ---- 2. poses ----
heading(1120, "2  Approved poses", "Expressions are screen icons (Proto: eyes). Moves stay small: a lean, an antenna sway.")
pw, ph = (W - 160) // 8, 330
for i, (name, band, folder, poses, _) in enumerate(ROBOTS):
    for j, p in enumerate(poses):
        k = i * 4 + j
        x, y = 80 + (k % 8) * pw, 1240 + (k // 8) * (ph + 70)
        im = fit(Image.open(os.path.join(D, folder, "poses", f"{folder}-{p}.png")), pw - 24, ph - 20)
        S.alpha_composite(im, (x + (pw - im.width) // 2, y + ph - im.height))
        d.text((x + pw // 2, y + ph + 28), f"{name}: {p}", font=font(24, False), fill=INK, anchor="mm")

# ---- 3. drawing guide ----
heading(2060, "3  Draw it on a whiteboard", "Same four steps for every robot. Short line one side, dashed line the other, for the cyan and magenta rim lights.")
LW = 9

def box(dr, cx, cy):
    dr.rounded_rectangle((cx - 120, cy - 100, cx + 120, cy + 80), 28, outline=INK, width=LW)

def screen(dr, cx, cy, icon="?"):
    dr.rounded_rectangle((cx - 85, cy - 70, cx + 85, cy + 45), 18, outline=INK, width=LW)
    if icon == "?":
        dr.text((cx, cy - 12), "?", font=font(70), fill=INK, anchor="mm")
    elif icon == "eyes":
        for ex in (cx - 38, cx + 38):
            dr.ellipse((ex - 14, cy - 34, ex + 14, cy + 4), fill=INK)
    elif icon == "wave":
        for n, h in enumerate((20, 44, 64, 44, 20)):
            x = cx - 48 + n * 24
            dr.line((x, cy - 12 - h // 2, x, cy - 12 + h // 2), fill=INK, width=8)

def base(dr, cx, cy, kind):
    if kind == "legs":
        for lx in (cx - 55, cx + 55):
            dr.line((lx, cy + 80, lx, cy + 150), fill=INK, width=LW)
            dr.line((lx - 18, cy + 150, lx + 18, cy + 150), fill=INK, width=LW)
    elif kind == "treads":
        for tx in (cx - 70, cx + 70):
            dr.rounded_rectangle((tx - 52, cy + 88, tx + 52, cy + 150), 30, outline=INK, width=LW)
            for wx in (tx - 24, tx + 24):
                dr.ellipse((wx - 9, cy + 110, wx + 9, cy + 128), outline=INK, width=5)
    elif kind == "hover":
        dr.rounded_rectangle((cx - 90, cy + 88, cx + 90, cy + 118), 14, outline=INK, width=LW)
        dr.line((cx - 60, cy + 150, cx + 60, cy + 150), fill=CYAN, width=LW)

def top(dr, cx, cy, kind):
    if kind == "antenna":
        dr.line((cx, cy - 100, cx + 20, cy - 170), fill=INK, width=LW)
        dr.ellipse((cx + 6, cy - 196, cx + 36, cy - 166), outline=INK, width=LW)
    elif kind == "dish":
        dr.chord((cx - 100, cy - 200, cx - 10, cy - 110), 150, 330, outline=INK, width=LW)
        dr.line((cx - 55, cy - 130, cx - 55, cy - 100), fill=INK, width=LW)
        dr.line((cx + 80, cy - 100, cx + 100, cy - 190), fill=INK, width=LW)
    elif kind == "camera":
        dr.line((cx, cy - 100, cx, cy - 125), fill=INK, width=LW)
        dr.rounded_rectangle((cx - 70, cy - 185, cx + 70, cy - 125), 16, outline=INK, width=LW)
        for lx in (cx - 32, cx + 32):
            dr.ellipse((lx - 20, cy - 175, lx + 20, cy - 135), outline=INK, width=LW)
        dr.ellipse((cx - 115, cy + 10, cx - 55, cy + 70), outline=INK, width=LW)  # speaker on the front
    elif kind == "sensors":
        dr.rounded_rectangle((cx - 80, cy - 135, cx + 80, cy - 100), 12, outline=INK, width=LW)
        for sx in (cx - 45, cx, cx + 45):
            dr.ellipse((sx - 9, cy - 127, sx + 9, cy - 109), fill=INK)

def rims(dr, cx, cy):
    dr.line((cx - 150, cy - 80, cx - 150, cy + 60), fill=CYAN, width=LW)
    for y in range(cy - 80, cy + 60, 30):
        dr.line((cx + 150, y, cx + 150, y + 16), fill=MAG, width=LW)

# four steps, drawn as Blip
sw, sy = (W - 160) // 4, 2420
steps = ["1  Box", "2  Screen + icon", "3  Base", "4  Top + rim lights"]
for i, label in enumerate(steps):
    cx = 80 + i * sw + sw // 2
    box(d, cx, sy)
    if i >= 1:
        screen(d, cx, sy)
    if i >= 2:
        base(d, cx, sy, "legs")
    if i >= 3:
        top(d, cx, sy, "antenna"); rims(d, cx, sy)
    d.text((cx, sy + 205), label, font=font(30), fill=INK, anchor="mm")

# swap base and top per robot
sy2 = 2770
d.text((80, sy2 - 70), "Then swap the base, the top and the screen for each band:", font=font(30, False), fill=MUTED)
for i, (name, band, _, _, _) in enumerate(ROBOTS):
    cx = 80 + i * sw + sw // 2
    small = Image.new("RGBA", (420, 420), (255, 255, 255, 0))
    sd = ImageDraw.Draw(small)
    c = (210, 230)
    box(sd, *c)
    screen(sd, *c, icon=["?", "?", "wave", "eyes"][i])
    base(sd, *c, ["legs", "treads", "treads", "hover"][i])
    top(sd, *c, ["antenna", "dish", "camera", "sensors"][i])
    small = small.resize((210, 210), Image.LANCZOS)
    S.alpha_composite(small, (cx - 210 - 10, sy2 - 20))
    d.text((cx + 20, sy2 + 60), name, font=font(40), fill=INK, anchor="lm")
    d.text((cx + 20, sy2 + 110), f"Grades {band}", font=font(28, False), fill=MUTED, anchor="lm")

d.text((W // 2, H - 40), "Machines that learn from examples, never friends. Does it know you? Always no.",
       font=font(28, False), fill=MUTED, anchor="mm")
S.convert("RGB").save(OUT)
