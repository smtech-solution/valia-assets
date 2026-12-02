# Add a unit card to picker/index.html: python3 tpl/add_to_picker.py "<section, e.g. 3 Bedroom>" "<card title, e.g. Type C1>" "<sub line>" <artifact url>
# Replaces an existing card with the same title in that section. Then publish picker/index.html to the picker artifact (see SKILL.md step 12).
import sys, re
sec, title, sub, url = sys.argv[1:5]; p = "picker/index.html"; t = open(p).read()
card = f'<a class="c" href="{url}" target="_blank" rel="noopener"><b>{title}</b><span>{sub}</span></a>'
t = re.sub(r'<a class="c"[^>]*><b>' + re.escape(title) + r'</b>.*?</a>', "", t, flags=re.S) if f"<b>{title}</b>" in t else t
t = t.replace('<div class="n">' + title + ' &middot; in production</div>', "")
m = re.search(r"(<h2>" + re.escape(sec) + r"</h2><div class=\"g\">)(.*?)(</div>)", t, flags=re.S)
if m: t = t[:m.end(2)] + card + t[m.end(2):]
else: t = t.replace("</main>", f'<h2>{sec}</h2><div class="g">{card}</div>\n</main>')
open(p, "w").write(t); print("picker updated:", sec, title)
