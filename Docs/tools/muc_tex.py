# Recolour the CC-BY "PitBull" albedo (Joseph AYYAD, Sketchfab) into Mực: charcoal-black coat, greying muzzle, brown eyes.
# Usage: python -I muc_tex.py <in_albedo.png> <out.png> <preview.jpg>
import sys
import numpy as np
from PIL import Image

src, dst, prev = sys.argv[1:4]
im = np.array(Image.open(src).convert('RGB')).astype(np.float32) / 255
H, W = im.shape[:2]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / W
lum = im @ np.array([0.3, 0.59, 0.11], np.float32)
r, g = im[..., 0], im[..., 1]
eyes = ((xx - 0.326) ** 2 + (yy - 0.098) ** 2 < 0.075 ** 2) | ((xx - 0.485) ** 2 + (yy - 0.183) ** 2 < 0.075 ** 2)
reddish = (r > g * 1.35) & (r > 0.3)
bg = lum > 0.93
fur = ~eyes & ~reddish & ~bg
# keep the painted fur detail: local contrast from the source, pulled into a charcoal range;
# the white chest patch is compressed so it reads as dusty grey, not white
l = np.clip(lum, 0, 1)
l = np.where(l > 0.4, 0.4 + (l - 0.4) * 0.25, l)
coat = 0.06 + 0.55 * l
tint = np.stack([coat * 1.03, coat * 1.0, coat * 0.95], -1)
rng = np.random.default_rng(1)
tint += rng.normal(0, 0.015, (H, W)).astype(np.float32)[..., None]
out = np.where(fur[..., None], tint, im)
# greying muzzle (head island, bottom centre of the atlas), salt-and-pepper hairs
mz = np.exp(-(((xx - 0.45) / 0.07) ** 2 + ((yy - 0.95) / 0.06) ** 2))
mz2 = np.exp(-(((xx - 0.45) / 0.12) ** 2 + ((yy - 0.9) / 0.045) ** 2)) * 0.5
grey = np.clip(mz + mz2, 0, 1)[..., None] * fur[..., None]
salt = (rng.random((H, W)) > 0.5).astype(np.float32)[..., None]
out = out * (1 - grey * 0.7 * salt) + np.array([0.5, 0.49, 0.47]) * grey * 0.7 * salt
iris = eyes & (lum < 0.55)
out[iris] = out[iris] * 0.4 + np.array([0.33, 0.2, 0.09]) * 0.6
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(dst)
p = Image.open(dst); p.thumbnail((768, 768)); p.save(prev)
print('ok')
