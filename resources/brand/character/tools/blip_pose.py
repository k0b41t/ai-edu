"""Cut the Blip cutout into parts and pose them. Usage: python3 -I blip_pose.py blip/parts/blip-cutout.png OUTDIR"""
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

src = Image.open(sys.argv[1]).convert("RGBA")
OUT = sys.argv[2]
A = np.array(src)
H, W = A.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
# remove the black ground rings under the feet, keeping only the peg tips
for cx in (863, 1216):
    ring = (yy >= 1716) & (np.abs(xx - cx) > np.clip((1738 - yy) * 1.1, 0, None)) & (np.abs(xx - cx) < 140)
    A[..., 3] = np.where(ring, 0, A[..., 3])

# ---- part masks (2048 px coordinates) ----
ant_m = (yy <= 466) & (xx > 600) & (xx < 1120)
legL_m = (yy >= 1470) & (xx > 760) & (xx < 960)
legR_m = (yy >= 1446) & (xx > 1150) & (xx < 1330)
body_m = ~ant_m & ~((yy >= 1500) & (xx > 760) & (xx < 960)) & ~((yy >= 1474) & (xx > 1150) & (xx < 1330))

def layer(mask):
    L = A.copy()
    L[..., 3] = np.where(mask, L[..., 3], 0)
    return L

# ---- clear the icon from the screen (inpaint) ----
body = layer(body_m)
rgb = body[..., :3].copy()
box = (yy > 690) & (yy < 995) & (xx > 975) & (xx < 1265)
dark = (rgb.astype(int).sum(-1) < 300) & box
icon_mask = ndi.binary_dilation(dark, iterations=7).astype("uint8") * 255
bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
clean = cv2.inpaint(bgr, icon_mask, 18, cv2.INPAINT_TELEA)
body[..., :3] = cv2.cvtColor(clean, cv2.COLOR_BGR2RGB)
INK = tuple(int(v) for v in np.median(A[dark][:, :3], axis=0)) + (255,)

ant = layer(ant_m)
# glow behind the antenna tip
tip = (1013, 252)
g = np.exp(-(((xx - tip[0]) ** 2 + (yy - tip[1]) ** 2) / (2 * 38.0 ** 2)))
glow = np.zeros_like(A)
glow[..., 0], glow[..., 1], glow[..., 2] = 34, 211, 238
glow[..., 3] = (g * 200).astype("uint8")
ant_img = Image.alpha_composite(Image.fromarray(glow), Image.fromarray(ant))

PARTS = dict(body=Image.fromarray(body), ant=ant_img,
             legL=Image.fromarray(layer(legL_m)), legR=Image.fromarray(layer(legR_m)))
PIV = dict(ant=(932, 466), legL=(888, 1470), legR=(1228, 1446))
SCREEN_C, SCREEN_ROT = (1153, 858), 12  # screen center and tilt

def font(sz):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)

def icon(kind):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    cx, cy = SCREEN_C
    if kind == "?":
        d.text((cx, cy + 10), "?", font=font(300), fill=INK, anchor="mm")
    elif kind == "learning":
        for i, a in enumerate((255, 160, 80)):
            x = cx - 70 + i * 70
            d.ellipse((x - 22, cy - 72, x + 22, cy - 28), fill=INK[:3] + (a,))
        d.rounded_rectangle((cx - 110, cy + 20, cx + 110, cy + 56), 18, outline=INK, width=10)
        d.rounded_rectangle((cx - 110, cy + 20, cx + 10, cy + 56), 18, fill=INK)
    elif kind == "sorting":
        d.ellipse((cx - 24, cy - 120, cx + 24, cy - 72), fill=INK)
        d.line((cx, cy - 62, cx, cy - 18), fill=INK, width=12)
        d.line((cx - 22, cy - 40, cx, cy - 16, cx + 22, cy - 40), fill=INK, width=12, joint="curve")
        for bx in (cx - 62, cx + 62):
            d.polygon((bx - 48, cy + 4, bx + 48, cy + 4, bx + 38, cy + 96, bx - 38, cy + 96), outline=INK, width=12)
    elif kind == "retrained":
        d.line((cx - 92, cy - 10, cx - 24, cy + 58, cx + 100, cy - 80), fill=INK, width=34, joint="curve")
        d.text((cx + 4, cy + 112), "v2", font=font(64), fill=INK, anchor="mm")
    return L.rotate(SCREEN_ROT, center=SCREEN_C, resample=Image.BICUBIC)

def pose(kind="?", lean=0, lift=0, legL=0, legR=0, sway=0):
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rot = lambda im, a, c: im.rotate(a, center=c, resample=Image.BICUBIC)
    canvas.alpha_composite(rot(PARTS["legL"], legL, PIV["legL"]))
    canvas.alpha_composite(rot(PARTS["legR"], legR, PIV["legR"]))
    canvas.alpha_composite(rot(PARTS["ant"], sway, PIV["ant"]))
    canvas.alpha_composite(PARTS["body"])
    canvas.alpha_composite(icon(kind))
    canvas = canvas.rotate(lean, center=(1040, 1730), resample=Image.BICUBIC)
    if lift:
        canvas = canvas.transform(canvas.size, Image.AFFINE, (1, 0, 0, 0, 1, lift))
    return canvas

POSES = [("Confused", dict(kind="?")),
         ("Learning", dict(kind="learning", lean=4, sway=6)),
         ("Sorting", dict(kind="sorting", lean=-8, legL=-4, legR=5, sway=-10)),
         ("Retrained", dict(kind="retrained", lean=3, lift=70, legL=5, legR=-5, sway=8))]

cells = []
for name, p in POSES:
    im = pose(**p)
    im.save(f"{OUT}/blip-{name.lower()}.png")
    crop = im.crop((380, 60, 1700, 1760)).resize((440, 567), Image.LANCZOS)
    cells.append((name, crop))

def sheet(bg, fg):
    S = Image.new("RGBA", (440 * 4, 620), bg)
    d = ImageDraw.Draw(S)
    for i, (name, c) in enumerate(cells):
        S.alpha_composite(c, (i * 440, 0))
        d.text((i * 440 + 220, 592), name, font=font(30), fill=fg, anchor="mm")
    return S.convert("RGB")

a = sheet((255, 255, 255, 255), (20, 26, 46))
b = sheet((15, 16, 32, 255), (232, 234, 255))
both = Image.new("RGB", (a.width, a.height * 2))
both.paste(a, (0, 0)); both.paste(b, (0, a.height))
both.save(f"{OUT}/Blip poses from your image.png")
