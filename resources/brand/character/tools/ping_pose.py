"""Pose Ping from its cutout. Usage: python3 -I ping_pose.py ping/parts/ping-cutout.png OUTDIR

ping-cutout.png comes from: python3 -I cutout.py ping/parts/ping-source.png ping/parts/ping-cutout.png 14 36 55 45
"""
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi

A = np.array(Image.open(sys.argv[1]).convert("RGBA"))
OUT = sys.argv[2]
H, W = A.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
C = A.astype(int)

# ---- drop the painted ground (bluish shadow patch and pebbles) under the treads ----
ground = (yy >= 840) & (C[..., 1] - C[..., 0] >= 26) & (C[..., 2] >= 72)
ground = ndi.binary_dilation(ground, iterations=1) & (yy >= 840) & (C[..., :3].sum(-1) > 120)
fg = ndi.binary_opening((A[..., 3] > 128) & ~ground, iterations=2)
lab, n = ndi.label(fg)
fg = ndi.binary_fill_holes(lab == (np.argmax(ndi.sum(fg, lab, range(1, n + 1))) + 1))
A[..., 3] = np.minimum(A[..., 3], (ndi.gaussian_filter(fg.astype(float), 0.8) * 255).clip(0, 255).astype("uint8"))

# ---- clear the square icon from the screen ----
box = (yy > 400) & (yy < 505) & (xx > 395) & (xx < 500)
icon_px = box & (C[..., 0] < 150) & (C[..., 1] > 120)
mask = ndi.binary_dilation(icon_px, iterations=6).astype("uint8") * 255
clean = cv2.inpaint(cv2.cvtColor(A[..., :3].copy(), cv2.COLOR_RGB2BGR), mask, 12, cv2.INPAINT_TELEA)
A[..., :3] = cv2.cvtColor(clean, cv2.COLOR_BGR2RGB)

INK = (18, 44, 70, 255)      # dark icon ink, like Blip's (prints in black and white)
CYAN = (34, 211, 238)

# ---- part masks (1024 px coordinates) ----
dish_m = (xx < 520) & (yy < 300 - 0.265 * (xx - 240) - 6)  # kept still: its joint shows a seam if turned
whip_m = (xx > 715) & (xx < 810) & (yy < 250)
body_m = ~dish_m & ~whip_m

def layer(m):
    L = A.copy()
    L[..., 3] = np.where(m, L[..., 3], 0)
    return Image.fromarray(L)

PARTS = dict(dish=layer(dish_m), whip=layer(whip_m), body=layer(body_m))
PIV = dict(dish=(492, 222), whip=(742, 250), ground=(540, 935))
SC, ROT = (452, 462), 8  # screen center, icon tilt

def font(sz):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)

def screen(kind):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    cx, cy = SC
    if kind == "ping":  # a dot sending rings
        d.ellipse((cx - 70, cy - 20, cx - 34, cy + 16), fill=INK)
        for i, r in enumerate((40, 72, 104)):
            d.arc((cx - 52 - r, cy - 2 - r, cx - 52 + r, cy - 2 + r), -50, 50, fill=INK, width=12)
    elif kind == "learning":
        for i, a in enumerate((255, 160, 80)):
            x = cx - 56 + i * 56
            d.ellipse((x - 18, cy - 62, x + 18, cy - 26), fill=INK[:3] + (a,))
        d.rounded_rectangle((cx - 92, cy + 12, cx + 92, cy + 44), 15, outline=INK, width=9)
        d.rounded_rectangle((cx - 92, cy + 12, cx + 6, cy + 44), 15, fill=INK)
    elif kind == "sorting":
        d.ellipse((cx - 20, cy - 100, cx + 20, cy - 60), fill=INK)
        d.line((cx, cy - 52, cx, cy - 14), fill=INK, width=10)
        d.line((cx - 18, cy - 32, cx, cy - 12, cx + 18, cy - 32), fill=INK, width=10, joint="curve")
        for bx in (cx - 52, cx + 52):
            d.polygon((bx - 40, cy + 4, bx + 40, cy + 4, bx + 32, cy + 80, bx - 32, cy + 80), outline=INK, width=10)
    elif kind == "retrained":
        d.line((cx - 72, cy - 34, cx - 20, cy + 18, cx + 78, cy - 84), fill=INK, width=26, joint="curve")
        d.text((cx + 4, cy + 66), "v2", font=font(46), fill=INK, anchor="mm")
    return L.rotate(ROT, center=SC, resample=Image.BICUBIC)

def rings(on):
    """Signal rings off the dish, in the cyan of the owner's picture."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not on:
        return L
    d = ImageDraw.Draw(L)
    for r, a in ((42, 255), (78, 210), (114, 150)):
        d.arc((336 - r, 104 - r, 336 + r, 104 + r), 195, 265, fill=CYAN + (a,), width=11)
    return L

def shadow():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(L).ellipse((250, 918, 830, 958), fill=(12, 22, 34, 110))
    return L.filter(ImageFilter.GaussianBlur(3))

def pose(kind, lean=0, dish=0, whip=0, signal=False):
    rot = lambda im, a, c: im.rotate(a, center=c, resample=Image.BICUBIC)
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # the whole robot, which leans as one piece
    top.alpha_composite(rot(PARTS["dish"], dish, PIV["dish"]))
    top.alpha_composite(rot(PARTS["whip"], whip, PIV["whip"]))
    top.alpha_composite(PARTS["body"])
    top.alpha_composite(screen(kind))
    top.alpha_composite(rot(rings(signal), dish, PIV["dish"]))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(shadow())
    canvas.alpha_composite(rot(top, lean, PIV["ground"]))
    return canvas

POSES = [("Ping", dict(kind="ping", whip=-4, signal=True)),
         ("Learning", dict(kind="learning", lean=2, whip=5)),
         ("Sorting", dict(kind="sorting", lean=-2, whip=-6)),
         ("Retrained", dict(kind="retrained", lean=2, whip=4))]

cells = []
for name, p in POSES:
    im = pose(**p)
    x0, y0, x1, y1 = im.getbbox()
    im.crop((x0 - 15, y0 - 15, x1 + 15, y1 + 15)).save(f"{OUT}/ping-{name.lower()}.png")
    cells.append((name, im.crop((110, 0, 950, 990)).resize((410, 483), Image.LANCZOS)))

def sheet(bg, fg):
    S = Image.new("RGBA", (410 * 4, 540), bg)
    d = ImageDraw.Draw(S)
    for i, (name, c) in enumerate(cells):
        S.alpha_composite(c, (i * 410, 0))
        d.text((i * 410 + 205, 512), name, font=font(28), fill=fg, anchor="mm")
    return S.convert("RGB")

a = sheet((255, 255, 255, 255), (20, 26, 46))
b = sheet((15, 16, 32, 255), (232, 234, 255))
both = Image.new("RGB", (a.width, a.height * 2))
both.paste(a, (0, 0)); both.paste(b, (0, a.height))
both.save(f"{OUT}/Ping poses from your image.png")
