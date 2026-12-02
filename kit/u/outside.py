import os
import bpy
bpy.ops.wm.open_mainfile(filepath=os.environ["UD"] + "/scene.blend")
sc = bpy.context.scene
for o in sc.objects:
    if o.type in ("MESH", "CURVE", "EMPTY", "LIGHT"): o.hide_render = True
cd = bpy.data.cameras.new("PANO"); cd.type = "PANO"
try: cd.panorama_type = "EQUIRECTANGULAR"
except Exception: cd.cycles.panorama_type = "EQUIRECTANGULAR"
o = bpy.data.objects.new("PANO", cd); sc.collection.objects.link(o); o.location = tuple(float(v) for v in os.environ.get("PANO", "3.9,0.7,1.5").split(",")); o.rotation_euler = (1.5708, 0, -1.5708)
sc.camera = o; sc.cycles.samples = 8; sc.cycles.use_denoising = False
sc.render.resolution_x = 2048; sc.render.resolution_y = 1024
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 85
sc.render.filepath = os.environ["UD"] + "/site/outside.jpg"; bpy.ops.render.render(write_still=True); print("PANO OK")
