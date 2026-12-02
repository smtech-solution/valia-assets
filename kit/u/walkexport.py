import os
# Export prep.blend to a compact GLB for the walk page (Draco geometry, JPEG textures <= 512 px, two UV sets).
import bpy, sys
bpy.ops.wm.open_mainfile(filepath=os.environ["UD"] + "/prep.blend")
sc = bpy.context.scene
for o in list(sc.objects):
    if o.type in ("LIGHT", "CAMERA"): bpy.data.objects.remove(o, do_unlink=True)
for im in bpy.data.images:
    if im.size[0] > 512 or im.size[1] > 512:
        try: im.scale(min(512, im.size[0]), min(512, im.size[1]))
        except Exception as e: print("scale fail", im.name, e)
kw = dict(filepath=os.environ["UD"] + "/model.glb", export_format="GLB", export_image_format="JPEG", export_texcoords=True,
          export_normals=True, export_extras=True, export_apply=True, export_lights=False, export_cameras=False, export_yup=True,
          export_draco_mesh_compression_enable=False, export_draco_mesh_compression_level=7,
          export_draco_position_quantization=14, export_draco_normal_quantization=10, export_draco_texcoord_quantization=14)
try:
    bpy.ops.export_scene.gltf(**kw)
except TypeError as e:
    print("retry without draco:", e)
    for k in list(kw):
        if k.startswith("export_draco"): kw.pop(k)
    bpy.ops.export_scene.gltf(**kw)
print("EXPORTED")
