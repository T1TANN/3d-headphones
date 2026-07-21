#!/usr/bin/env python3
"""Build brand-page image crops from already-sliced film frames.
Zero new generations — just reframes existing WebP frames."""
import os
from PIL import Image

FR = "d:/3d-website/nexus-gaming/frames"
OUT = "d:/3d-website/nexus-gaming/assets/img"
os.makedirs(OUT, exist_ok=True)


def frame(n):
    return Image.open(os.path.join(FR, f"frame_{n:04d}.webp")).convert("RGB")


def crop_ar(img, ar_w, ar_h, zoom=1.0, cx=0.5, cy=0.5):
    """Center-ish crop to target aspect ratio, optional zoom + focal point."""
    W, H = img.size
    target = ar_w / ar_h
    # base crop box at full height or width
    if W / H > target:
        ch = H / zoom
        cw = ch * target
    else:
        cw = W / zoom
        ch = cw / target
    x = (W - cw) * cx
    y = (H - ch) * cy
    return img.crop((int(x), int(y), int(x + cw), int(y + ch)))


def save(img, name):
    p = os.path.join(OUT, name)
    img.save(p, "WEBP", quality=84)
    print("wrote", name, img.size)


# hero — clean product shot, 4:3
save(crop_ar(frame(45), 4, 3, zoom=1.05), "hero-crop.webp")
# driver detail — tighter zoom into center
save(crop_ar(frame(210), 4, 3, zoom=1.7, cy=0.5), "driver-crop.webp")
# rgb / rotation — mid rotation, 4:3
save(crop_ar(frame(300), 4, 3, zoom=1.15), "rgb-crop.webp")
# gallery
save(crop_ar(frame(60), 4, 3, zoom=1.1), "gallery-1.webp")
save(crop_ar(frame(330), 4, 5, zoom=1.3), "gallery-2.webp")
save(crop_ar(frame(480), 1, 1, zoom=1.4), "gallery-3.webp")
save(crop_ar(frame(600), 16, 10, zoom=1.0), "gallery-4.webp")
print("done")
