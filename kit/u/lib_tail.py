# Shared finishing: world light, portals, fills, cameras, QA gates, walk map + reachability. Needs CFG dict from the unit file.
# =============================================================== QA GATES
def gates():
    rep = {"clash": [], "floating": [], "coplanar": [], "parts": len(PARTS), "issues": ISSUES}
    dg = bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
    names = list(PARTS.keys()); BB = {}; TR = {}
    for n in names: BB[n] = bbox(PARTS[n]["objs"])
    def bvh_of(n):
        if n not in TR: TR[n] = bvh(PARTS[n]["objs"])
        return TR[n]
    # 1) clash: every pair of parts except shell-vs-shell / built-vs-shell joints (back-to-back by construction, verified by gate 3)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            ka, kb = PARTS[a]["kind"], PARTS[b]["kind"]
            if ka in ("shell", "built") and kb in ("shell", "built"): continue
            (amn, amx), (bmn, bmx) = BB[a], BB[b]
            if any(amx[k] < bmn[k] - 1e-4 or bmx[k] < amn[k] - 1e-4 for k in range(3)): continue
            ov = bvh_of(a).overlap(bvh_of(b))
            if ov: rep["clash"].append([a, b, len(ov)])
    # 2) contact: floor/soft parts must rest on something within 4 mm; hung within 12 mm of their wall; pendants touch the ceiling
    for n in names:
        p = PARTS[n]; k = p["kind"]
        if k in ("shell", "built"): continue
        V, F = tris(p["objs"]); own = set(p["objs"])
        if k in ("floor", "soft", "drape"):
            d = Vector((0, 0, -1)); key = lambda v: v.z
        else:
            d = p["dir"]; key = lambda v, d=d: -v.dot(d)
        if k == "drape": sample = V[::7]
        else: V.sort(key=key); sample = V[:40]
        best = 9.0
        for v in sample:
            o = v - d * 0.0005; travelled = 0.0
            for _ in range(4):
                hit, loc, nor, idx, ob, mtx = sc.ray_cast(dg, o, d, distance=0.05)
                if not hit: break
                if ob in own or (ob.parent and ob.parent.name == n):
                    o = loc + d * 0.0005; continue
                best = min(best, (loc - v).length); break
        lim = 0.004 if k in ("floor", "soft", "pendant", "drape") else 0.012
        if best > lim: rep["floating"].append([n, round(best, 4) if best < 9 else "no support"])
    # 3) coplanar same-facing faces from different objects (the z-fighting cause), all meshes (numpy version of the same rule)
    import numpy as np
    N, C, DD, MN, MX, PI, OI, onames = [], [], [], [], [], [], [], []
    for pi_, n in enumerate(names):
        for o in PARTS[n]["objs"]:
            if o.hide_render: continue
            oe = o.evaluated_get(dg); me = oe.to_mesh()
            if me is None: continue
            P_ = len(me.polygons)
            if P_:
                mw = np.array(o.matrix_world); Rm = mw[:3, :3]; Tv = mw[:3, 3]; nm3 = np.linalg.inv(Rm).T
                Vv = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", Vv); Vv = Vv.reshape(-1, 3).astype(np.float64) @ Rm.T + Tv
                nr = np.empty(P_ * 3, np.float32); me.polygons.foreach_get("normal", nr)
                ce = np.empty(P_ * 3, np.float32); me.polygons.foreach_get("center", ce)
                ar = np.empty(P_, np.float32); me.polygons.foreach_get("area", ar)
                ls = np.empty(P_, np.int32); me.polygons.foreach_get("loop_start", ls)
                lv = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", lv)
                nn = nr.reshape(-1, 3).astype(np.float64) @ nm3.T; nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12)
                cc = ce.reshape(-1, 3).astype(np.float64) @ Rm.T + Tv
                LP = Vv[lv]; order = np.argsort(ls); keep = ar >= 1e-5
                mn = np.minimum.reduceat(LP, ls[order], axis=0); mx = np.maximum.reduceat(LP, ls[order], axis=0)
                inv = np.empty_like(order); inv[order] = np.arange(P_); mn = mn[inv]; mx = mx[inv]
                oi = len(onames); onames.append(o.name)
                N.append(nn[keep]); C.append(cc[keep]); DD.append((nn * cc).sum(1)[keep]); MN.append(mn[keep]); MX.append(mx[keep])
                PI.append(np.full(keep.sum(), pi_)); OI.append(np.full(keep.sum(), oi))
            oe.to_mesh_clear()
    N = np.concatenate(N); C = np.concatenate(C); DD = np.concatenate(DD); MN = np.concatenate(MN); MX = np.concatenate(MX); PI = np.concatenate(PI); OI = np.concatenate(OI)
    K = np.column_stack([np.round(N, 2) * 100, np.round(DD / 0.002)]).astype(np.int64)
    buckets = {}
    for i, k in enumerate(map(tuple, K)): buckets.setdefault(k, []).append(i)
    buckets = {k: np.array(v) for k, v in buckets.items()}; seen = set()
    for key, Lb in buckets.items():
        cand = np.concatenate([Lb] + [buckets[k2] for dk in (-1, 1) if (k2 := key[:3] + (key[3] + dk,)) in buckets])
        for s0 in range(0, len(Lb), 256):
            A = Lb[s0:s0 + 256][:, None]; B = cand[None, :]
            m = (OI[A] != OI[B]) & (PI[A] != PI[B]) & ((N[A] * N[B]).sum(-1) >= 0.999)
            m &= np.abs((N[A] * C[B]).sum(-1) - DD[A]) <= 0.0015
            m &= np.abs((N[B] * C[A]).sum(-1) - DD[B]) <= 0.0015
            if not m.any(): continue
            ia_, ib_ = np.nonzero(m); ia_ = A[ia_, 0]; ib_ = B[0, ib_]
            ov = np.minimum(MX[ia_], MX[ib_]) - np.maximum(MN[ia_], MN[ib_]); ax_ = np.argmax(np.abs(N[ia_]), axis=1)
            ov[np.arange(len(ax_)), ax_] = 1.0
            ok = (ov > 0.001).all(1)
            for ia, ib in zip(ia_[ok], ib_[ok]):
                if True:
                    pr = tuple(sorted((onames[OI[ia]], onames[OI[ib]])))
                    if pr not in seen: seen.add(pr); rep["coplanar"].append(list(pr) + [[round(float(v), 3) for v in C[ia]], [round(float(v), 3) for v in C[ib]], [round(float(v), 2) for v in N[ia]], round(float(np.linalg.norm(C[ia] - C[ib])), 4)])
    return rep


def finish(CFG):
    w = bpy.data.worlds.new("World"); sc.world = w; w.use_nodes = True; nt = w.node_tree
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{TEX}/{CFG.get('hdr', 'hotel_rooftop_balcony_2k.hdr')}")
    mp = nt.nodes.new("ShaderNodeMapping"); tc = nt.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(CFG.get("hdr_rot", 200)))
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"]); nt.nodes["Background"].inputs["Strength"].default_value = 1.0
    sd = bpy.data.lights.new("LGT_sun", "SUN"); sd.energy = 3.5; sd.angle = math.radians(0.8); sd.color = (1.0, 0.95, 0.88)
    so = bpy.data.objects.new("LGT_sun", sd); sc.collection.objects.link(so); so.rotation_euler = tuple(math.radians(v) for v in CFG.get("sun", (-48, 0, 25)))
    for i, (cx, cy, sx, rotz) in enumerate(CFG["portals"]):       # Cycles light portals in the glazing (render only)
        pd = bpy.data.lights.new(f"PORTAL_{i}", "AREA"); pd.shape = "RECTANGLE"; pd.size = sx; pd.size_y = GZ; pd.cycles.is_portal = True
        po = bpy.data.objects.new(f"PORTAL_{i}", pd); sc.collection.objects.link(po)
        po.location = (cx, cy, GZ / 2); po.rotation_euler = (math.radians(-90), 0, math.radians(rotz))
    for i, (x, y, e) in enumerate(CFG["fills"]):
        fd = bpy.data.lights.new(f"FILL_{i}", "AREA"); fd.size = 0.8; fd.energy = e; fd.color = (1.0, 0.9, 0.78)
        fo = bpy.data.objects.new(f"FILL_{i}", fd); sc.collection.objects.link(fo); fo.location = (x, y, CH - 0.02)
    def cam(name, p, t, lens=16, shift=0.0):
        cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_start = 0.1; cd.clip_end = 100; cd.shift_y = shift
        o = bpy.data.objects.new(name, cd); sc.collection.objects.link(o); o.location = p
        dx, dy = t[0] - p[0], t[1] - p[1]; o.rotation_euler = (math.radians(90), 0, math.atan2(dy, dx) - math.pi / 2)
        return o
    for c in CFG["cams"]: cam(*c)
    sc.camera = bpy.data.objects[CFG["cams"][0][0]]
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 96; sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 8; sc.cycles.sample_clamp_indirect = 8.0
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = 0.6
    sc.render.resolution_x = 1600; sc.render.resolution_y = 900; sc.unit_settings.system = "METRIC"
    json.dump({k: (list(v["dir"]) if v["dir"] is not None else None) for k, v in PARTS.items()}, open(CFG["dir"] + "/dirs.json", "w"))
    json.dump({k: v for k, v in CFG.items() if k != "dir"}, open(CFG["dir"] + "/cfg.json", "w"))
    if ARGS.get("gates", "1") == "1":
        R = gates(); print("GATES", json.dumps(R)); json.dump(R, open(CFG["dir"] + "/gates.json", "w"), indent=1)
    if ARGS.get("walkmap", "1") == "1":
        RE = walkmap(CFG); print("REACH", json.dumps(RE))
        unreached = [k for k, v in RE.items() if v < 20]
        print("REACH_GATE", "PASS" if not unreached else "FAIL " + ",".join(unreached))
    bpy.ops.wm.save_as_mainfile(filepath=CFG["dir"] + "/scene.blend"); print("SAVED")

def walkmap(CFG, step=0.05, rad=0.22):
    dg = bpy.context.evaluated_depsgraph_get()
    floors = [o for n in PARTS for o in PARTS[n]["objs"] if o.name.startswith(("FLR_", "BAL_floor", "BAL_threshold", "RUG_", "GLZ_sill"))]
    floor_set = set(floors)
    obst = [o for n in PARTS for o in PARTS[n]["objs"] if o not in floor_set and not o.hide_render
            and not n.startswith(("CEIL", "DL_", "BLK_", "POCKET_", "PENDANT_", "BAL_soffit", "SHEER"))]
    ob = bvh(obst); fl = bvh(floors)
    x0, x1, y0, y1 = CFG["walk_box"]
    nx = int((x1 - x0) / step); ny = int((y1 - y0) / step); rows = []
    for j in range(ny):
        y = y0 + (j + 0.5) * step; row = []
        for i in range(nx):
            x = x0 + (i + 0.5) * step; okc = False
            loc, nor, idx, dist = fl.ray_cast(Vector((x, y, 0.5)), Vector((0, 0, -1)), 1.0)
            if loc is not None and loc.z > -0.1:
                okc = all(ob.find_nearest(Vector((x, y, z)), rad)[0] is None for z in (0.15, 0.6, 1.1, 1.7))
                if okc: okc = ob.ray_cast(Vector((x, y, loc.z + 0.05)), Vector((0, 0, 1)), 1.85)[0] is None
            row.append("1" if okc else "0")
        rows.append("".join(row))
    ex, ey = CFG["entry"]; sx = int((ex - x0) / step); sy = int((ey - y0) / step)
    seen = set(); st = [(sx, sy)] if rows[sy][sx] == "1" else []
    while st:
        i, j = st.pop()
        if (i, j) in seen or not (0 <= i < nx and 0 <= j < ny) or rows[j][i] != "1": continue
        seen.add((i, j)); st += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
    reach = {}
    for k, (a, b, c, d) in CFG["rooms"].items():
        reach[k] = sum(1 for (i, j) in seen if a <= x0 + (i + 0.5) * step <= b and c <= y0 + (j + 0.5) * step <= d)
    json.dump({"x0": x0, "y0": y0, "step": step, "nx": nx, "ny": ny, "rows": rows}, open(CFG["dir"] + "/walk.json", "w"))
    return reach
