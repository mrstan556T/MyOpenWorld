# Procedural bamboo leaf-spray atlas (2x2 tiles of 512): colour+alpha and a tangent-space normal map.
# Usage: python -I bamboo_atlas.py <out_dir>
import sys, math, random
import numpy as np
from PIL import Image

out = sys.argv[1]
S = 2048            # supersampled, downscaled to 1024
T = S // 2
rng = random.Random(11)
B = [0, 0, S, S]   # current tile bounds: x0, y0, x1, y1

col = np.zeros((S, S, 3), np.float32)
alpha = np.zeros((S, S), np.float32)
nrm = np.zeros((S, S, 3), np.float32); nrm[..., 2] = 1.0

yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)

def stroke(x0, y0, x1, y1, width, c):
    """A twig segment as a soft capsule."""
    minx, maxx = int(max(B[0], min(x0, x1) - width - 2)), int(min(B[2], max(x0, x1) + width + 2))
    miny, maxy = int(max(B[1], min(y0, y1) - width - 2)), int(min(B[3], max(y0, y1) + width + 2))
    if minx >= maxx or miny >= maxy: return
    X = xx[miny:maxy, minx:maxx]; Y = yy[miny:maxy, minx:maxx]
    dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy + 1e-6
    t = np.clip(((X - x0) * dx + (Y - y0) * dy) / L2, 0, 1)
    d = np.hypot(X - (x0 + t * dx), Y - (y0 + t * dy))
    m = np.clip(width - d, 0, 1)
    sl = (slice(miny, maxy), slice(minx, maxx))
    col[sl] = col[sl] * (1 - m[..., None]) + np.array(c) * m[..., None]
    alpha[sl] = np.maximum(alpha[sl], m)

def leaf(bx, by, ang, length, width, base_col):
    """A lanceolate bamboo leaf from (bx, by) pointing at ang, drooping slightly."""
    ca, sa = math.cos(ang), math.sin(ang)
    r = length + width
    minx, maxx = int(max(B[0], bx - r)), int(min(B[2], bx + r))
    miny, maxy = int(max(B[1], by - r)), int(min(B[3], by + r))
    if minx >= maxx or miny >= maxy: return
    X = xx[miny:maxy, minx:maxx] - bx; Y = yy[miny:maxy, minx:maxx] - by
    u = X * ca + Y * sa          # along the leaf
    v = -X * sa + Y * ca         # across
    s = u / length
    droop = 0.18 * length * s * s
    v = v - droop
    # outline: short petiole, widest at 30%, long tapering tip
    prof = np.where(s < 0.3, np.sqrt(np.clip(s / 0.3, 0, 1)), np.clip((1 - s) / 0.7, 0, 1) ** 0.85)
    half = width * 0.5 * prof
    inside = (s > 0.02) & (s < 1.0) & (np.abs(v) < half)
    edge = np.clip(half - np.abs(v), 0, 1.5) / 1.5
    m = np.where(inside, edge, 0).astype(np.float32)
    if m.max() <= 0: return
    across = np.clip(v / np.maximum(half, 1e-3), -1, 1)
    # colour: midrib lighter, parallel veins, yellow-brown dry tips on some leaves
    c = np.array(base_col, np.float32)[None, None, :] * np.ones_like(m)[..., None]
    vein = 0.94 + 0.06 * np.cos(across * 18.0)
    rib = 1.0 + 0.22 * np.exp(-(across * 10) ** 2)
    shade = 0.82 + 0.18 * (1 - np.abs(across))
    tipdry = np.clip((s - 0.82) / 0.18, 0, 1) * (rng.random() < 0.35)
    c = c * (vein * rib * shade)[..., None]
    c = c * (1 - tipdry[..., None] * 0.5) + np.array([0.55, 0.45, 0.22]) * tipdry[..., None] * 0.5
    sl = (slice(miny, maxy), slice(minx, maxx))
    cover = m > alpha[sl] - 0.001   # later leaves sit on top
    w = (m * cover)[..., None]
    col[sl] = col[sl] * (1 - w) + c * w
    alpha[sl] = np.maximum(alpha[sl], m)
    # normal: leaf folded along the midrib (V-shape) plus a slight lengthwise curl
    nx_l = -across * 0.45            # across-leaf tilt
    ny_l = -(s - 0.5) * 0.25         # along-leaf curl
    # rotate local (along=u, across=v) into texture x/y
    nX = ny_l * ca - nx_l * sa
    nY = ny_l * sa + nx_l * ca
    n = np.stack([nX, -nY, np.ones_like(nX)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    nrm[sl] = nrm[sl] * (1 - w) + n * w

greens = [(0.30, 0.38, 0.13), (0.36, 0.43, 0.16), (0.26, 0.33, 0.12), (0.42, 0.47, 0.20), (0.33, 0.40, 0.18)]
for tile in range(4):
    ox, oy = (tile % 2) * T, (tile // 2) * T
    B[:] = [ox + 6, oy + 6, ox + T - 6, oy + T - 6]
    # main twig from the bottom centre arching up, side twigs with leaf fans
    x, y = ox + T * 0.5, oy + T * 0.985
    ang = -math.pi / 2 + rng.uniform(-0.25, 0.25)
    pts = []
    for k in range(9):
        nx_, ny_ = x + math.cos(ang) * T * 0.072, y + math.sin(ang) * T * 0.072
        stroke(x, y, nx_, ny_, 3.2 - k * 0.25, (0.38, 0.34, 0.2))
        pts.append((nx_, ny_, ang))
        x, y = nx_, ny_
        ang += rng.uniform(-0.18, 0.18)
    for k, (px, py, a) in enumerate(pts[1:]):
        for side in (-1, 1):
            if rng.random() < 0.25: continue
            n = rng.randint(2, 4)
            for j in range(n):
                la = a + side * rng.uniform(0.5, 1.4) + rng.uniform(-0.2, 0.2)
                L = T * rng.uniform(0.2, 0.32) * (0.75 + 0.25 * (k / len(pts)))
                leaf(px, py, la, L, L * rng.uniform(0.14, 0.18), rng.choice(greens))
    # crown leaves at the tip
    tx, ty, ta = pts[-1]
    for j in range(5):
        la = ta + rng.uniform(-0.9, 0.9)
        L = T * rng.uniform(0.22, 0.3)
        leaf(tx, ty, la, L, L * 0.16, rng.choice(greens))

alpha = np.clip(alpha, 0, 1)

# dilate colours into transparent texels so mips do not darken the edges
from PIL import ImageFilter
rgb = (np.clip(col, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)
a8 = (alpha * 255).astype(np.uint8)
img = Image.fromarray(np.dstack([rgb, a8]), 'RGBA')
filled = Image.fromarray(rgb)
mask = Image.fromarray(a8)
for _ in range(6):
    blur = filled.filter(ImageFilter.MaxFilter(5))
    filled = Image.composite(filled, blur, mask.point(lambda v: 255 if v > 20 else 0))
    mask = mask.filter(ImageFilter.MaxFilter(5))
final = Image.merge('RGBA', (*filled.split(), Image.fromarray(a8)))
final.resize((1024, 1024), Image.BOX).save(f'{out}/bamboo_leaves_diff.png')
n8 = ((nrm * 0.5 + 0.5) * 255).astype(np.uint8)
Image.fromarray(n8).resize((1024, 1024), Image.BOX).save(f'{out}/bamboo_leaves_nor_gl.png')
print('ok', (alpha > 0.5).mean())
