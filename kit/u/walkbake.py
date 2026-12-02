import os
# Bake one lightmap atlas (diffuse direct+indirect, no albedo) for group grp from prep.blend.
import bpy, sys, numpy as np
A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:])
g = A["grp"]; res = int(A.get("res", 2048)); spp = int(A.get("spp", 64))
bpy.ops.wm.open_mainfile(filepath=os.environ["UD"] + "/prep.blend")
sc = bpy.context.scene; vl = bpy.context.view_layer
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = spp; sc.cycles.use_denoising = bool(int(A.get("denoise", 0)))
sc.cycles.max_bounces = 6; sc.cycles.sample_clamp_indirect = 6.0
img = bpy.data.images.new(f"lm_{g}", res, res, float_buffer=True)
objs = [o for o in sc.objects if o.type == "MESH" and o.get("grp") == g]
mats = {m for o in objs for m in o.data.materials if m}
for m in mats:
    m.use_nodes = True; n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; n.name = "BAKE_LM"; m.node_tree.nodes.active = n
bpy.ops.object.select_all(action="DESELECT")
for o in objs:
    o.select_set(True); o.data.uv_layers.active = o.data.uv_layers["LM"]
vl.objects.active = objs[0]
bk = sc.render.bake; bk.margin = 8; bk.use_pass_direct = True; bk.use_pass_indirect = True; bk.use_pass_color = False
bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, margin=8, use_clear=True)
px = np.empty(res * res * 4, np.float32); img.pixels.foreach_get(px)
np.save(os.environ["UD"] + f"/lm_{g}.npy", px.reshape(res, res, 4)[:, :, :3].astype(np.float16))
print("BAKED", g, float(px.reshape(-1, 4)[:, :3].mean()))
