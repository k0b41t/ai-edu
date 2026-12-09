"""Pose Jank from its cutout. Usage: python3 -I jank_pose.py jank/parts/jank-cutout.png OUTDIR

jank-cutout.png comes from: python3 -I cutout.py jank/parts/jank-source.png jank/parts/jank-cutout.png 34 43 65 30
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi

A = np.array(Image.open(sys.argv[1]).convert("RGBA"))
OUT = sys.argv[2]
H, W = A.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
C = A.astype(int)

# ---- drop the painted ground shadow under the treads ----
ground = (yy >= 925) & (np.abs(C[..., :3] - (26, 36, 57)).sum(-1) <= 24)
A[..., 3] = np.where(ground, 0, A[..., 3])
fg = ndi.binary_opening(A[..., 3] > 128, iterations=2)
lab, n = ndi.label(fg)
fg = ndi.binary_fill_holes(lab == (np.argmax(ndi.sum(fg, lab, range(1, n + 1))) + 1))
A[..., 3] = np.minimum(A[..., 3], (ndi.gaussian_filter(fg.astype(float), 0.8) * 255).clip(0, 255).astype("uint8"))

# ---- clear the faint sound-wave icon and glow from the screen ----
BASE = np.array((97, 130, 193))
screen_px = (xx > 270) & (xx < 565) & (yy > 255) & (yy < 520) & (C[..., 2] > 150) & (C[..., 2] - C[..., 0] > 50)
light = screen_px & (C[..., :3].sum(-1) > BASE.sum() + 8)
w = ndi.gaussian_filter(ndi.binary_dilation(light, iterations=3).astype(float), 2.5)[..., None] * screen_px[..., None]
A[..., :3] = (A[..., :3] * (1 - w) + BASE * w).astype("uint8")

INK = (226, 252, 255, 255)   # light icon ink: reads on the blue screen and in black and white
CYAN = (34, 211, 238)

# ---- part masks (1024 px coordinates) ----
# cut just above the monitor's top outline (measured), so the lower stalk stays with the body
cut = np.interp(xx, [290, 400, 440, 480, 500, 560, 600], [218, 202, 190, 178, 172, 166, 162])
pod_m = (yy < cut) & (xx > 290) & (xx < 565)
whip_m = (xx > 782) & (yy < 272)
body_m = ~pod_m & ~whip_m

def layer(m):
    L = A.copy()
    L[..., 3] = np.where(m, L[..., 3], 0)
    return Image.fromarray(L)

PARTS = dict(pod=layer(pod_m), whip=layer(whip_m), body=layer(body_m))
PIV = dict(pod=(465, 178), whip=(796, 272), ground=(510, 950))
SC, ROT = (418, 390), 3  # screen center, icon tilt
SPK = (347, 600)         # speaker center

def font(sz):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)

def screen(kind):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    cx, cy = SC
    if kind == "v1":  # a wrong guess with a low-confidence label
        d.text((cx, cy - 40), "cat?", font=font(70), fill=INK, anchor="mm")
        d.rounded_rectangle((cx - 100, cy + 22, cx + 100, cy + 52), 14, outline=INK, width=7)
        d.rounded_rectangle((cx - 100, cy + 22, cx - 18, cy + 52), 14, fill=INK)
        d.text((cx, cy + 86), "41%", font=font(34), fill=INK, anchor="mm")
        d.text((cx + 104, cy - 96), "v1", font=font(30), fill=INK, anchor="mm")
    elif kind == "listening":  # sound-wave bars
        for i, h in enumerate((24, 52, 90, 128, 90, 60, 104, 70, 36, 20)):
            x = cx - 117 + i * 26
            d.rounded_rectangle((x - 8, cy - h // 2, x + 8, cy + h // 2), 8, fill=INK)
    elif kind == "testing":  # a short test list: pass, pass, fail
        cx += 22
        for i, ok in enumerate((True, True, False)):
            y = cy - 60 + i * 60
            d.rounded_rectangle((cx - 40, y - 8, cx + 90, y + 8), 8, fill=INK[:3] + (150,))
            if ok:
                d.line((cx - 100, y, cx - 84, y + 16, cx - 58, y - 16), fill=INK, width=10, joint="curve")
            else:
                d.line((cx - 98, y - 15, cx - 66, y + 15), fill=INK, width=10)
                d.line((cx - 66, y - 15, cx - 98, y + 15), fill=INK, width=10)
    elif kind == "v2":
        d.line((cx - 80, cy - 26, cx - 24, cy + 30, cx + 84, cy - 80), fill=INK, width=28, joint="curve")
        d.text((cx, cy + 86), "v2  94%", font=font(36), fill=INK, anchor="mm")
    return L.rotate(ROT, center=SC, resample=Image.BICUBIC)

def speaker_glow(on):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not on:
        return L
    d = ImageDraw.Draw(L)
    x, y = SPK
    d.ellipse((x - 92, y - 92, x + 92, y + 92), outline=CYAN + (150,), width=16)
    L = L.filter(ImageFilter.GaussianBlur(8))
    d = ImageDraw.Draw(L)
    for r, a in ((112, 230), (146, 170), (180, 110)):  # sound coming in from the left
        d.arc((x - r, y - r, x + r, y + r), 150, 210, fill=CYAN + (a,), width=10)
    return L

def shadow():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(L).ellipse((180, 935, 860, 975), fill=(12, 22, 34, 110))
    return L.filter(ImageFilter.GaussianBlur(3))

def pose(kind, lean=0, pod=0, whip=0, listen=False):
    rot = lambda im, a, c: im.rotate(a, center=c, resample=Image.BICUBIC)
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # the whole robot, which leans as one piece
    top.alpha_composite(rot(PARTS["pod"], pod, PIV["pod"]))
    top.alpha_composite(rot(PARTS["whip"], whip, PIV["whip"]))
    top.alpha_composite(PARTS["body"])
    top.alpha_composite(screen(kind))
    top.alpha_composite(speaker_glow(listen))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(shadow())
    canvas.alpha_composite(rot(top, lean, PIV["ground"]))
    return canvas

POSES = [("v1", dict(kind="v1", lean=-2, pod=7, whip=-5)),
         ("Listening", dict(kind="listening", lean=2, pod=-6, whip=4, listen=True)),
         ("Testing", dict(kind="testing", pod=4, whip=-3)),
         ("v2", dict(kind="v2", lean=1, pod=-3, whip=5))]

cells = []
for name, p in POSES:
    im = pose(**p)
    x0, y0, x1, y1 = im.getbbox()
    im.crop((x0 - 15, y0 - 15, x1 + 15, y1 + 15)).save(f"{OUT}/jank-{name.lower()}.png")
    cells.append((name, im.crop((100, 10, 940, 1000)).resize((410, 483), Image.LANCZOS)))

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
both.save(f"{OUT}/Jank 6-8 poses from your image.png")
