import bpy, bmesh, math, sys, os, json, random
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree

ARGS = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]) if "--" in sys.argv else {}
PH = "/home/user/ph"; TEX = PH + "/tex"
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
CH = 2.95; DH = 2.40; GZ = CH - 0.16
ISSUES = []
PARTS = {}          # part name -> {"objs": [...], "kind": shell|built|floor|hung|pendant|soft, "dir": Vector}

def reg(name, objs, kind, d=None):
    p = PARTS.setdefault(name, {"objs": [], "kind": kind, "dir": d})
    p["objs"] += objs if isinstance(objs, list) else [objs]
    for o in (objs if isinstance(objs, list) else [objs]): o["part"] = name; o["kind"] = kind
    return objs

# ---------------------------------------------------------------- materials
def _img(path, noncolor=False):
    im = bpy.data.images.load(path, check_existing=True)
    if noncolor: im.colorspace_settings.name = "Non-Color"
    return im

def _tinted(tex, tint):
    import numpy as np
    key = f"{tex}_t{int(tint[0]*100)}_{int(tint[1]*100)}_{int(tint[2]*100)}"; path = f"/home/user/v2/tint/{key}.jpg"
    os.makedirs("/home/user/v2/tint", exist_ok=True)
    if not os.path.exists(path):
        src = _img(f"{TEX}/{tex}_Diffuse.jpg"); w, h = src.size
        px = np.empty(w * h * 4, np.float32); src.pixels.foreach_get(px); px = px.reshape(-1, 4); px[:, :3] *= np.array(tint, np.float32)
        im = bpy.data.images.new(key, w, h); im.pixels.foreach_set(px.ravel())
        im.filepath_raw = path; im.file_format = "JPEG"; im.save()
    return _img(path)

def mat(name, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, tex=None, tile=1.0, tint=None, trans=0.0, alpha=1.0,
        emit=0.0, sheen=0.0, coat=0.0, bump=0.0, nstr=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if sheen: b.inputs["Sheen Weight"].default_value = sheen
    if coat: b.inputs["Coat Weight"].default_value = coat
    if alpha < 1: b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1); b.inputs["Emission Strength"].default_value = emit
    uv = None
    if tex:
        tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1 / tile, 1 / tile, 1 / tile); nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); uv = mp.outputs["Vector"]
        d = nt.nodes.new("ShaderNodeTexImage"); d.image = _tinted(tex, tint) if tint else _img(f"{TEX}/{tex}_Diffuse.jpg")
        nt.links.new(uv, d.inputs["Vector"]); nt.links.new(d.outputs["Color"], b.inputs["Base Color"])   # tint baked into the file so it survives glTF export
        if os.path.exists(f"{TEX}/{tex}_Rough.jpg"):
            r = nt.nodes.new("ShaderNodeTexImage"); r.image = _img(f"{TEX}/{tex}_Rough.jpg", True)
            nt.links.new(uv, r.inputs["Vector"]); nt.links.new(r.outputs["Color"], b.inputs["Roughness"])
        if os.path.exists(f"{TEX}/{tex}_nor_gl.jpg"):
            n = nt.nodes.new("ShaderNodeTexImage"); n.image = _img(f"{TEX}/{tex}_nor_gl.jpg", True)
            nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nstr
            nt.links.new(uv, n.inputs["Vector"]); nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    elif bump:
        no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 900.0; no.inputs["Detail"].default_value = 4
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.002
        nt.links.new(no.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

M = {
 "floor": mat("marble_floor", tex="marble_01", tile=1.2, tint=(1.0, 0.97, 0.92), nstr=0.3),
 "bathfloor": mat("bath_floor", tex="marble_01", tile=0.9, tint=(0.80, 0.79, 0.77), nstr=0.3),
 "bathwall": mat("bath_wall", tex="long_white_tiles", tile=1.0, tint=(0.97, 0.95, 0.92), nstr=0.5),
 "wall": mat("paint_warm_white", (0.84, 0.82, 0.78), 0.92, bump=0.05),
 "ceil": mat("ceiling_white", (0.9, 0.9, 0.89), 0.95),
 "oak": mat("oak_veneer", tex="grey_oak_veneer_01", tile=1.0, tint=(0.70, 0.60, 0.48), nstr=0.4),
 "oakdark": mat("oak_dark", tex="grey_oak_veneer_01", tile=1.0, tint=(0.42, 0.33, 0.25), nstr=0.4),
 "marble": mat("quartz_top", (0.90, 0.88, 0.84), 0.22, bump=0.08, coat=0.3),
 "trav": mat("travertine", (0.80, 0.72, 0.60), 0.45, bump=0.25),
 "bronze": mat("champagne_bronze", (0.62, 0.48, 0.32), 0.32, 1.0),
 "black": mat("satin_black", (0.03, 0.03, 0.03), 0.45),
 "blackglass": mat("black_glass", (0.01, 0.01, 0.012), 0.06, coat=1.0),
 "steel": mat("brushed_steel", (0.75, 0.75, 0.74), 0.3, 1.0),
 "lacquer": mat("lacquer_greige", (0.70, 0.66, 0.60), 0.35),
 "glass": mat("glazing", (0.92, 0.96, 0.97), 0.02, trans=1.0),
 "mirror": mat("mirror", (0.95, 0.95, 0.95), 0.02, 1.0),
 "ceramic": mat("ceramic_white", (0.93, 0.93, 0.92), 0.12, coat=0.6),
 "sofa": mat("boucle_oat", (0.66, 0.60, 0.52), 0.95, sheen=0.5, bump=0.35),
 "bedfab": mat("linen_taupe", (0.55, 0.49, 0.43), 0.9, sheen=0.4, bump=0.25),
 "duvet": mat("cotton_white", (0.88, 0.87, 0.84), 0.85, sheen=0.3, bump=0.12),
 "throw": mat("wool_rust", (0.40, 0.17, 0.08), 0.9, sheen=0.5, bump=0.3),
 "rug": mat("wool_rug", (0.72, 0.66, 0.57), 0.95, sheen=0.3, bump=0.4),
 "sheer": mat("sheer", (0.95, 0.94, 0.91), 0.6, trans=0.6, alpha=0.75),
 "led": mat("led", (1.0, 0.9, 0.78), 0.5, emit=6.0),
 "tvscreen": mat("tv", (0.005, 0.005, 0.006), 0.08, coat=1.0),
 "frame": mat("frame_bronze_dark", (0.20, 0.16, 0.12), 0.35, 1.0),
 "balfloor": mat("balcony_porcelain", (0.62, 0.60, 0.56), 0.7, bump=0.15),
}

# ---------------------------------------------------------------- geometry helpers
def _finish(o, m, bev=0.0, seg=3, ss=0):
    me = o.data
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    uvl = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:                          # box projection in world metres
        n = f.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for l in f.loops:
            c = o.matrix_world @ l.vert.co
            l[uvl].uv = (c.y, c.z) if ax == 0 else ((c.x, c.z) if ax == 1 else (c.x, c.y))
    bm.to_mesh(me); bm.free()
    me.materials.append(m)
    if bev:
        b = o.modifiers.new("bevel", "BEVEL"); b.width = bev; b.segments = seg; b.limit_method = "ANGLE"; b.harden_normals = True
        for p in me.polygons: p.use_smooth = True
    if ss:
        s = o.modifiers.new("subd", "SUBSURF"); s.levels = ss; s.render_levels = ss
        for p in me.polygons: p.use_smooth = True
    return o

def slab(name, x0, x1, y0, y1, z0, z1, m, bev=0.0, seg=3, ss=0, part=None, kind="shell", d=None):
    me = bpy.data.meshes.new(name)
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    me.from_pydata(v, [], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    _finish(o, m, bev, seg, ss)
    reg(part or name, o, kind, d); return o

def lathe(name, prof, loc, m, segs=64, part=None, kind="floor", d=None, smooth=True):
    me = bpy.data.meshes.new(name); verts = []; faces = []; n = len(prof)
    for s in range(segs):
        a = s / segs * math.tau
        for (r, z) in prof: verts.append((r * math.cos(a), r * math.sin(a), z))
    for s in range(segs):
        for i in range(n - 1):
            a0 = s * n + i; b0 = ((s + 1) % segs) * n + i
            faces.append((a0, b0, b0 + 1, a0 + 1))
    me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free()
    _finish(o, m)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    reg(part or name, o, kind, d); return o

def pillow_mesh(name, w, dpt, h, m, n=28, pinch=0.10):
    """Sewn cushion: two bulged panels meeting at a seam, slight corner pinch. Lies in XY, thickness in Z."""
    me = bpy.data.meshes.new(name); verts = []; faces = []
    for side in (1, -1):
        for j in range(n + 1):
            for i in range(n + 1):
                u = -1 + 2 * i / n; v = -1 + 2 * j / n
                t = (1 - u ** 6) * (1 - v ** 6)
                k = 1 - pinch * (abs(u * v)) ** 2
                verts.append((u * w / 2 * k, v * dpt / 2 * k, side * h / 2 * t ** 0.55))
    for s in range(2):
        off = s * (n + 1) ** 2
        for j in range(n):
            for i in range(n):
                a = off + j * (n + 1) + i; q = (a, a + 1, a + n + 2, a + n + 1)
                faces.append(q if s == 0 else q[::-1])
    me.from_pydata(verts, [], faces); me.update()
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    _finish(o, m)
    for p in me.polygons: p.use_smooth = True
    return o

def wrap1(t, a, r):
    """1-D drape: flat to |a|, quarter-round of radius r, then straight down. Returns (pos, dz)."""
    s = 1 if t >= 0 else -1; u = abs(t)
    if u <= a: return t, 0.0
    if u <= a + r * math.pi / 2:
        ang = (u - a) / r; return s * (a + r * math.sin(ang)), -(r - r * math.cos(ang))
    return s * (a + r), -(r + (u - a - r * math.pi / 2))

def duvet(name, cx, cy, ztop, L, W, drop_side, drop_foot, m, foot_sign=-1, r=0.06, th=0.035, part=None, wr=0.004):
    # ztop/W/r describe the MID-surface of the sheet; thickness is centred on it
    """Draped sheet over a mattress top. L along x (foot at foot_sign side), W along y."""
    nx, ny = 70, 60
    a_y = W / 2 - r; ty_max = a_y + r * math.pi / 2 + (drop_side - r)
    a_x = L / 2 - r; tx_foot = (a_x + r * math.pi / 2 + (drop_foot - r)) if drop_foot > 0 else L / 2
    verts = []; faces = []
    for j in range(ny + 1):
        ty = -ty_max + 2 * ty_max * j / ny
        for i in range(nx + 1):
            # head end stays flat (tucked under pillows), foot end drapes
            tx = -L / 2 + (L / 2 + tx_foot) * i / nx
            py, dzy = wrap1(ty, a_y, r)
            px, dzx = wrap1(tx, a_x, r) if (tx > 0 and drop_foot > 0) else (tx, 0.0)
            wrinkle = wr * math.sin(ty * 23 + tx * 7) * (1 if (dzy < 0 or dzx < 0) else 0.3)
            verts.append((cx + foot_sign * px, cy + py + (wrinkle if dzy < -0.02 else 0), ztop + min(dzx, dzy) + (wrinkle if dzy >= -0.02 else 0)))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; faces.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    sol = o.modifiers.new("thick", "SOLIDIFY"); sol.thickness = th; sol.offset = 0.0
    _finish(o, m, ss=1)
    reg(part or name, o, "drape"); return o

def curtain(name, x0, x1, y, z0, z1, m, fold=0.11, amp=0.035):
    nx = max(8, int((x1 - x0) / fold * 8)); nz = 4; verts = []; faces = []
    for k in range(nz + 1):
        z = z0 + (z1 - z0) * k / nz
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; verts.append((x, y + amp * math.sin((x - x0) / fold * math.tau), z))
    for k in range(nz):
        for i in range(nx):
            a = k * (nx + 1) + i; faces.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    s = o.modifiers.new("thick", "SOLIDIFY"); s.thickness = 0.004
    _finish(o, m); [setattr(p, "use_smooth", True) for p in me.polygons]
    reg(name, o, "pendant", Vector((0, 0, 1))); return o

def tube(name, pts, r, m, part=None, kind="floor", d=None):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target="MESH"); o.select_set(False)
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    reg(part or name, o, kind, d); return o

# ---------------------------------------------------------------- Poly Haven assets
def asset(aid, name, kind="floor", d=None):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f"{PH}/{aid}/{aid}.gltf")
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(name, None); sc.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    ms = [o for o in new if o.type == "MESH"]
    mn, mx = bbox(ms); off = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
    for o in new:
        if o.parent is root: o.location -= off
    reg(name, ms, kind, d); return root

def put(root, x, y, z, rot=0.0, s=1.0, tilt=(0.0, 0.0)):
    root.location = (x, y, z); root.rotation_euler = (math.radians(tilt[0]), math.radians(tilt[1]), math.radians(rot)); root.scale = (s, s, s)
    bpy.context.view_layer.update(); return root

def bbox(objs):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for o in objs:
        oe = o.evaluated_get(dg); pts += [o.matrix_world @ Vector(c) for c in oe.bound_box]
    return Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)])

def tris(objs):
    dg = bpy.context.evaluated_depsgraph_get(); V = []; F = []
    for o in objs:
        oe = o.evaluated_get(dg); me = oe.to_mesh(); me.calc_loop_triangles(); mw = o.matrix_world; b = len(V)
        V += [mw @ v.co for v in me.vertices]; F += [tuple(b + i for i in t.vertices) for t in me.loop_triangles]
        oe.to_mesh_clear()
    return V, F

def bvh(objs):
    V, F = tris(objs); return BVHTree.FromPolygons(V, F, epsilon=0.0)

def settle(root, objs, obstacles, d=(0, 0, -1), maxd=0.6, gap=0.003):
    """Move along d until first contact with obstacles, then back off by gap. Returns travel or None if no contact."""
    d = Vector(d).normalized(); base = root.location.copy(); ob = bvh(obstacles)
    def hit(t):
        root.location = base + d * t; bpy.context.view_layer.update(); return len(bvh(objs).overlap(ob)) > 0
    if hit(0.0): root.location = base; ISSUES.append(f"settle start-contact: {root.name}"); return None
    if not hit(maxd): root.location = base; return None
    lo, hi = 0.0, maxd
    for _ in range(16):
        mid = (lo + hi) / 2
        if hit(mid): hi = mid
        else: lo = mid
    root.location = base + d * max(lo - gap, 0.0); bpy.context.view_layer.update(); return lo


# ---------------------------------------------------------------- grouping: build a piece at the origin, then move/turn it as one
def snap(): return (set(bpy.data.objects), set(PARTS.keys()))
def place(s, x, y, rot=0.0, z=0.0):
    objs0, parts0 = s; bpy.context.view_layer.update()
    R = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rot), 4, "Z")
    for o in [o for o in bpy.data.objects if o not in objs0 and o.parent is None]: o.matrix_world = R @ o.matrix_world
    for k in PARTS:
        if k not in parts0 and PARTS[k]["dir"] is not None: PARTS[k]["dir"] = (R.to_3x3() @ PARTS[k]["dir"]).normalized()
    bpy.context.view_layer.update()

def make_bed(T, W=1.80, L=2.00, stands=True):
    """Canonical: headboard wall at x=0 (wall on +x side), bed runs to -x, centred on y=0."""
    hw = W / 2
    slab(f"BED{T}_plinth", -L - 0.10, -0.12, -hw + 0.05, hw - 0.05, 0.001, 0.079, M["oakdark"], part=f"BED{T}", kind="floor")
    slab(f"BED{T}_base", -L - 0.18, -0.10, -hw - 0.05, hw + 0.05, 0.08, 0.34, M["bedfab"], bev=0.03, seg=4, part=f"BED{T}", kind="floor")
    n = 6; cw = (W + 0.18) / n
    for i in range(n):
        y0 = -hw - 0.09 + i * cw
        slab(f"BED{T}_head{i}", -0.10, -0.002, y0 + 0.001, y0 + cw - 0.001, 0.001, 1.30, M["bedfab"], bev=0.04, seg=5, ss=1, part=f"BED{T}", kind="floor")
    slab(f"BED{T}_mattress", -L - 0.12, -0.14, -hw, hw, 0.342, 0.58, M["duvet"], bev=0.05, seg=4, part=f"BED{T}", kind="floor")
    DZ = 0.58 + 0.0175 + 0.006
    x0, x1 = -L - 0.145, -0.55
    duvet(f"BED{T}_duvet", (x0 + x1) / 2, 0.0, DZ, x1 - x0, 2 * (hw + 0.03), DZ - 0.343, DZ - 0.343, M["duvet"], foot_sign=-1, r=0.06, part=f"BED{T}_duvet")
    parts = PARTS[f"BED{T}"]["objs"] + PARTS[f"BED{T}_duvet"]["objs"]
    TZ = (DZ - 0.06) + 0.087
    duvet(f"BED{T}_throw", x0 + 0.40, 0.0, TZ, 0.55, 2 * (hw - 0.0265 + 0.087), TZ - 0.37, 0.0, M["throw"], foot_sign=-1, r=0.087, th=0.012, part=f"BED{T}_throw", wr=0.0)
    for i, dy in enumerate((-hw / 2, hw / 2)):
        p = pillow_mesh(f"BED{T}_pillow{i}", 0.72 * W / 1.8, 0.52, 0.17, M["duvet"]); p.rotation_euler = (math.radians(110), 0, math.radians(90))
        p.location = (-0.40, dy, 0.95); bpy.context.view_layer.update()
        settle(p, [p], parts, d=(1, 0, 0), maxd=0.4); settle(p, [p], parts, d=(0, 0, -1), maxd=0.4)
        reg(f"BED{T}_pillows", p, "soft"); parts.append(p)
    tp = asset("throw_pillows_01", f"PILLOWS_bed{T}", "soft"); put(tp, -0.75, 0, 0.95, rot=-90)
    settle(tp, PARTS[tp.name]["objs"], parts, d=(0, 0, -1), maxd=0.5)
    settle(tp, PARTS[tp.name]["objs"], parts, d=(1, 0, 0), maxd=0.4)
    settle(tp, PARTS[tp.name]["objs"], parts, d=(0, 0, -1), maxd=0.2)
    for s, nm in (((-1, "s"), (1, "n")) if stands else ()):
        y = s * (hw + 0.34)
        slab(f"NIGHT{T}_{nm}", -0.48, -0.002, y - 0.22, y + 0.22, 0.30, 0.50, M["oak"], bev=0.003, part=f"NIGHT{T}_{nm}", kind="hung", d=Vector((1, 0, 0)))
        put(asset("ceramic_vase_03", f"VASE_night{T}_{nm}"), -0.18, y + s * 0.10, 0.501)
        pa = asset("modern_ceiling_lamp_01", f"PENDANT_bed{T}_{nm}", "pendant", Vector((0, 0, 1)))
        put(pa, -0.30, y - s * 0.05, 0.0, s=0.8); pa.location.z = CH - 0.001 - bbox(PARTS[pa.name]["objs"])[1].z

def make_sofa(T, L=2.6):
    """Canonical: back against a wall at x=0 (wall on -x side), faces +x, centred on y=0."""
    SY0, SY1 = -L / 2, L / 2
    slab(f"SOFA{T}_plinth", 0.10, 0.90, SY0 + 0.05, SY1 - 0.05, 0.001, 0.079, M["oakdark"], part=f"SOFA{T}", kind="floor")
    slab(f"SOFA{T}_base", 0.03, 0.98, SY0, SY1, 0.08, 0.30, M["sofa"], bev=0.03, seg=4, part=f"SOFA{T}", kind="floor")
    slab(f"SOFA{T}_arm_s", 0.03, 0.98, SY0, SY0 + 0.22, 0.302, 0.62, M["sofa"], bev=0.06, seg=5, part=f"SOFA{T}", kind="floor")
    slab(f"SOFA{T}_arm_n", 0.03, 0.98, SY1 - 0.22, SY1, 0.302, 0.62, M["sofa"], bev=0.06, seg=5, part=f"SOFA{T}", kind="floor")
    slab(f"SOFA{T}_back", 0.03, 0.24, SY0 + 0.222, SY1 - 0.222, 0.302, 0.78, M["sofa"], bev=0.05, seg=5, part=f"SOFA{T}", kind="floor")
    nseat = 3 if L >= 2.75 else 2; a0 = SY0 + 0.226; a1 = SY1 - 0.226; w = (a1 - a0) / nseat
    seats = [(a0 + i * w + (0.002 if i else 0), a0 + (i + 1) * w - (0.002 if i < nseat - 1 else 0)) for i in range(nseat)]
    for i, (a, b) in enumerate(seats):
        slab(f"SOFA{T}_seat{i}", 0.245, 0.975, a, b, 0.302, 0.45, M["sofa"], bev=0.05, seg=4, ss=1, part=f"SOFA{T}", kind="floor")
    sp = list(PARTS[f"SOFA{T}"]["objs"])
    for i, (a, b) in enumerate(seats):
        c = pillow_mesh(f"SOFA{T}_backcush{i}", b - a - 0.01, 0.40, 0.17, M["sofa"], pinch=0.05)
        c.rotation_euler = (math.radians(78), 0, math.radians(90)); c.location = (0.40, (a + b) / 2, 0.70)
        bpy.context.view_layer.update()
        settle(c, [c], sp, d=(-1, 0, 0), maxd=0.3); settle(c, [c], sp, d=(0, 0, -1), maxd=0.3)
        reg(f"SOFA{T}", c, "floor"); sp.append(c)
    for i, yc in enumerate((SY0 + 0.80, SY1 - 0.80)):
        tp = asset("throw_pillows_01", f"PILLOWS_sofa{T}{i}", "soft"); put(tp, 0.78, yc, 1.00, rot=90, s=0.95)
        o = PARTS[tp.name]["objs"]
        settle(tp, o, sp, d=(0, 0, -1), maxd=0.9); settle(tp, o, sp, d=(-1, 0, 0), maxd=0.4); settle(tp, o, sp, d=(0, 0, -1), maxd=0.2)

def make_wc(T):
    """Canonical: wall-hung WC, wall at y=0 (wall on -y side), bowl towards +y."""
    slab(f"WC{T}", -0.18, 0.18, 0.0, 0.53, 0.40, 0.75, M["ceramic"], bev=0.04, seg=6, part=f"WC{T}", kind="hung", d=Vector((0, -1, 0)))
    slab(f"WC{T}_seat", -0.135, 0.135, 0.09, 0.485, 0.751, 0.77, M["ceramic"], bev=0.008, seg=3, part=f"WC{T}_seat", kind="floor")

def make_vanity(T, w=1.2, nb=1, mirror=True):
    """Canonical: floating vanity, wall at y=0 (wall on -y side)."""
    slab(f"VAN{T}", -w / 2, w / 2, 0.0, 0.49, 0.45, 0.85, M["oak"], bev=0.002, part=f"VAN{T}", kind="hung", d=Vector((0, -1, 0)))
    xs = [0.0] if nb == 1 else [-w / 4, w / 4]
    for i, x in enumerate(xs):
        lathe(f"VAN{T}_basin{i}", [(0, 0.0), (0.16, 0.0), (0.20, 0.03), (0.21, 0.13), (0.20, 0.135), (0.185, 0.03), (0.0, 0.025)], (x, 0.26, 0.851), M["ceramic"], 96)
        tube(f"VAN{T}_tap{i}", [(x, 0.0, 1.10), (x, 0.14, 1.10), (x, 0.16, 1.08)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
    if mirror: slab(f"MIRROR{T}", -w / 2 + 0.1, w / 2 - 0.1, 0.0, 0.006, 1.25, 2.05, M["mirror"], part=f"MIRROR{T}", kind="hung", d=Vector((0, -1, 0)))

def sheer_y(name, x, ya, yb):
    """Sheer curtain hanging along y at x (built along x, turned 90 degrees)."""
    s = snap(); curtain(name, ya, yb, 0.0, 0.012, GZ - 0.002, M["sheer"])
    objs0 = s[0]; o = [o for o in bpy.data.objects if o not in objs0][0]
    o.matrix_world = Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, "Z") @ Matrix.Scale(1, 4)
    bpy.context.view_layer.update(); return o

def clad(T, x0, x1, y0, y1, gaps=(), zb=0.006):
    """8 mm bath tiles on the four inside faces of a room box; gaps = [(side, a, b)] door openings (tiles above DH)."""
    t = 0.008
    def run(side, a, b, mk):
        cuts = sorted([(g[1], g[2]) for g in gaps if g[0] == side]); p = a; i = 0
        for (c, d) in cuts:
            if c > p: mk(f"{side}{i}", p, c, zb, CH); i += 1
            mk(f"{side}{i}", c, d, DH, CH); i += 1; p = d
        if b > p: mk(f"{side}{i}", p, b, zb, CH)
    run("s", x0, x1, lambda k, a, b, z0, z1: slab(f"TILE_{T}_{k}", a, b, y0, y0 + t, z0, z1, M["bathwall"], part=f"TILES{T}"))
    run("n", x0 + t, x1 - t, lambda k, a, b, z0, z1: slab(f"TILE_{T}_{k}", a, b, y1 - t, y1, z0, z1, M["bathwall"], part=f"TILES{T}"))
    run("w", y0 + t, y1 - t, lambda k, a, b, z0, z1: slab(f"TILE_{T}_{k}", x0, x0 + t, a, b, z0, z1, M["bathwall"], part=f"TILES{T}"))
    run("e", y0 + t, y1 - t, lambda k, a, b, z0, z1: slab(f"TILE_{T}_{k}", x1 - t, x1, a, b, z0, z1, M["bathwall"], part=f"TILES{T}"))

def glaze_x(nm, y, x0, x1, n, open_bays=()):
    """Floor-to-ceiling glazing along x at wall line y, room on the -y side."""
    slab(f"GLZ_sill_{nm}", x0, x1, y - 0.10, y + 0.06, 0.0, 0.05, M["frame"], part="GLAZING")
    slab(f"GLZ_head_{nm}", x0, x1, y - 0.10, y + 0.06, GZ - 0.06, GZ, M["frame"], part="GLAZING")
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for i, xm in enumerate(xs):
        a, b = (xm, xm + 0.035) if i == 0 else ((xm - 0.035, xm) if i == n else (xm - 0.0175, xm + 0.0175))
        slab(f"GLZ_mull_{nm}{i}", a, b, y - 0.10, y + 0.06, 0.05, GZ - 0.06, M["frame"], part="GLAZING")
    for i in range(n):
        if i in open_bays: continue
        a = xs[i] + (0.035 if i == 0 else 0.0175); b = xs[i + 1] - (0.035 if i + 1 == n else 0.0175)
        slab(f"GLZ_glass_{nm}{i}", a, b, y - 0.024, y - 0.012, 0.05, GZ - 0.06, M["glass"], part="GLAZING")

def glaze_y(nm, x, y0, y1, n, open_bays=()):
    """Floor-to-ceiling glazing along y at wall line x, room on the -x side."""
    slab(f"GLZ_sill_{nm}", x - 0.10, x + 0.06, y0, y1, 0.0, 0.05, M["frame"], part="GLAZING")
    slab(f"GLZ_head_{nm}", x - 0.10, x + 0.06, y0, y1, GZ - 0.06, GZ, M["frame"], part="GLAZING")
    ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
    for i, ym in enumerate(ys):
        a, b = (ym, ym + 0.035) if i == 0 else ((ym - 0.035, ym) if i == n else (ym - 0.0175, ym + 0.0175))
        slab(f"GLZ_mull_{nm}{i}", x - 0.10, x + 0.06, a, b, 0.05, GZ - 0.06, M["frame"], part="GLAZING")
    for i in range(n):
        if i in open_bays: continue
        a = ys[i] + (0.035 if i == 0 else 0.0175); b = ys[i + 1] - (0.035 if i + 1 == n else 0.0175)
        slab(f"GLZ_glass_{nm}{i}", x - 0.024, x - 0.012, a, b, 0.05, GZ - 0.06, M["glass"], part="GLAZING")

def downlight(i, x, y, z=None):
    lathe(f"DL_{i}", [(0, -0.004), (0.04, -0.004), (0.04, -0.001), (0, -0.001)], (x, y, CH if z is None else z), M["led"], 32, kind="pendant", d=Vector((0, 0, 1)), smooth=False)
