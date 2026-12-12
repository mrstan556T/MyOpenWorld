"""Tint masks (R skin, G hair, B cloth) for the two Mixamo peasant atlases, plus a modest linen blouse for the girl.

Usage: python -I Tools/make_traveler_masks.py Assets/_EchoesOfEden/Art/Models/Characters/Traveler/Textures
(run once on freshly extracted Peasant_Girl_diffuse.png / Peasant_Man_diffuse.png; it repaints the girl diffuse in place)."""
import sys, colorsys
import numpy as np
from PIL import Image

d = sys.argv[1]

def hsv(a):
    r, g, b = [a[..., i] / 255.0 for i in range(3)]
    mx = np.max(a, axis=-1) / 255.0; mn = np.min(a, axis=-1) / 255.0
    v = mx; s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    delta = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, ((g - b) / delta) % 6, np.where(mx == g, (b - r) / delta + 2, (r - g) / delta + 4)) * 60
    return h, s, v

def box(shape, *rects):
    m = np.zeros(shape[:2], bool)
    for x0, y0, x1, y1 in rects: m[y0:y1, x0:x1] = True
    return m

def save(name, skin, hair, cloth):
    hair &= ~skin; cloth &= ~skin & ~hair
    out = np.stack([skin, hair, cloth], -1).astype(np.uint8) * 255
    img = Image.fromarray(out)
    from PIL import ImageFilter
    img = img.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2))   # soft edges, no seams at UV borders
    img.save(f"{d}/{name}_mask.png")

# ---------- girl ----------
src = Image.open(f"{d}/Peasant_Girl_diffuse.png").convert("RGB")
a = np.asarray(src).astype(np.float32)
h, s, v = hsv(a)
skinish = (h >= 5) & (h <= 38) & (s >= 0.15) & (s <= 0.54) & (v >= 0.55)
garment = box(a.shape, (0, 430, 765, 1024), (0, 0, 232, 392), (830, 540, 1024, 1024), (715, 520, 845, 800), (205, 0, 300, 320))
# modest blouse: the skin of the low neckline becomes plain linen, shading kept from the original
from PIL import ImageFilter
bodice = (v < 0.42)
chest = box(a.shape, (398, 290, 608, 388)) & ~bodice & (h <= 40)
lum = np.asarray(Image.fromarray(a.mean(-1).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)[..., None]
linen = np.array([222, 210, 186], np.float32)
weave = (np.sin(np.arange(a.shape[1])[None, :] * 1.7) * np.sin(np.arange(a.shape[0])[:, None] * 1.9))[..., None] * 5
blouse = np.clip(linen * (lum / max(1.0, lum[chest].mean())) ** 0.3 + weave, 0, 255)
a2 = a.copy(); a2[chest] = blouse[chest]
Image.fromarray(a2.astype(np.uint8)).save(f"{d}/Peasant_Girl_diffuse.png")
skin = skinish & ~garment & ~chest & ~box(a.shape, (330, 0, 660, 92))
hairish = (h >= 25) & (h <= 65) & (s >= 0.05) & (s <= 0.5) & (v >= 0.3)
hair = hairish & box(a.shape, (680, 8, 1024, 330), (28, 380, 180, 462), (598, 240, 652, 362), (740, 740, 882, 842), (575, 95, 655, 178), (425, 382, 548, 428))
gold = (h >= 38) & (h <= 62) & (s >= 0.5) & (v >= 0.45)
eye = box(a.shape, (540, 200, 735, 445)) & (s < 0.12) & (v > 0.6)
bg = (np.abs(a - a[2, 2]).sum(-1) < 12)
cloth = ~gold & ~eye & ~bg
save("Peasant_Girl", skin, hair, cloth)

# ---------- man ----------
a = np.asarray(Image.open(f"{d}/Peasant_Man_diffuse.png").convert("RGB")).astype(np.float32)
h, s, v = hsv(a)
skin = (h >= 5) & (h <= 38) & (s >= 0.12) & (s <= 0.52) & (v >= 0.48)
skin &= ~box(a.shape, (0, 0, 470, 1024))   # striped shirt and trousers
face = box(a.shape, (325, 380, 785, 735))
hair = face & (s < 0.16) & (v > 0.55)
eye = box(a.shape, (545, 800, 695, 875)) & (s < 0.15)
bg = (a.min(-1) > 248)
metal = box(a.shape, (605, 880, 870, 1024)) & (s < 0.15)
cloth = ~bg & ~eye & ~metal
save("Peasant_Man", skin, hair, cloth)
print("ok")
