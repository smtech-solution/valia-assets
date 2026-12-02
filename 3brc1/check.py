# Self-check on the data file: wall gaps, plan-label scale, tour clearance (same blocker rules as the page).
import json, math, sys
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/c1w/c1_data.json")); L = D["levels"][0]
out = []
# 1) walls line up: near-miss gaps (1-40 mm) between full-height walls that overlap along the other axis
W = [w["box"] for w in L["walls"] if w["kind"] == "wall"]
gaps = []
for i, a in enumerate(W):
    for b in W[i + 1:]:
        for ax, oth in ((0, 1), (1, 0)):
            lo, hi = 2 * ax, 2 * ax + 1; olo, ohi = 2 * oth, 2 * oth + 1
            ov = min(a[ohi], b[ohi]) - max(a[olo], b[olo])
            g = max(b[lo] - a[hi], a[lo] - b[hi])
            if ov > 0.02 and 0.001 < g < 0.04: gaps.append((a, b, round(g, 4)))
out.append(f"wall near-miss gaps (1-40 mm): {len(gaps)}")
for g in gaps: out.append(f"  gap {g[2]} between {g[0]} and {g[1]}")
# 2) scale: plan label vs walkable rect (rects are inside finishes, so a little smaller is expected)
for r in L["rooms"]:
    if "x" not in r["plan_label"]: continue
    a, b = [float(v) for v in r["plan_label"].split("x")]; x0, x1, y0, y1 = r["rect"]; w, h = x1 - x0, y1 - y0
    e = min(abs(a - w) + abs(b - h), abs(a - h) + abs(b - w))
    out.append(f"  {r['name']:<18} plan {a:.2f}x{b:.2f}  model {w:.2f}x{h:.2f}  diff {e:.2f}")
# 3) blockers + tour clearance (radius 0.20 m)
B = [w["box"][:4] for w in L["walls"] if w["box"][4] < 1.0]
for win in L["windows"]: B += [m[:4] for m in win["mullions"]] + [p[:4] for p in win["panes"]]
for bl in L["balustrades"]: B.append(bl["glass"][:4])
B += [b["box"][:4] for b in L["builtins"] if b["box"][4] < 1.2]
NOCOL = ("rug", "pendant", "rain", "tv", "mirror")
for f in L["furniture"]:
    if f["type"] in NOCOL or f.get("z", 0) > 1.0: continue
    t = math.radians(f["yaw"]); c, s = abs(math.cos(t)), abs(math.sin(t)); hx = (f["w"] * c + f["d"] * s) / 2; hy = (f["w"] * s + f["d"] * c) / 2
    B.append([f["x"] - hx, f["x"] + hx, f["y"] - hy, f["y"] + hy])
def clear(x, y):
    d = 9
    for x0, x1, y0, y1 in B:
        dx = max(x0 - x, 0, x - x1); dy = max(y0 - y, 0, y - y1); d = min(d, math.hypot(dx, dy))
    return d
pts = []
for st in L["tour"]:
    if "stop" in st: p = L["spots"][st["stop"]][:2]; pts.append(p)
    else: pts += st["via"]
P = [pts[0]] + [p for i, p in enumerate(pts[1:]) if math.dist(p, pts[i]) > 1e-6]
def cr(p0, p1, p2, p3, t, a=0.5):  # centripetal Catmull-Rom, as THREE.CatmullRomCurve3 'centripetal'
    def tj(ti, pi, pj): return ti + max(math.dist(pi, pj), 1e-4) ** a
    t0 = 0; t1 = tj(t0, p0, p1); t2 = tj(t1, p1, p2); t3 = tj(t2, p2, p3); u = t1 + (t2 - t1) * t
    L1 = lambda A, B, ta, tb: [((tb - u) * A[k] + (u - ta) * B[k]) / (tb - ta) for k in (0, 1)]
    A1 = L1(p0, p1, t0, t1); A2 = L1(p1, p2, t1, t2); A3 = L1(p2, p3, t2, t3)
    B1 = L1(A1, A2, t0, t2); B2 = L1(A2, A3, t1, t3); return L1(B1, B2, t1, t2)
worst = (9, None); bad = []
for i in range(len(P) - 1):
    p0 = P[i - 1] if i > 0 else [2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1]]
    p3 = P[i + 2] if i + 2 < len(P) else [2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1]]
    for k in range(41):
        q = cr(p0, P[i], P[i + 1], p3, k / 40); c = clear(*q)
        if c < worst[0]: worst = (c, q)
        if c < 0.20: bad.append((round(q[0], 2), round(q[1], 2), round(c, 3)))
out.append(f"tour points {len(P)}, min clearance {worst[0]:.3f} m at {[round(v, 2) for v in worst[1]]}, samples under 0.20 m: {len(bad)}")
for b in bad[:12]: out.append(f"  tight {b}")
for k, s in L["spots"].items():
    c = clear(s[0], s[1])
    if c < 0.2: out.append(f"  spot {k} clearance {c:.3f}")
print("\n".join(out))
