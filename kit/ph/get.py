import json, os, sys, urllib.request
op=urllib.request.build_opener(); op.addheaders=[("User-Agent","SMTS-valia-build/1.0")]; urllib.request.install_opener(op)
ids = sys.argv[1:]
for a in ids:
    try:
        f = json.load(urllib.request.urlopen(f"https://api.polyhaven.com/files/{a}"))
        g = f["gltf"]["1k"]["gltf"]
        d = f"/home/user/ph/{a}"; os.makedirs(d, exist_ok=True)
        urllib.request.urlretrieve(g["url"], f"{d}/{a}.gltf")
        for rel, info in g.get("include", {}).items():
            p = os.path.join(d, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
            urllib.request.urlretrieve(info["url"], p)
        print("OK", a, flush=True)
    except Exception as e:
        print("FAIL", a, e, flush=True)
