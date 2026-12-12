"""Blender (headless): turn a raw AI .glb into a game-ready FBX for Unity.

  "D:/TAN_FILE/Work/Blender/blender.exe" -b --factory-startup --python-exit-code 1 -P Tools/ai3d/game_ready.py -- \
      Tools/ai3d/out/NAME/NAME.glb NAME [--tris 8000] [--height 1.0]

Joins the meshes, decimates to the triangle budget (pixel-bound laptop RTX 2050: props 3-8k, big pieces
15k), puts the pivot at the bottom centre, scales to the given height in metres, and writes
Assets/_Game/Art/Generated/NAME/NAME.fbx with its textures beside it as PNG.
"""
import sys
from pathlib import Path

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
src, name = Path(argv[0]).resolve(), argv[1]
tris = int(argv[argv.index("--tris") + 1]) if "--tris" in argv else 8000
height = float(argv[argv.index("--height") + 1]) if "--height" in argv else 0.0

project = Path(__file__).resolve().parents[2]
out_dir = project / "Assets" / "_Game" / "Art" / "Generated" / name
out_dir.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(src))
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise SystemExit("no mesh in " + str(src))

# One object with transforms applied.
for o in bpy.context.scene.objects:
    o.select_set(o in meshes)
bpy.context.view_layer.objects.active = meshes[0]
with bpy.context.temp_override(active_object=meshes[0], selected_objects=meshes, selected_editable_objects=meshes):
    if len(meshes) > 1:
        bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
ob.parent = None
ob.matrix_world = ob.matrix_world.copy()
with bpy.context.temp_override(active_object=ob, selected_objects=[ob], selected_editable_objects=[ob]):
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
ob.name = ob.data.name = "SM_" + name

# AI meshes arrive split along every UV/normal seam: weld them, or the decimator tears the surface apart.
import bmesh
bm = bmesh.new()
bm.from_mesh(ob.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
bm.to_mesh(ob.data)
bm.free()

before = sum(len(p.vertices) - 2 for p in ob.data.polygons)
if before > tris:
    # Data API (no operator context): evaluate the Decimate modifier into a new mesh.
    mod = ob.modifiers.new("Decimate", "DECIMATE")
    mod.ratio = tris / before
    mod.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get()
    new = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    old_mesh = ob.data
    ob.modifiers.remove(mod)
    ob.data = new
    bpy.data.meshes.remove(old_mesh)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
after = sum(len(p.vertices) - 2 for p in ob.data.polygons)

# Pivot at the bottom centre, optional real-world height.
bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb)))
hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
pivot = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))
ob.data.transform(__import__("mathutils").Matrix.Translation(-pivot))
if height > 0 and hi.z - lo.z > 1e-4:
    s = height / (hi.z - lo.z)
    ob.data.transform(__import__("mathutils").Matrix.Scale(s, 4))
ob.location = (0, 0, 0)
for p in ob.data.polygons:
    p.use_smooth = True

# Textures next to the FBX as PNG so Unity imports them as normal assets.
for img in bpy.data.images:
    if img.size[0] == 0:
        continue
    img.filepath_raw = str(out_dir / f"T_{name}_{img.name.replace(' ', '_').split('.')[0]}.png")
    img.file_format = "PNG"
    img.save()

for o in list(bpy.context.scene.objects):
    if o != ob:
        bpy.data.objects.remove(o)
bpy.ops.export_scene.fbx(filepath=str(out_dir / f"{name}.fbx"), use_selection=False, object_types={"MESH"},
                         apply_scale_options="FBX_SCALE_UNITS", axis_forward="-Z", axis_up="Y",
                         bake_space_transform=True, mesh_smooth_type="FACE", use_triangles=True,
                         path_mode="RELATIVE", embed_textures=False, add_leaf_bones=False)
d = ob.dimensions
print(f"@@JSON@@ {{\"name\": \"{name}\", \"tris_before\": {before}, \"tris\": {after}, "
      f"\"size\": [{d.x:.2f}, {d.y:.2f}, {d.z:.2f}], \"out\": \"{(out_dir / (name + '.fbx')).as_posix()}\"}}")
