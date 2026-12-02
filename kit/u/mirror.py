# Build a mirrored unit from a source unit script: run the source build, reflect everything about x = WM/2, re-bake transforms, flip normals.
# Usage inside a unit file: SRC, D, WM set; then exec(open("/home/user/u/mirror.py").read())
src = open(SRC).read().replace('D = "/home/user/u/', 'D_SRC = "/home/user/u/')
src = src.replace("exec(open(\"/home/user/u/lib_tail.py\").read())\nfinish(CFG)", "")
exec(src)
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.type in ("CAMERA", "LIGHT"): continue
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
bpy.context.view_layer.update()
S = Matrix.Translation((WM, 0, 0)) @ Matrix.Scale(-1, 4, (1, 0, 0))
done = set()
for o in list(bpy.data.objects):
    if o.type != "MESH": 
        if o.type == "EMPTY": o.matrix_world = S @ o.matrix_world
        continue
    if o.data.users > 1: o.data = o.data.copy()
    o.data.transform(S @ o.matrix_world); o.matrix_world = Matrix.Identity(4); o.data.flip_normals(); o.data.update()
bpy.context.view_layer.update()
for k, p in PARTS.items():
    if p["dir"] is not None: p["dir"] = Vector((-p["dir"].x, p["dir"].y, p["dir"].z))
mx = lambda x: WM - x
C = CFG
C["dir"] = D
C["sun"] = (C["sun"][0], C["sun"][1], -C["sun"][2]); C["hdr_rot"] = (C["hdr_rot"] + 180) % 360
C["portals"] = [(mx(cx), cy, s, -rz) for (cx, cy, s, rz) in C["portals"]]
C["fills"] = [(mx(x), y, e) for (x, y, e) in C["fills"]]
C["cams"] = [(n, (mx(p[0]), p[1], p[2]), (mx(t[0]), t[1]), l, sh) for (n, p, t, l, sh) in C["cams"]]
x0, x1, y0, y1 = C["walk_box"]; C["walk_box"] = (mx(x1), mx(x0), y0, y1)
C["entry"] = (mx(C["entry"][0]), C["entry"][1])
C["rooms"] = {k: (mx(b), mx(a), c, d) for k, (a, b, c, d) in C["rooms"].items()}
exec(open("/home/user/u/lib_tail.py").read())
finish(C)
