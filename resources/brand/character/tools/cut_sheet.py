"""Cut a sprite sheet into separate transparent PNGs, one per cell.

Usage: python3 -I cut_sheet.py SHEET OUTDIR

First written for the Bot Builder parts sheet (3 rows of 8). For a new sheet, measure where each
row and column sits and edit COLS and ROWS below (pixel ranges in the sheet). Each cell's
background is sampled from its edges and removed; pieces touching the cell's left or right edge
(parts of the neighbors) are dropped; parts are upscaled by SCALE and cropped tight.
"""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

im = Image.open(sys.argv[1]).convert("RGB")
OUT = sys.argv[2]
A = np.array(im).astype(int)
COLS = {
    "head": [(34, 186), (194, 347), (355, 508), (516, 669), (677, 829), (837, 991), (998, 1151), (1159, 1312)],
    "body": [(39, 185), (203, 343), (359, 505), (521, 669), (682, 824), (845, 983), (999, 1148), (1163, 1306)],
    "base": [(68, 155), (203, 338), (371, 493), (522, 666), (698, 807), (837, 987), (1011, 1141), (1184, 1289)],
}
ROWS = {"head": (100, 262), "body": (352, 516), "base": (604, 746)}
SCALE = 3  # upscale so parts stay crisp at lesson sizes

for kind, cols in COLS.items():
    y0, y1 = ROWS[kind]
    os.makedirs(f"{OUT}/{kind}s", exist_ok=True)
    for i, (x0, x1) in enumerate(cols, 1):
        X0, X1 = max(x0 - 14, 0), min(x1 + 14, A.shape[1])
        cell = A[y0:y1, X0:X1]
        bg = np.median(np.concatenate([cell[0], cell[-1], cell[:, 0], cell[:, -1]]), axis=0)
        near = np.sqrt(((cell - bg) ** 2).sum(-1)) <= 30
        lab, _ = ndi.label(near)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        fg = ndi.binary_fill_holes(~np.isin(lab, list(border)))
        lab2, n = ndi.label(fg)
        sizes = ndi.sum(fg, lab2, range(1, n + 1))
        edge = set(np.unique(np.concatenate([lab2[:, 0], lab2[:, -1]]))) - {0}  # pieces of the neighbors
        fg = np.isin(lab2, [j + 1 for j, s in enumerate(sizes) if s > 60 and (j + 1) not in edge])
        big = Image.fromarray(np.dstack([cell.astype("uint8"), (fg * 255).astype("uint8")]), "RGBA")
        big = big.resize((big.width * SCALE, big.height * SCALE), Image.LANCZOS)
        a = np.array(big)
        alpha = ndi.gaussian_filter(a[..., 3].astype(float), 1.2)
        a[..., 3] = alpha.clip(0, 255).astype("uint8")
        big = Image.fromarray(a)
        ys, xs = np.where(a[..., 3] > 10)
        big = big.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        big.save(f"{OUT}/{kind}s/{kind}-{i}.png", optimize=True)
        print(kind, i, big.size)
