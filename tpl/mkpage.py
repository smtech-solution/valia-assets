# Fill tpl/walk.html for one unit: python3 mkpage.py <unit> <out_dir>
import json, sys, os
u, out = sys.argv[1], sys.argv[2]; S = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", u + ".json"))); M = S.get("mirror")
rooms = [list(r) for r in S["rooms"]]; spots = [list(s) for s in S["spots"]]; entry = list(S["entry"]); pano = list(S["pano"])
if M is not None:
    rooms = [[round(M - r[1], 3), round(M - r[0], 3), r[2], r[3], r[4]] for r in rooms]
    spots = [[s[0], s[1], round(M - s[2], 3), s[3], -s[4]] for s in spots]
    entry[0] = round(M - entry[0], 3); pano[0] = round(M - pano[0], 3)
x0 = min(r[0] for r in rooms) - 0.3; x1 = max(r[1] for r in rooms) + 0.3; y0 = min(r[2] for r in rooms) - 0.3; y1 = max(r[3] for r in rooms) + 0.3
t = open(os.path.join(os.path.dirname(__file__), "walk.html")).read()
_pf = os.path.join(os.path.dirname(__file__), "picker_url.txt"); PU = open(_pf).read().strip() if os.path.exists(_pf) else ""
rep = {"__TITLE__": S["title"], "__H1__": S["h1"], "__SUB__": S["sub"], "__VB__": f"{x0:.2f} {-y1:.2f} {x1 - x0:.2f} {y1 - y0:.2f}",
       "__BUTTONS__": "".join(f'<button data-go="{s[0]}">{s[1]}</button>' for s in spots),
       "__SPOT__": json.dumps({s[0]: [s[2], s[3], s[4]] for s in spots}), "__ROOMS__": json.dumps(rooms), "__ENTRY__": json.dumps(entry),
       "__PANO__": f"{pano[0]},{pano[2]},{-pano[1]}", "__BACK__": ('<a id="back" href="%s" target="_blank" rel="noopener">&larr; All units</a>' % PU) if PU else "", "__MIRROR__": json.dumps(M if S.get("mirror_of") else None), "__UNIT__": S["unit"], "__FLOORS__": json.dumps(S["floors"])}
for k, v in rep.items(): t = t.replace(k, v)
assert "__" not in t.replace("__go", "").replace("__state", "").replace("__ready", "").replace("__tour", ""), "unfilled placeholder"
os.makedirs(out, exist_ok=True); open(os.path.join(out, "index.html"), "w").write(t); print("page", u, rep["__VB__"])
