#!/bin/bash
# Mirror unit WITHOUT re-baking: bash tpl/mirror_unit.sh <mirror_unit> <source_unit>   e.g. 2bra2 2bra1
# Reuses the source unit's model.json, walk.json and lightmaps; the page mirrors them at load (data/<unit>.json has "mirror" and "mirror_of").
# Only the outside view is swapped: an equirect panorama flipped left-right is the exact east-west mirror of the sky.
set -eu; U=$1; S=$2; R=$(cd "$(dirname "$0")/.." && pwd); D=$R/$U
[ -f /tmp/t3/package/build/three.min.js ] || (mkdir -p /tmp/t3 && cd /tmp/t3 && npm pack three@0.128.0 -q >/dev/null 2>&1 && tar xzf three-0.128.0.tgz)
mkdir -p $D/site && cp $R/$S/model.json $R/$S/walk.json $D/ && cp $R/$S/site/lm_shell.jpg $R/$S/site/lm_furn.jpg $D/site/
python3 -c "from PIL import Image,ImageOps; ImageOps.mirror(Image.open('$R/$S/site/outside.jpg')).save('$D/site/outside.jpg',quality=85)"
python3 $R/tpl/mkpage.py $U $D
cd $D && python3 $R/tpl/route_test.py $D 2>&1 | tee $D/route.log | tail -25
