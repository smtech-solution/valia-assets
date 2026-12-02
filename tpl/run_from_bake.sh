#!/bin/bash
# Resume a unit pipeline from the bake onward, each bake capped at 60 min. Usage (background, run once): bash tpl/run_from_bake.sh <unit> [spp] [denoise 0|1]
# Needs gates/prep done: /home/user/u/<unit>/prep.blend (run tpl/run_unit.sh steps build..prep first, or the whole script if it fits the tool limit).
set -u; U=$1; SPP=${2:-32}; DN=${3:-0}; R=$(cd "$(dirname "$0")/.." && pwd); D=/home/user/u/$U
step(){ echo "$(date +%H:%M:%S) $*" >> $D/run.log; }
cd /home/user/u; export UD=$D
step bake_shell; timeout 3600 python3 walkbake.py -- grp=shell spp=$SPP denoise=$DN > $D/bake_shell.log 2>&1 || { echo "$U FAIL bake_shell" > $D/SUMMARY; exit 1; }
step bake_furn;  timeout 3600 python3 walkbake.py -- grp=furn spp=$SPP denoise=$DN > $D/bake_furn.log 2>&1 || { echo "$U FAIL bake_furn" > $D/SUMMARY; exit 1; }
step export;  python3 walkexport.py > $D/export.log 2>&1
step lm;      python3 lmencode.py shell > $D/lm.log 2>&1; python3 lmencode.py furn >> $D/lm.log 2>&1
step pano;    PANO=$(python3 -c "import json;s=json.load(open('$R/data/$U.json'));p=list(s['pano']);m=s.get('mirror');p[0]=m-p[0] if m is not None else p[0];print(','.join(map(str,p)))") python3 outside.py > $D/pano.log 2>&1
step page;    python3 - <<PY
import json, struct, base64
f = open("$D/model.glb", "rb").read(); n = struct.unpack("<I", f[12:16])[0]; j = json.loads(f[20:20 + n]); o = 20 + n
b = f[o + 8:o + 8 + struct.unpack("<I", f[o:o + 4])[0]]
j["buffers"][0]["uri"] = "data:application/octet-stream;base64," + base64.b64encode(b).decode()
json.dump(j, open("$D/model.json", "w"), separators=(",", ":"))
PY
python3 $R/tpl/mkpage.py $U $D > /dev/null
step test;    T=$(cd $D && python3 $R/tpl/route_test.py $D 2>&1 | tee $D/route.log | grep -o "frames.*" | head -1)
echo "$U lm=$(ls $D/site | tr '\n' ' ') test: $T" > $D/SUMMARY; step done
