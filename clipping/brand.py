"""Profile picture (1080x1080) and YouTube banner (2560x1440) for the clipping page.
usage: python3 brand.py "Founder Minutes" FM out_dir"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
name, mono, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
BG, ACC, TXT = (14, 14, 16), (255, 214, 0), (245, 245, 245)

# profile picture: monogram in a yellow ring (platforms crop it to a circle)
s = 1080
im = Image.new("RGB", (s, s), BG); d = ImageDraw.Draw(im)
d.ellipse([90, 90, s - 90, s - 90], outline=ACC, width=34)
f = ImageFont.truetype(ANTON, 400)
d.text((s / 2, s / 2 - 10), mono, font=f, fill=TXT, anchor="mm")
d.rectangle([s / 2 - 150, s / 2 + 215, s / 2 + 150, s / 2 + 235], fill=ACC)
im.save(f"{out}/profile_picture.png")

# YouTube banner: keep words inside the 1546x423 safe area in the middle
W, H = 2560, 1440
bn = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(bn)
for i in range(0, W, 80):  # subtle diagonal lines
    d.line([(i, 0), (i - 500, H)], fill=(24, 24, 28), width=3)
f1 = ImageFont.truetype(ANTON, 170); f2 = ImageFont.truetype(ANTON, 62)
d.text((W / 2, H / 2 - 60), name.upper(), font=f1, fill=TXT, anchor="mm")
tag = "BUSINESS · MONEY · MINDSET  —  NEW CLIPS DAILY"
d.text((W / 2, H / 2 + 95), tag, font=f2, fill=ACC, anchor="mm")
bn.save(f"{out}/youtube_banner.png")
print("ok", out)
