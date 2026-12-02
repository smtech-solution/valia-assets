import os
# Walk-through prep: apply modifiers, group objects, give every baked object a second UV ("LM") packed per group.
import bpy, sys
bpy.ops.wm.open_mainfile(filepath=os.environ["UD"] + "/scene.blend")
sc = bpy.context.scene; vl = bpy.context.view_layer
SHELL = ("FLR_", "CEIL", "WAL_", "DOOR_", "BLK_", "POCKET_", "TILE_", "GLZ_sill", "GLZ_head", "GLZ_mull", "BAL_floor", "BAL_wall",
         "BAL_soffit", "BAL_threshold", "BAL_rail", "KIT_", "WARD_")
NOBAKE = ("GLZ_glass", "BAL_glass", "BATH_shower_glass", "SHEER_", "DL_", "FOY_mirror", "BATH_mirror", "PLANT_")
def root(o):
    while o.parent: o = o.parent
    return o
cut = bpy.data.objects.get("CUT_sink")
meshes = [o for o in sc.objects if o.type in ("MESH", "CURVE") and not o.hide_render]
bpy.ops.object.select_all(action="DESELECT")
for o in meshes: o.select_set(True)
vl.objects.active = meshes[0]
bpy.ops.object.make_single_user(object=True, obdata=True, material=False)
bpy.ops.object.convert(target="MESH")
if cut: bpy.data.objects.remove(cut, do_unlink=True)
cnt = {"shell": 0, "furn": 0, "nobake": 0}
for o in sc.objects:
    if o.type != "MESH": continue
    nm = root(o).name
    mats = [m.name for m in o.data.materials if m]
    g = "nobake" if (nm.startswith(NOBAKE) or any(m in ("glazing", "mirror", "sheer", "led") for m in mats)) else ("shell" if nm.startswith(SHELL) else "furn")
    o["grp"] = g; cnt[g] += 1
    uv = o.data.uv_layers
    while len(uv) > 1: uv.remove(uv[-1])
    if len(uv) == 0: uv.new(name="UVMap")
    uv[0].active_render = True
# web budget: decimate dense loose items (pebbles, soil, leaves, scanned chairs) before the lightmap unwrap
dec = 0
for o in sc.objects:
    if o.type != "MESH" or o.get("grp") == "shell": continue
    n = len(o.data.vertices); nm = o.name.lower()
    tgt = 1200 if ("pebble" in nm or "dirt" in nm) else (16000 if "leaves" in nm else 5000)
    if n > tgt:
        md = o.modifiers.new("dec", "DECIMATE"); md.ratio = tgt / n
        vl.objects.active = o; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True)
        bpy.ops.object.modifier_apply(modifier="dec"); dec += n - len(o.data.vertices)
print("DECIMATED verts removed", dec)
for g in ("shell", "furn"):
    objs = [o for o in sc.objects if o.type == "MESH" and o.get("grp") == g]
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        lm = o.data.uv_layers.new(name="LM"); o.data.uv_layers.active = lm; o.data.uv_layers[0].active_render = True
        o.select_set(True)
    vl.objects.active = objs[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.0, scale_to_bounds=False)
    bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")
print("PREP", cnt)
bpy.ops.wm.save_as_mainfile(filepath=os.environ["UD"] + "/prep.blend")
print("SAVED")
