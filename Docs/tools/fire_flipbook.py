"""Fire and smoke flipbooks (4x4 frames, 256 px each) for the campfire particles.
fire:  R = flame temperature/intensity (0..1), one tongue that is born low and bright, rises, stretches,
       tears into wisps and fades. Colour is applied in the shader from this value (black-body ramp).
smoke: R = density of a soft billowing puff that grows and thins.
Usage: python fire_flipbook.py <out_dir>
"""
import sys, numpy as np
from PIL import Image

rng = np.random.default_rng(7)
F = 256
G = 4

def value_noise(shape, scale, seed):
    r = np.random.default_rng(seed)
    gh, gw = int(shape[0] / scale) + 3, int(shape[1] / scale) + 3
    grid = r.random((gh, gw))
    y = np.arange(shape[0]) / scale
    x = np.arange(shape[1]) / scale
    yi, xi = np.floor(y).astype(int), np.floor(x).astype(int)
    yf, xf = y - yi, x - xi
    yf = yf * yf * (3 - 2 * yf); xf = xf * xf * (3 - 2 * xf)
    a = grid[yi][:, xi]; b = grid[yi][:, xi + 1]
    c = grid[yi + 1][:, xi]; d = grid[yi + 1][:, xi + 1]
    top = a + (b - a) * xf[None, :]
    bot = c + (d - c) * xf[None, :]
    return top + (bot - top) * yf[:, None]

def fbm(shape, base, seed, oct=5):
    acc = np.zeros(shape); amp = 1.0; tot = 0
    for o in range(oct):
        acc += amp * value_noise(shape, base / (2 ** o), seed + o * 31)
        tot += amp; amp *= 0.5
    return acc / tot

def big_noise(seed, H=F * 3, W=F):
    return fbm((H, W), 64, seed), fbm((H, W), 40, seed + 100)

def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def fire(out):
    sheet = np.zeros((F * G, F * G), np.float32)
    n1, n2 = big_noise(11)
    yy, xx = np.mgrid[0:F, 0:F].astype(np.float32)
    u = (xx / (F - 1)) * 2 - 1           # -1..1
    v = 1 - yy / (F - 1)                 # 0 bottom .. 1 top
    for k in range(G * G):
        t = k / (G * G - 1)              # life 0..1
        scroll = int(t * F * 1.6)
        w1 = n1[F * 2 - scroll: F * 3 - scroll]
        w2 = n2[F * 2 - scroll: F * 3 - scroll]
        # displace sideways more higher up and later in life
        du = (w1 - 0.5) * (0.2 + 0.7 * v) * (0.5 + 0.8 * t)
        uu = u + du
        rise = 0.05 + 0.4 * t           # the body of the tongue climbs over its life
        height = 0.85 + 0.1 * t
        vv = (v - rise * 0.35) / height
        width = 0.6 * np.clip(1 - vv, 0, 1) ** 0.75 * (1.0 - 0.3 * t) + 1e-3
        body = np.exp(-(uu / width) ** 2 * 1.6) * smoothstep(-0.12, 0.08, vv) * smoothstep(1.05, 0.55, vv)
        detail = 0.75 + 0.8 * (w2 - 0.5) + 0.45 * (fbm((F, F), 18, 500 + k, 3) - 0.5)
        val = body * detail
        # tear into wisps: threshold rises with age
        thr = 0.1 + 0.35 * t
        val = smoothstep(thr, thr + 0.5, val)
        val *= (1 - smoothstep(0.7, 1.0, t)) * (1 - 0.35 * t)  # fade out at end of life
        val *= 0.55 + 0.45 * smoothstep(0.0, 0.15, t)
        # edge of the frame stays black
        val *= smoothstep(1.0, 0.85, np.abs(u)) * smoothstep(1.0, 0.93, v) * smoothstep(0.0, 0.04, v)
        gx, gy = k % G, k // G
        sheet[gy * F:(gy + 1) * F, gx * F:(gx + 1) * F] = val
    img = (np.clip(sheet, 0, 1) ** 0.9 * 255).astype(np.uint8)
    Image.fromarray(img, "L").convert("RGB").save(out)

def smoke(out):
    sheet = np.zeros((F * G, F * G), np.float32)
    yy, xx = np.mgrid[0:F, 0:F].astype(np.float32)
    u = (xx / (F - 1)) * 2 - 1
    v = (yy / (F - 1)) * 2 - 1
    r = np.sqrt(u * u + v * v)
    base = fbm((F * 2, F * 2), 48, 900)
    for k in range(G * G):
        t = k / (G * G - 1)
        rad = 0.45 + 0.45 * t
        off = int(t * F * 0.5)
        n = base[off: off + F, off // 2: off // 2 + F]
        d = smoothstep(rad, rad * 0.25, r + (n - 0.5) * 0.7)
        d *= 0.55 + 0.9 * (fbm((F, F), 22, 1300 + k, 3) - 0.5) + 0.45
        d *= (1 - t) ** 1.3 * smoothstep(0, 0.12, t + 0.03)
        gx, gy = k % G, k // G
        sheet[gy * F:(gy + 1) * F, gx * F:(gx + 1) * F] = np.clip(d, 0, 1)
    img = (sheet * 255).astype(np.uint8)
    Image.fromarray(img, "L").convert("RGB").save(out)

if __name__ == "__main__":
    o = sys.argv[1]
    fire(o + "/fire_flipbook.png")
    smoke(o + "/smoke_flipbook.png")
    print("ok")
