"""Make the small website copies of the robots. Usage: python3 -I web_images.py CHARACTER_DIR

Writes CHARACTER_DIR/web/<robot>.webp (360 px tall), from the same poses the document title bar uses.
site/build.mjs copies them into site/dist/robots/.
"""
import os
import sys
from PIL import Image

D = sys.argv[1]
POSES = {"blip": "blip-learning", "ping": "ping-learning", "jank": "jank-listening", "proto": "proto-ready"}
os.makedirs(os.path.join(D, "web"), exist_ok=True)
for name, pose in POSES.items():
    im = Image.open(os.path.join(D, name, "poses", f"{pose}.png")).convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((round(im.width * 360 / im.height), 360), Image.LANCZOS)
    im.save(os.path.join(D, "web", f"{name}.webp"), quality=88, method=6)
    print(name, im.size, os.path.getsize(os.path.join(D, "web", f"{name}.webp")))
