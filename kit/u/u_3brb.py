# Valia 3BR Type-B (Emaar plan page 10). Metres: x east, y north; north facade glazing at y=0 under two balconies.
exec(open("/home/user/u/lib_head.py").read()); exec(open("/home/user/u/art.py").read())
D = "/home/user/u/3brb"
def W(n, x0, x1, y0, y1, m=None): return slab(f"WAL_{n}", x0, x1, y0, y1, 0, CH, m or M["wall"])
def HD(n, x0, x1, y0, y1): return slab(f"WAL_hdr_{n}", x0, x1, y0, y1, DH, CH, M["wall"])
def wardrobe(T, x0, x1, y0, y1, face, n):
    slab(f"WARD_{T}_carc", x0, x1, y0, y1, 0.0, CH - 0.001, M["oak"], part=f"WARD_{T}", kind="built")
    if face in ("+x", "-x"):
        fx = (x1 + 0.001, x1 + 0.02) if face == "+x" else (x0 - 0.02, x0 - 0.001); px = (fx[1] + 0.001, fx[1] + 0.025) if face == "+x" else (fx[0] - 0.025, fx[0] - 0.001)
        e = [y0 + i * (y1 - y0) / n for i in range(n + 1)]
        for i in range(n):
            slab(f"WARD_{T}_d{i}", fx[0], fx[1], e[i] + 0.0015, e[i + 1] - 0.0015, 0.08, CH - 0.03, M["oak"], bev=0.0015, part=f"WARD_{T}", kind="built")
            h = e[i + 1] - 0.05 if i % 2 == 0 else e[i] + 0.05
            slab(f"WARD_{T}_p{i}", px[0], px[1], h - 0.006, h + 0.006, 0.95, 1.55, M["bronze"], bev=0.002, part=f"WARD_{T}", kind="built")
    else:
        fy = (y1 + 0.001, y1 + 0.02) if face == "+y" else (y0 - 0.02, y0 - 0.001); py = (fy[1] + 0.001, fy[1] + 0.025) if face == "+y" else (fy[0] - 0.025, fy[0] - 0.001)
        e = [x0 + i * (x1 - x0) / n for i in range(n + 1)]
        for i in range(n):
            slab(f"WARD_{T}_d{i}", e[i] + 0.0015, e[i + 1] - 0.0015, fy[0], fy[1], 0.08, CH - 0.03, M["oak"], bev=0.0015, part=f"WARD_{T}", kind="built")
            h = e[i + 1] - 0.05 if i % 2 == 0 else e[i] + 0.05
            slab(f"WARD_{T}_p{i}", h - 0.006, h + 0.006, py[0], py[1], 0.95, 1.55, M["bronze"], bev=0.002, part=f"WARD_{T}", kind="built")
def rain(T, x, y): lathe(f"RAIN_{T}", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (x, y, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)

# ------------------------------------------------ floors, ceiling
slab("FLR_a", 0.0, 16.60, -7.95, 0.06, -0.20, 0.0, M["floor"])
for n, a, b, c, d in (("pw", 4.17, 5.98, -7.20, -5.45), ("md", 8.34, 9.56, -7.75, -5.45), ("b1", 10.90, 12.65, -7.75, -5.45), ("b1s", 9.66, 10.90, -7.75, -6.45), ("mb", 12.75, 16.40, -7.75, -5.55)):
    slab(f"FLR_{n}", a, b, c, d, 0.0, 0.006, M["bathfloor"])
slab("CEIL", 0.0, 16.60, -7.95, 0.25, CH, CH + 0.20, M["ceil"])
# ------------------------------------------------ envelope
W("west", 0.0, 0.19, -7.75, 0.25); W("east", 16.40, 16.60, -7.75, 0.25)
W("s1", 0.0, 2.92, -7.95, -7.75); W("s2", 3.82, 16.60, -7.95, -7.75); HD("entry", 2.92, 3.82, -7.95, -7.75)
slab("DOOR_entry", 2.922, 3.818, -7.87, -7.83, 0.0, DH - 0.003, M["oak"], part="DOOR_entry", kind="built")
tube("DOOR_entry_handle", [(3.70, -7.828, 0.95), (3.70, -7.79, 0.95), (3.70, -7.79, 1.35), (3.70, -7.828, 1.35)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
for i, (a, b) in enumerate(((3.08, 5.14), (8.24, 8.34), (11.35, 13.45))): W(f"n{i}", a, b, -0.10, 0.25)
GL = (("L", 0.19, 3.08, 2, (1,)), ("B2", 5.14, 8.24, 2, (0,)), ("B3", 8.34, 11.35, 2, (1,)), ("M", 13.45, 16.40, 2, (0,)))
for nm, a, b, n, op in GL:
    glaze_x(nm, 0.0, a, b, n, open_bays=op); slab(f"WAL_lin_{nm}", a, b, -0.10, 0.25, GZ, CH, M["wall"])
for nm, a, b in (("L", 0.19, 3.94), ("B2", 4.07, 8.24), ("B3", 8.34, 12.65), ("M", 12.75, 16.40)):
    slab(f"POCKET_{nm}", a, b, -0.32, -0.10, GZ, CH, M["ceil"])
# ------------------------------------------------ interior walls
W("p1", 3.94, 4.07, -4.20, -0.10); W("p23", 8.24, 8.34, -4.20, -0.10)
W("p3m", 12.65, 12.75, -4.30, -0.10); HD("mdoor", 12.65, 12.75, -5.30, -4.30); W("p3m_b", 12.65, 12.75, -7.75, -5.30)
W("b2s_a", 4.07, 7.05, -4.20, -4.07); HD("b2", 7.05, 8.05, -4.20, -4.07); W("b2s_b", 8.05, 8.24, -4.20, -4.07)
W("b3s_a", 8.34, 11.25, -4.20, -4.07); HD("b3", 11.25, 12.25, -4.20, -4.07); W("b3s_b", 12.25, 12.65, -4.20, -4.07)
W("pw_w", 4.07, 4.17, -7.75, -5.35)
for i, (a, b) in enumerate(((4.17, 4.45), (5.25, 6.20), (7.00, 9.75), (10.80, 11.00), (11.80, 12.65))): W(f"cs{i}", a, b, -5.45, -5.35)
for n, a, b in (("pw", 4.45, 5.25), ("mr", 6.20, 7.00), ("b1", 11.00, 11.80)): HD(n, a, b, -5.45, -5.35)
W("pw_e", 5.98, 6.08, -7.75, -5.45); W("pw_duct", 4.17, 5.98, -7.75, -7.20)
W("md_w_a", 8.24, 8.34, -5.90, -5.45); HD("md", 8.24, 8.34, -6.60, -5.90); W("md_w_b", 8.24, 8.34, -7.75, -6.60)
W("md_e", 9.56, 9.66, -7.75, -5.45); W("lau_e", 10.80, 10.90, -6.45, -5.45); W("lau_s", 9.66, 10.80, -6.45, -6.35)
W("mb_n_a", 12.75, 14.65, -5.55, -5.45); HD("mb", 14.65, 15.55, -5.55, -5.45); W("mb_n_b", 15.55, 16.40, -5.55, -5.45)
W("wic_w", 13.75, 13.85, -5.45, -3.75); W("foy_stub", 2.84, 2.92, -7.75, -7.12)
slab("WAL_mb_shaft_w", 12.758, 13.60, -7.742, -6.95, 0.006, CH, M["bathwall"]); slab("WAL_mb_shaft_e", 15.80, 16.392, -7.742, -6.95, 0.006, CH, M["bathwall"])
clad("PW", 4.17, 5.98, -7.20, -5.45, gaps=(("n", 4.45, 5.25),))
clad("MD", 8.34, 9.56, -7.75, -5.45, gaps=(("w", -6.60, -5.90),))
clad("B1", 10.90, 12.65, -7.75, -5.45, gaps=(("n", 11.00, 11.80), ("w", -7.75, -6.45)))
clad("B1S", 9.66, 10.90, -7.75, -6.45, gaps=(("e", -7.75, -6.45),))
clad("MB", 12.75, 16.40, -7.75, -5.55, gaps=(("n", 14.65, 15.55),))
# ------------------------------------------------ balconies (north)
for nm, a, b in (("1", 0.19, 3.08), ("2", 5.14, 11.35), ("3", 13.45, 16.40)):
    slab(f"BAL_floor{nm}", a, b, 0.06, 1.56, -0.25, -0.05, M["balfloor"]); slab(f"BAL_threshold{nm}", a, b, 0.06, 0.12, -0.05, 0.0, M["frame"])
    slab(f"BAL_wall{nm}w", a - 0.20, a, 0.25, 1.56, -0.25, CH, M["lacquer"]); slab(f"BAL_wall{nm}e", b, b + 0.20, 0.25, 1.56, -0.25, CH, M["lacquer"])
    slab(f"BAL_soffit{nm}", a, b, 0.25, 1.56, CH, CH + 0.25, M["lacquer"])
    slab(f"BAL_glass{nm}", a + 0.002, b - 0.002, 1.505, 1.517, -0.05, 1.04, M["glass"], part=f"BALUSTRADE{nm}")
    slab(f"BAL_rail{nm}", a + 0.002, b - 0.002, 1.495, 1.527, 1.04, 1.08, M["bronze"], part=f"BALUSTRADE{nm}", bev=0.004)
put(asset("outdoor_table_chair_set_01", "BALCONY_set1"), 1.10, 0.80, -0.05 + 0.0005, rot=90)
put(asset("outdoor_table_chair_set_01", "BALCONY_set2"), 6.30, 0.80, -0.05 + 0.0005, rot=90)
put(asset("outdoor_table_chair_set_01", "BALCONY_set3"), 15.40, 0.80, -0.05 + 0.0005, rot=90)
put(asset("potted_plant_01", "PLANT_bal1"), 2.60, 0.85, -0.05 + 0.0005); put(asset("potted_plant_01", "PLANT_bal2"), 10.80, 0.85, -0.05 + 0.0005)
put(asset("potted_plant_01", "PLANT_bal3"), 13.95, 0.85, -0.05 + 0.0005)
for i, (a, b) in enumerate(((0.23, 0.90), (3.12, 3.90), (4.11, 5.10), (7.50, 8.20), (8.38, 9.10), (11.39, 12.61), (12.79, 13.41), (15.70, 16.36))):
    curtain(f"SHEER_{i}", a, b, -0.20, 0.012, GZ - 0.002, M["sheer"])
for i, (x, y) in enumerate([(1.1, -1.2), (3.0, -1.2), (1.1, -3.3), (3.0, -3.3), (1.5, -5.4), (1.5, -6.6), (3.4, -6.2), (5.2, -1.2), (7.2, -1.2), (5.2, -3.2), (7.2, -3.2),
                            (9.4, -1.2), (11.6, -1.2), (9.4, -3.2), (11.6, -3.2), (5.0, -4.8), (7.5, -4.8), (10.0, -4.8), (12.0, -4.8), (13.8, -1.2), (15.5, -1.2),
                            (13.8, -3.0), (15.2, -3.0), (13.25, -4.8), (15.2, -4.6), (13.9, -6.3), (15.4, -6.3), (5.1, -6.3), (7.2, -6.2), (8.95, -6.3), (11.8, -6.6), (10.3, -5.9)]):
    downlight(i, x, y)
# ------------------------------------------------ kitchen (west + south walls) and dining
cut = slab("CUT_sink", 0.27, 0.63, -5.92, -5.52, 0.70, 0.95, M["black"]); cut.hide_render = True; cut.hide_viewport = True; PARTS.pop("CUT_sink")
kw = slab("KIT_carc_w", 0.19, 0.79, -7.75, -5.07, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
ks = slab("KIT_carc_s", 0.791, 2.84, -7.75, -7.15, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
tw = slab("KIT_top_w", 0.19, 0.83, -7.75, -5.07, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
ts = slab("KIT_top_s", 0.831, 2.84, -7.75, -7.11, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
for o in (kw, tw):
    bo = o.modifiers.new("sink", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; o.modifiers.move(len(o.modifiers) - 1, 0)
slab("KIT_plinth_w", 0.19, 0.74, -7.75, -5.07, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
slab("KIT_plinth_s", 0.741, 2.84, -7.75, -7.20, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
e = [-7.13, -6.60, -6.05, -5.55, -5.07]
for i in range(4): slab(f"KIT_dw{i}", 0.791, 0.81, e[i] + 0.002, e[i + 1] - 0.002, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
e = [0.83, 1.50, 2.17, 2.84]
for i in range(3): slab(f"KIT_ds{i}", e[i] + 0.002, e[i + 1] - 0.002, -7.149, -7.13, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_upper", 0.831, 2.84, -7.75, -7.39, 1.50, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
for i in range(3): slab(f"KIT_us{i}", e[i] + 0.002, e[i + 1] - 0.002, -7.389, -7.37, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash_s", 0.831, 2.84, -7.75, -7.742, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_splash_w", 0.19, 0.198, -7.742, -5.07, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_tall", 0.19, 0.79, -5.069, -4.17, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_tall_door", 0.791, 0.81, -5.067, -4.172, 0.02, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_hob", 1.30, 1.90, -7.70, -7.20, 0.90, 0.906, M["blackglass"], bev=0.001, part="KITCHEN", kind="built")
for i, (a, b, c, d2, e2, f) in enumerate([(0.27, 0.63, -5.92, -5.52, 0.70, 0.703), (0.27, 0.273, -5.92, -5.52, 0.703, 0.90), (0.627, 0.63, -5.92, -5.52, 0.703, 0.90),
                                         (0.273, 0.627, -5.92, -5.917, 0.703, 0.90), (0.273, 0.627, -5.523, -5.52, 0.703, 0.90)]):
    slab(f"KIT_sink{i}", a, b, c, d2, e2, f, M["steel"], part="KITCHEN", kind="built")
tube("KIT_tap", [(0.235, -5.72, 0.901), (0.235, -5.72, 1.16), (0.26, -5.72, 1.21), (0.32, -5.72, 1.22), (0.46, -5.72, 1.20), (0.49, -5.72, 1.14)], 0.011, M["bronze"])
slab("DIN_top", 1.85, 2.71, -6.40, -4.50, 0.715, 0.755, M["trav"], bev=0.01, seg=3, part="DIN_table")
for i, yc in enumerate((-5.95, -4.95)): slab(f"DIN_leg{i}", 2.20, 2.36, yc - 0.10, yc + 0.10, 0.001, 0.714, M["bronze"], bev=0.004, part="DIN_table")
for i, (x, y, r) in enumerate([(1.61, -5.95, 90), (1.61, -4.95, 90), (2.95, -5.95, -90), (2.95, -4.95, -90)]):
    put(asset("dining_chair_02", f"DIN_chair{i}"), x, y, 0.001, rot=r)
pa = asset("modern_ceiling_lamp_01", "PENDANT_dining", "pendant", Vector((0, 0, 1))); put(pa, 2.28, -5.45, 0.0)
pa.location.z = CH - 0.001 - bbox(PARTS["PENDANT_dining"]["objs"])[1].z
# ------------------------------------------------ living: sofa on the west wall, TV on the east partition
s = snap(); make_sofa("L", 2.8); place(s, 0.19, -2.45, 0)
slab("RUG_living", 1.25, 3.40, -3.95, -1.35, 0.001, 0.013, M["rug"], bev=0.004, part="RUG_living", kind="floor")
put(asset("modern_coffee_table_01", "COFFEE_table"), 2.25, -2.45, 0.0135, rot=90)
put(asset("ceramic_vase_01", "VASE_coffee"), 2.25, -2.25, bbox(PARTS["COFFEE_table"]["objs"])[1].z + 0.001)
put(asset("mid_century_lounge_chair", "LOUNGE_chair"), 2.20, -0.80, 0.001, rot=0)
put(asset("side_table_tall_01", "SIDE_table"), 0.70, -0.65, 0.001)
put(asset("ceramic_vase_03", "VASE_side"), 0.70, -0.65, bbox(PARTS["SIDE_table"]["objs"])[1].z + 0.001)
mco = put(asset("modern_wooden_cabinet", "MEDIA_console"), 3.40, -2.05, 0.001, rot=-90)
mco.location.x += (3.94 - 0.016) - bbox(PARTS["MEDIA_console"]["objs"])[1].x; bpy.context.view_layer.update()
slab("TV_living", 3.902, 3.930, -2.78, -1.32, 1.02, 1.84, M["tvscreen"], bev=0.004, part="TV_living", kind="hung", d=Vector((1, 0, 0)))
art_on_wall(0, "/home/user/v2/art0.png", -2.00, 0.19, "+x"); art_on_wall(1, "/home/user/v2/art1.png", -2.90, 0.19, "+x")
# ------------------------------------------------ bedrooms 2 and 3 (beds on the west walls)
s = snap(); make_bed("B2", 1.80, 2.00); place(s, 4.07, -1.95, 180)
slab("TV_bed2", 8.202, 8.230, -2.60, -1.30, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed2", kind="hung", d=Vector((1, 0, 0)))
wardrobe("b2", 4.36, 6.96, -4.069, -3.47, "+y", 4)
s = snap(); make_bed("B3", 1.80, 2.00); place(s, 8.34, -1.95, 180)
slab("TV_bed3", 12.612, 12.640, -2.60, -1.30, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed3", kind="hung", d=Vector((1, 0, 0)))
wardrobe("b3", 8.90, 10.95, -4.069, -3.47, "+y", 3)
# ------------------------------------------------ master suite (bed on the east wall, walk-in wardrobe, bath)
s = snap(); make_bed("M", 1.80, 2.00); place(s, 16.40, -1.85, 0)
slab("TV_master", 12.760, 12.788, -2.50, -1.20, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_master", kind="hung", d=Vector((-1, 0, 0)))
wardrobe("ml", 13.85, 14.60, -5.449, -3.76, "+x", 3); wardrobe("mr", 15.80, 16.399, -5.449, -3.76, "-x", 3)
s = snap(); make_vanity("MB", 1.8, 2); place(s, 14.70, -7.75 + 0.010, 0)
s = snap(); make_wc("MB"); place(s, 16.390, -6.15, 90)
slab("GLASS_sh_mb", 12.76, 13.40, -6.61, -6.60, 0.007, 2.05, M["glass"], part="GLASS_sh_mb", kind="floor"); rain("mb", 13.25, -6.05)
# ------------------------------------------------ bath, laundry, maid's room + bath, powder, foyer
s = snap(); make_vanity("B1", 0.7, 1); place(s, 12.640, -6.30, 90)
s = snap(); make_wc("B1"); place(s, 12.15, -7.75 + 0.010, 0)
slab("GLASS_sh_b1", 10.90, 10.91, -7.74, -7.20, 0.007, 2.05, M["glass"], part="GLASS_sh_b1", kind="floor"); rain("b1", 10.28, -7.10)
slab("LAU_washer", 9.95, 10.60, -6.33, -5.69, 0.001, 0.85, M["ceramic"], bev=0.01, part="LAU_washer", kind="floor")
slab("LAU_dryer", 9.95, 10.60, -6.33, -5.69, 0.852, 1.70, M["ceramic"], bev=0.01, part="LAU_dryer", kind="floor")
for i, (z0, z1) in enumerate(((0.25, 0.68), (1.10, 1.53))):
    slab(f"LAU_door{i}", 10.06, 10.49, -5.6895, -5.684, z0, z1, M["blackglass"], part=f"LAU_door{i}", kind="hung", d=Vector((0, -1, 0)))
s = snap(); make_bed("MR", 0.90, 1.90, stands=False); place(s, 6.08, -7.25, 180)
s = snap(); make_wc("MD"); place(s, 9.05, -5.45 - 0.010, 180)
s = snap(); make_vanity("MD", 0.45, 1); place(s, 9.550, -6.30, 90)
slab("GLASS_sh_md", 8.35, 9.20, -6.76, -6.75, 0.007, 2.05, M["glass"], part="GLASS_sh_md", kind="floor"); rain("md", 8.95, -7.30)
s = snap(); make_vanity("PW", 0.6, 1); place(s, 5.970, -6.10, 90)
s = snap(); make_wc("PW"); place(s, 5.970, -6.85, 90)
slab("FOY_console", 3.636, 3.93, -7.20, -6.30, 0.80, 0.84, M["trav"], bev=0.004, part="FOY_console", kind="hung", d=Vector((1, 0, 0)))

CFG = dict(dir=D, hdr_rot=200, sun=(-48, 0, 25),
    portals=[(1.63, 0.07, 2.89, 0), (6.69, 0.07, 3.10, 0), (9.85, 0.07, 3.01, 0), (14.93, 0.07, 2.95, 0)],
    fills=[(2.0, -2.2, 55), (1.8, -5.8, 50), (6.1, -2.1, 50), (10.4, -2.1, 50), (14.5, -2.0, 50), (8.4, -4.8, 30), (14.5, -6.6, 35), (11.8, -6.6, 25), (5.1, -6.3, 15),
           (7.2, -6.5, 15), (8.95, -6.5, 12), (13.3, -4.6, 20), (15.2, -4.6, 15), (3.4, -6.4, 20)],
    cams=[("CAM_living", (3.55, -4.30, 1.40), (0.4, -0.6), 15, 0.03), ("CAM_kitchen", (3.50, -4.40, 1.45), (0.5, -7.5), 16, 0.0),
          ("CAM_bed2", (7.90, -3.20, 1.42), (4.4, -0.8), 15, 0.03), ("CAM_bed3", (12.10, -3.20, 1.42), (8.6, -0.8), 15, 0.03), ("CAM_master", (13.25, -3.60, 1.42), (16.2, -0.5), 15, 0.03)],
    walk_box=(-0.2, 16.8, -8.1, 1.7), entry=(3.37, -7.40),
    rooms={"living": (0.25, 3.9, -4.0, -0.4), "kitchen": (0.85, 2.8, -7.0, -4.2), "foyer": (2.95, 4.05, -7.7, -5.5), "corridor": (4.1, 12.6, -5.3, -4.25),
           "bed2": (4.1, 8.2, -3.4, -0.4), "bed3": (8.4, 12.6, -3.4, -0.4), "master": (12.8, 16.35, -3.7, -0.4), "lobby": (12.78, 13.73, -5.4, -3.8), "wic_m": (14.62, 15.78, -5.4, -3.8),
           "master_bath": (12.8, 16.35, -6.9, -5.6), "powder": (4.2, 5.95, -7.15, -5.48), "maid_room": (6.1, 8.2, -6.8, -5.48), "maid_bath": (8.36, 9.54, -6.7, -5.48),
           "bath": (10.92, 12.6, -7.7, -5.48), "balcony1": (0.25, 3.0, 0.15, 1.45), "balcony2": (5.2, 11.3, 0.15, 1.45), "balcony3": (13.5, 16.35, 0.15, 1.45)})
exec(open("/home/user/u/lib_tail.py").read())
finish(CFG)
