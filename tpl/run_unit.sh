#!/bin/bash
# One command per unit: build -> QA gates -> walk map -> prep -> bake (shell, furn) -> export -> lightmaps -> outside view
#   -> model.json -> walk page -> headless route test. Writes ONE summary line to /home/user/u/<unit>/SUMMARY.
# Usage (from the repo root): bash tpl/run_unit.sh <unit>     e.g. 2bra1, 2bra2, 3bra, 3brb, 1brb, 1bra2
# Run it in the background and read SUMMARY once when it is done; do not poll.
set -u; U=$1; R=$(cd "$(dirname "$0")/.." && pwd); D=/home/user/u/$U; mkdir -p $D/site
step(){ echo "$(date +%H:%M:%S) $*" >> $D/run.log; }
# one-time setup: Blender as a Python module, build kit at the paths the scripts expect, three.js for the test
python3 -c "import bpy" 2>/dev/null || pip install --break-system-packages -q bpy==5.3.0
[ -d /home/user/ph ] || { mkdir -p /home/user && cp -r $R/kit/ph $R/kit/u $R/kit/v2 /home/user/; }
[ -f /tmp/t3/package/build/three.min.js ] || (mkdir -p /tmp/t3 && cd /tmp/t3 && npm pack three@0.128.0 -q >/dev/null 2>&1 && tar xzf three-0.128.0.tgz)
cd /home/user/u; export UD=$D
P=$(python3 - <<EOF
import sys; import json; s = json.load(open("$R/data/$U.json")); p = list(s["pano"]); m = s.get("mirror")
if m is not None: p[0] = m - p[0]
print(",".join(str(v) for v in p))
EOF
)
step build;   python3 u_$U.py -- gates=0 walkmap=0 > $D/build.log 2>&1 || { echo "$U FAIL build" > $D/SUMMARY; exit 1; }
step walk;    python3 qa.py -- unit=$U gates=0 > $D/walk.log 2>&1
step gates;   python3 qa.py -- unit=$U walkmap=0 > $D/qa.log 2>&1
G=$(python3 -c "import json;r=json.load(open('$D/gates.json'));print(len(r['clash']),len(r['floating']),len(r['coplanar']))")
W=$(grep -o "REACH_GATE.*" $D/walk.log)
step prep;    python3 walkprep.py > $D/prep.log 2>&1
step bake_shell; python3 walkbake.py -- grp=shell spp=32 > $D/bake_shell.log 2>&1
step bake_furn;  python3 walkbake.py -- grp=furn spp=32 > $D/bake_furn.log 2>&1
step export;  python3 walkexport.py > $D/export.log 2>&1
step lm;      python3 lmencode.py shell > $D/lm.log 2>&1; python3 lmencode.py furn >> $D/lm.log 2>&1
step pano;    PANO=$P python3 outside.py > $D/pano.log 2>&1
step page;    python3 - <<EOF
import json, struct, base64
f = open("$D/model.glb", "rb").read(); n = struct.unpack("<I", f[12:16])[0]; j = json.loads(f[20:20 + n]); o = 20 + n
b = f[o + 8:o + 8 + struct.unpack("<I", f[o:o + 4])[0]]
j["buffers"][0]["uri"] = "data:application/octet-stream;base64," + base64.b64encode(b).decode()
json.dump(j, open("$D/model.json", "w"), separators=(",", ":"))
EOF
python3 $R/tpl/mkpage.py $U $D > /dev/null
step test;    T=$(cd $D && python3 $R/tpl/route_test.py $D 2>&1 | grep -o "frames.*" | head -1)
echo "$U gates(clash,float,coplanar)=$G $W lm=$(ls $D/site | tr '\n' ' ') test: $T" > $D/SUMMARY; step done
# copy the publishable page into the repo working folder (publishing only reads files under the working folder)
mkdir -p $R/$U/site && cp $D/index.html $D/model.json $D/walk.json $R/$U/ && cp $D/site/*.jpg $R/$U/site/
