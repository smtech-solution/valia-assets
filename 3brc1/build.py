# Build the walk-through page: template.html + c1_data.json (the single source of truth) -> valia_3brc1_walk.html
import json
d = json.load(open("/home/claude/c1w/c1_data.json"))
t = open("/home/claude/c1w/template.html").read()
html = t.replace("/*DATA*/", json.dumps(d, separators=(",", ":")).replace("</", "<\\/"))
open("/home/claude/c1w/valia_3brc1_walk.html", "w").write(html); print("bytes", len(html))
