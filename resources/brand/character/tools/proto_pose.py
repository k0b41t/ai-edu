"""Pose Proto from its cutout. Usage: python3 -I proto_pose.py proto/parts/proto-cutout.png OUTDIR"""
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi

A = np.array(Image.open(sys.argv[1]).convert("RGBA"))
OUT = sys.argv[2]
H, W = A.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]

# drop the solid glow blob under the hover base
A[..., 3] = np.where((yy >= 878) & (xx > 440) & (xx < 665), 0, A[..., 3])

# clear the eyes from the screen
rgb = A[..., :3].copy()
eyes = (rgb[..., 1] > 170) & (rgb[..., 2] > 170) & (rgb[..., 0] < 170) & (xx > 540) & (xx < 815) & (yy > 320) & (yy < 435)
mask = ndi.binary_dilation(eyes, iterations=5).astype("uint8") * 255
clean = cv2.inpaint(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), mask, 9, cv2.INPAINT_TELEA)
blank = A.copy()
blank[..., :3] = cv2.cvtColor(clean, cv2.COLOR_BGR2RGB)
CYAN = tuple(int(v) for v in np.median(A[eyes][:, :3], axis=0)) + (255,)

sens_m = (yy < 172) & (xx > 240) & (xx < 480)

def layer(src, m):
    L = src.copy()
    L[..., 3] = np.where(m, L[..., 3], 0)
    return Image.fromarray(L)

def glow(cx, cy, rx, ry, a=190):
    g = np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))
    L = np.zeros_like(A)
    L[..., 0], L[..., 1], L[..., 2] = 34, 211, 238
    L[..., 3] = (g * a).astype("uint8")
    return Image.fromarray(L)

body_m = ~((yy < 150) & (xx > 240) & (xx < 480))
ORIG_BODY, BLANK_BODY = layer(A, body_m), layer(blank, body_m)
SENS = layer(A, sens_m)
SC, ROT = (640, 390), 0  # screen center, icon tilt

def font(sz, mono=False):
    f = "DejaVuSansMono-Bold.ttf" if mono else "DejaVuSans-Bold.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{f}", sz)

def screen(kind):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    cx, cy = SC
    if kind == "scanning":
        d.text((cx - 150, cy - 70), "> scan lab-net", font=font(30, True), fill=CYAN)
        d.text((cx - 150, cy - 26), "  22 open", font=font(30, True), fill=CYAN)
        d.text((cx - 150, cy + 18), "  80 open", font=font(30, True), fill=CYAN)
        d.rectangle((cx - 150, cy + 70, cx - 130, cy + 100), fill=CYAN)
    elif kind == "error":
        for ex in (cx - 70, cx + 90):
            d.line((ex - 32, cy - 40, ex + 32, cy + 24), fill=CYAN, width=16)
            d.line((ex + 32, cy - 40, ex - 32, cy + 24), fill=CYAN, width=16)
        d.text((cx + 10, cy + 80), "ERROR 0x3F", font=font(28, True), fill=CYAN, anchor="mm")
    elif kind == "upgraded":
        for ex in (cx - 70, cx + 90):
            d.arc((ex - 40, cy - 40, ex + 40, cy + 30), 200, 340, fill=CYAN, width=16)
        d.text((cx + 10, cy + 70), "PROTO 10", font=font(30, True), fill=CYAN, anchor="mm")
    return L.rotate(ROT, center=SC, resample=Image.BICUBIC)

def thruster():
    """A solid cyan pad tucked under the hover plate, with a tight halo (as in the owner's image 3)."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.ellipse((545 - 92, 888 - 34, 545 + 92, 888 + 34), fill=(34, 211, 238, 120))
    L = L.filter(ImageFilter.GaussianBlur(10))
    d = ImageDraw.Draw(L)
    d.ellipse((545 - 72, 888 - 26, 545 + 72, 888 + 26), fill=(52, 226, 240, 255))
    d.ellipse((545 - 44, 888 - 12, 545 + 44, 888 + 12), fill=(150, 245, 255, 255))
    return L

def shadow(bob):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rx = 190 - bob // 2
    ImageDraw.Draw(L).ellipse((548 - rx, 958, 548 + rx, 984), fill=(12, 22, 34, 120))
    return L.filter(ImageFilter.GaussianBlur(2))

def pose(kind="ready", lean=0, bob=0, sens=0):
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    C.alpha_composite(shadow(bob))
    R = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    R.alpha_composite(thruster())
    R.alpha_composite(SENS.rotate(sens, center=(392, 170), resample=Image.BICUBIC))
    R.alpha_composite(ORIG_BODY if kind == "ready" else BLANK_BODY)
    R.alpha_composite(screen(kind))
    R = R.rotate(lean, center=(552, 600), resample=Image.BICUBIC)
    C.alpha_composite(R.transform(R.size, Image.AFFINE, (1, 0, 0, 0, 1, bob)))
    return C

POSES = [("Ready", dict()), ("Scanning", dict(kind="scanning", lean=-4, sens=-5)),
         ("Error", dict(kind="error", lean=6, bob=-20, sens=4)), ("Upgraded", dict(kind="upgraded", lean=-2, bob=40, sens=-3))]

cells = []
for name, p in POSES:
    im = pose(**p)
    im.save(f"{OUT}/proto-{name.lower()}.png")
    cells.append((name, im.crop((100, 20, 960, 1000)).resize((430, 490), Image.LANCZOS)))

def sheet(bg, fg):
    S = Image.new("RGBA", (430 * 4, 540), bg)
    d = ImageDraw.Draw(S)
    for i, (n, c) in enumerate(cells):
        S.alpha_composite(c, (i * 430, 0))
        d.text((i * 430 + 215, 515), n, font=font(28), fill=fg, anchor="mm")
    return S.convert("RGB")

a, b = sheet((255, 255, 255, 255), (20, 26, 46)), sheet((15, 16, 32, 255), (232, 234, 255))
both = Image.new("RGB", (a.width, a.height * 2)); both.paste(a, (0, 0)); both.paste(b, (0, a.height))
both.save(f"{OUT}/Proto poses from your image.png")
