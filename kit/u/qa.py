# Re-run QA gates + walk map on a saved unit scene: rebuilds PARTS from object tags. Args: -- unit=<file.py-less name>
import bpy, sys, json, math
from mathutils import Vector
exec(open("/home/user/u/lib_head.py").read().split("# ---------------------------------------------------------------- materials")[0].replace("bpy.ops.wm.read_factory_settings(use_empty=True)", ""))
U = ARGS["unit"]; D = f"/home/user/u/{U}"
bpy.ops.wm.open_mainfile(filepath=D + "/scene.blend"); sc = bpy.context.scene
exec(open("/home/user/u/lib_head.py").read().split("# ---------------------------------------------------------------- geometry helpers")[1].split("# ---------------------------------------------------------------- grouping")[0].split("def asset(")[0])
exec("def bbox" + open("/home/user/u/lib_head.py").read().split("def bbox")[1].split("def settle")[0])
PARTS = {}; ISSUES = []
for o in sc.objects:
    if "part" in o.keys():
        p = PARTS.setdefault(o["part"], {"objs": [], "kind": o["kind"], "dir": None}); p["objs"].append(o)
DIRS = json.load(open(D + "/dirs.json"))
for k, v in DIRS.items():
    if k in PARTS and v: PARTS[k]["dir"] = Vector(v)
exec(open("/home/user/u/lib_tail.py").read())
CFG = json.load(open(D + "/cfg.json")); CFG["dir"] = D
if ARGS.get("gates", "1") == "1":
    R = gates(); print("GATES", json.dumps(R)); json.dump(R, open(D + "/gates.json", "w"), indent=1)
if ARGS.get("walkmap", "1") == "1":
    RE = walkmap(CFG); print("REACH", json.dumps(RE)); un = [k for k, v in RE.items() if v < 20]; print("REACH_GATE", "PASS" if not un else "FAIL " + ",".join(un))
