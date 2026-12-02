import bpy, sys, os
A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); D = f"/home/user/u/{A['unit']}"
bpy.ops.wm.open_mainfile(filepath=D + "/scene.blend"); sc = bpy.context.scene
sc.cycles.samples = int(A.get("spp", 24)); sc.render.resolution_x = 960; sc.render.resolution_y = 540
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 80
os.makedirs(D + "/q", exist_ok=True)
for c in [o for o in sc.objects if o.type == "CAMERA" and o.name.startswith("CAM_")]:
    sc.camera = c; sc.render.filepath = f"{D}/q/{c.name}.jpg"; bpy.ops.render.render(write_still=True); print("R", c.name, flush=True)
