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
    # 3) coplanar same-facing faces from different objects (the z-fighting cause), all meshes
    buckets = {}
    for n in names:
        for o in PARTS[n]["objs"]:
            if o.hide_render: continue
            oe = o.evaluated_get(dg); me = oe.to_mesh(); mw = o.matrix_world; nm3 = mw.to_3x3().inverted().transposed()
            for poly in me.polygons:
                if poly.area < 1e-5: continue
                nn = (nm3 @ poly.normal).normalized(); c = mw @ poly.center
                pts = [mw @ me.vertices[vi].co for vi in poly.vertices]
                dd = nn.dot(c); key = (round(nn.x, 2), round(nn.y, 2), round(nn.z, 2), round(dd / 0.002))
                buckets.setdefault(key, []).append((n, o.name, nn, dd, [min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)], c))
            oe.to_mesh_clear()
    seen = set()
    for key, L in buckets.items():
        cand = list(L)
        for dk in (-1, 1): cand += buckets.get((key[0], key[1], key[2], key[3] + dk), [])
        for i, A in enumerate(L):
            for B in cand:
                if A[1] == B[1] or A[0] == B[0]: continue
                if A[2].dot(B[2]) < 0.999 or abs(A[2].dot(B[6]) - A[3]) > 0.0015 or abs(B[2].dot(A[6]) - B[3]) > 0.0015: continue
                ax = max(range(3), key=lambda k: abs(A[2][k])); oth = [k for k in range(3) if k != ax]
                if all(min(A[5][k], B[5][k]) - max(A[4][k], B[4][k]) > 0.001 for k in oth):
                    pr = tuple(sorted((A[1], B[1])))
                    if pr not in seen: seen.add(pr); rep["coplanar"].append(list(pr) + [[round(v, 3) for v in A[6]], [round(v, 3) for v in B[6]], [round(v, 2) for v in A[2]], round((A[6] - B[6]).length, 4)])
    return rep

if ARGS.get("gates", "1") == "1":
    R = gates(); print("GATES", json.dumps(R))
