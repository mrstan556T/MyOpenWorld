"""Free AI 3D models for the game, from open models hosted on Hugging Face Spaces.

  uv run --no-project --with gradio_client python Tools/ai3d/gen3d.py NAME "a prompt"      text -> image -> 3D
  uv run --no-project --with gradio_client python Tools/ai3d/gen3d.py NAME --image ref.png image -> 3D

Image: FLUX.1-schnell. 3D: TRELLIS.2 (Microsoft), else Hunyuan3D-2.1 (Tencent), else TripoSG (VAST, the
Tripo team). Output: Tools/ai3d/out/NAME/ (concept image + raw .glb). Then run game_ready.py in Blender to
cut it to a game budget and export an FBX into Assets/_Game/Art/Generated/NAME/.

Quota: the Spaces run on ZeroGPU. Without a token the daily quota is tiny; with a free Hugging Face token
(read access) it is larger. The token is read from the HF_TOKEN environment variable or from
~/.cache/huggingface/token (where `hf auth login` puts it). It is never printed or written anywhere.
"""
import argparse
import os
import shutil
import sys
import time
from pathlib import Path

from gradio_client import Client, handle_file

ROOT = Path(__file__).resolve().parent
STYLE = ("single object, centered, full view, three-quarter angle, plain white background, "
         "stylized fantasy game asset, vibrant colors, soft studio light")


def token():
    t = os.environ.get("HF_TOKEN")
    if t:
        return t.strip()
    f = Path.home() / ".cache" / "huggingface" / "token"
    return f.read_text().strip() if f.exists() else None


def client(space):
    t = token()
    return Client(space, verbose=False, **({"token": t} if t else {}))


def make_image(prompt, out):
    flux = client("black-forest-labs/FLUX.1-schnell")
    img, _ = flux.predict(prompt=f"{prompt}, {STYLE}", seed=0, randomize_seed=True, width=1024, height=1024,
                          num_inference_steps=4, api_name="/infer")
    dst = out / ("concept" + Path(img).suffix)
    shutil.copy(img, dst)
    return dst


def path_of(r):
    """A Gradio file result: a path string, or a dict holding one under 'value' or 'path'."""
    if isinstance(r, (list, tuple)):
        r = r[0]
    if isinstance(r, dict):
        r = r.get("value", r.get("path", r))
        if isinstance(r, dict):
            r = r.get("path")
    return r


def trellis(img, out):
    c = client("microsoft/TRELLIS.2")
    c.predict(api_name="/start_session")
    pre = c.predict(input=handle_file(str(img)), api_name="/preprocess_image")
    pre = pre if isinstance(pre, str) else pre["path"]
    # The free ZeroGPU tier caps one call's GPU time; 512 with fewer steps stays under it.
    return path_of(c.predict(image=handle_file(pre), seed=0, resolution="512", ss_sampling_steps=12,
                             shape_slat_sampling_steps=12, tex_slat_sampling_steps=12,
                             decimation_target=100000, texture_size=1024, api_name="/generate_glb"))


def hunyuan(img, out):
    c = client("tencent/Hunyuan3D-2.1")
    r = c.predict(image=handle_file(str(img)), steps=30, guidance_scale=5.0, seed=1234, octree_resolution=256,
                  check_box_rembg=True, num_chunks=8000, randomize_seed=True, api_name="/generation_all")
    tex, shape = path_of(r[1]), path_of(r[0])
    return tex or shape  # textured mesh first, shape only as a fallback


def triposg(img, out):
    c = client("VAST-AI/TripoSG")
    c.predict(api_name="/start_session")
    seg = c.predict(image=handle_file(str(img)), api_name="/run_segmentation")
    seg = handle_file(seg if isinstance(seg, str) else seg["path"])
    shape = path_of(c.predict(image=seg, seed=0, num_inference_steps=50, guidance_scale=7.0, simplify=True,
                              target_face_num=60000, api_name="/image_to_3d"))
    return path_of(c.predict(image=seg, mesh_path=handle_file(shape), seed=0, api_name="/run_texture"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("prompt", nargs="?")
    ap.add_argument("--image")
    a = ap.parse_args()
    out = ROOT / "out" / a.name
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    img = Path(a.image) if a.image else make_image(a.prompt, out)
    print(f"image: {img} ({time.time() - t0:.0f}s)")
    errors = []
    for name, fn in (("TRELLIS.2", trellis), ("Hunyuan3D-2.1", hunyuan), ("TripoSG", triposg)):
        try:
            glb = fn(img, out)
            dst = out / f"{a.name}.glb"
            shutil.copy(glb, dst)
            print(f"model: {dst} by {name} ({time.time() - t0:.0f}s)")
            return 0
        except Exception as e:  # quota, sleeping Space, changed API: try the next one
            errors.append(f"{name}: {str(e)[:160]}")
            print(errors[-1], file=sys.stderr)
    print("no model made", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
