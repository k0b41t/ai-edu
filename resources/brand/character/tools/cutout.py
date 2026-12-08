"""Remove a flat background from an image-generator picture and keep only the character.

Usage: python3 -I cutout.py SOURCE.png OUT.png [R G B] [TOLERANCE]

Pixels close to the background color that touch the image border become transparent.
Holes inside the character are filled, and only the largest shape is kept, which also
drops stray marks around the character. Default background is sampled from the top-left corner.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

src = Image.open(sys.argv[1]).convert("RGB")
im = np.array(src).astype(int)
bg = np.array([int(v) for v in sys.argv[3:6]]) if len(sys.argv) >= 6 else im[5, 5]
tol = float(sys.argv[6]) if len(sys.argv) >= 7 else 30.0

near = np.sqrt(((im - bg) ** 2).sum(-1)) <= tol
lab, _ = ndi.label(near)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
fg = ndi.binary_fill_holes(~np.isin(lab, list(border)))
lab2, n = ndi.label(fg)
fg = lab2 == (np.argmax(ndi.sum(fg, lab2, range(1, n + 1))) + 1)
alpha = (ndi.gaussian_filter(fg.astype(float), 1.0) * 255).clip(0, 255).astype("uint8")
Image.fromarray(np.dstack([np.array(src), alpha]), "RGBA").save(sys.argv[2])
