# Valia 3BR Type-A (Emaar plan page 9). Metres: x east, y north; north facade glazing at y=0 under two balconies.
exec(open("/home/user/u/lib_head.py").read()); exec(open("/home/user/u/art.py").read())
D = "/home/user/u/3bra"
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
slab("FLR_a", 0.0, 17.44, -8.25, 0.06, -0.20, 0.0, M["floor"])
for n, a, b, c, d in (("mb", 0.43, 3.99, -8.0, -6.20), ("b1", 4.09, 5.71, -8.0, -5.65), ("b1s", 5.71, 6.94, -8.0, -6.85), ("md", 7.04, 8.66, -7.45, -5.65), ("pw", 11.05, 12.60, -7.55, -5.65)):
    slab(f"FLR_{n}", a, b, c, d, 0.0, 0.006, M["bathfloor"])
slab("CEIL", 0.0, 17.44, -8.25, 0.25, CH, CH + 0.20, M["ceil"])
# ------------------------------------------------ envelope
W("west", 0.0, 0.43, -8.0, 0.25); W("east", 17.12, 17.44, -8.0, 0.25)
W("s1", 0.0, 12.80, -8.25, -8.0); W("s2", 13.74, 17.44, -8.25, -8.0); HD("entry", 12.80, 13.74, -8.25, -8.0)
slab("DOOR_entry", 12.802, 13.738, -8.17, -8.13, 0.0, DH - 0.003, M["oak"], part="DOOR_entry", kind="built")
tube("DOOR_entry_handle", [(13.60, -8.128, 0.95), (13.60, -8.09, 0.95), (13.60, -8.09, 1.35), (13.60, -8.128, 1.35)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
for i, (a, b) in enumerate(((0.43, 1.31), (3.83, 5.23), (7.61, 9.75), (12.07, 12.70), (16.05, 17.12))): W(f"n{i}", a, b, -0.10, 0.25)
GL = (("M", 1.31, 3.83, 2, (1,)), ("B2", 5.23, 7.61, 2, (0,)), ("B3", 9.75, 12.07, 2, (1,)), ("L", 12.70, 16.05, 3, (1,)))
for nm, a, b, n, op in GL:
    glaze_x(nm, 0.0, a, b, n, open_bays=op); slab(f"WAL_lin_{nm}", a, b, -0.10, 0.25, GZ, CH, M["wall"])
for nm, a, b in (("M", 0.43, 4.42), ("B2", 4.58, 8.50), ("B3", 8.66, 12.60), ("L", 12.70, 17.12)):
    slab(f"POCKET_{nm}", a, b, -0.32, -0.10, GZ, CH, M["ceil"])
# ------------------------------------------------ interior walls
W("p12", 4.42, 4.58, -4.45, -0.10); W("p23", 8.50, 8.66, -4.45, -0.10); W("p3l", 12.60, 12.70, -4.45, -0.10)
W("ms_a", 3.13, 3.35, -4.55, -4.45); HD("ms", 3.35, 4.35, -4.55, -4.45); W("ms_b", 4.35, 4.58, -4.55, -4.45)
HD("b2s", 4.58, 5.62, -4.55, -4.45); W("b2s", 5.62, 8.66, -4.55, -4.45)
HD("b3s", 8.66, 9.70, -4.55, -4.45); W("b3s", 9.70, 12.70, -4.55, -4.45)
W("wic_e", 3.13, 3.24, -6.10, -4.55)
W("mb_n_a", 0.43, 2.17, -6.20, -6.10); HD("mb", 2.17, 2.92, -6.20, -6.10); W("mb_n_b", 2.92, 3.24, -6.20, -6.10)
W("shaft", 3.24, 3.99, -6.20, -5.55); W("mb_e", 3.99, 4.09, -8.0, -5.55)
W("cs_a", 4.09, 4.65, -5.65, -5.55); HD("b1", 4.65, 5.55, -5.65, -5.55); W("cs_b", 5.55, 5.81, -5.65, -5.55)
W("cs_c", 6.94, 9.10, -5.65, -5.55); HD("mr", 9.10, 9.90, -5.65, -5.55); W("cs_d", 9.90, 11.90, -5.65, -5.55); HD("pw", 11.90, 12.60, -5.65, -5.55)
W("b1_lau", 5.71, 5.81, -6.75, -5.65); W("lau_s", 5.71, 6.94, -6.85, -6.75); W("lau_e", 6.94, 7.04, -7.55, -5.65)
W("duct", 6.94, 8.76, -8.0, -7.55); W("md_s", 7.04, 8.66, -7.55, -7.45)
W("md_e_a", 8.66, 8.76, -6.55, -5.65); HD("md", 8.66, 8.76, -7.35, -6.55); W("md_e_b", 8.66, 8.76, -7.55, -7.35)
W("mr_e", 10.95, 11.05, -8.0, -5.65); W("pw_s", 11.05, 12.60, -7.65, -7.55); W("duct2", 11.05, 12.70, -8.0, -7.65)
W("pw_e", 12.60, 12.70, -7.65, -5.55); W("foy_stub", 14.00, 14.10, -8.0, -7.60)
clad("MB", 0.43, 3.99, -8.0, -6.20, gaps=(("n", 2.17, 2.92),))
clad("B1", 4.09, 5.71, -8.0, -5.65, gaps=(("n", 4.65, 5.55), ("e", -8.0, -6.85)))
clad("B1S", 5.71, 6.94, -8.0, -6.85, gaps=(("w", -8.0, -6.85),))
clad("MD", 7.04, 8.66, -7.45, -5.65, gaps=(("e", -7.35, -6.55),))
clad("PW", 11.05, 12.60, -7.55, -5.65, gaps=(("n", 11.90, 12.60),))
# ------------------------------------------------ balconies (north)
for nm, a, b in (("1", 1.31, 7.61), ("2", 9.75, 16.05)):
    slab(f"BAL_floor{nm}", a, b, 0.06, 1.56, -0.25, -0.05, M["balfloor"]); slab(f"BAL_threshold{nm}", a, b, 0.06, 0.12, -0.05, 0.0, M["frame"])
    slab(f"BAL_wall{nm}w", a - 0.20, a, 0.25, 1.56, -0.25, CH, M["lacquer"]); slab(f"BAL_wall{nm}e", b, b + 0.20, 0.25, 1.56, -0.25, CH, M["lacquer"])
    slab(f"BAL_soffit{nm}", a, b, 0.25, 1.56, CH, CH + 0.25, M["lacquer"])
    slab(f"BAL_glass{nm}", a + 0.002, b - 0.002, 1.505, 1.517, -0.05, 1.04, M["glass"], part=f"BALUSTRADE{nm}")
    slab(f"BAL_rail{nm}", a + 0.002, b - 0.002, 1.495, 1.527, 1.04, 1.08, M["bronze"], part=f"BALUSTRADE{nm}", bev=0.004)
put(asset("outdoor_table_chair_set_01", "BALCONY_set1"), 2.40, 0.80, -0.05 + 0.0005, rot=90)
put(asset("outdoor_table_chair_set_01", "BALCONY_set2"), 14.70, 0.80, -0.05 + 0.0005, rot=90)
put(asset("potted_plant_01", "PLANT_bal1"), 6.95, 0.85, -0.05 + 0.0005); put(asset("potted_plant_01", "PLANT_bal2"), 10.40, 0.85, -0.05 + 0.0005)
for i, (a, b) in enumerate(((0.47, 1.25), (3.88, 4.38), (4.62, 5.18), (7.66, 8.46), (8.70, 9.70), (12.12, 12.56), (12.74, 13.40), (16.10, 17.08))):
    curtain(f"SHEER_{i}", a, b, -0.20, 0.012, GZ - 0.002, M["sheer"])
for i, (x, y) in enumerate([(1.3, -1.2), (3.4, -1.2), (1.3, -3.4), (3.4, -3.4), (1.75, -5.2), (1.2, -7.1), (2.5, -7.3), (5.5, -1.2), (7.5, -1.2), (5.5, -3.3), (7.5, -3.3),
                            (9.6, -1.2), (11.6, -1.2), (9.6, -3.3), (11.6, -3.3), (4.5, -5.0), (7.0, -5.0), (9.5, -5.0), (11.8, -5.0), (4.9, -6.7), (6.3, -7.5),
                            (7.8, -6.8), (9.6, -6.6), (11.8, -6.6), (13.35, -6.4), (13.8, -1.3), (15.5, -1.3), (13.8, -3.3), (15.5, -3.3), (16.0, -7.0), (16.2, -5.3), (6.35, -6.2)]):
    downlight(i, x, y)
# ------------------------------------------------ kitchen (south + east walls) and dining
cut = slab("CUT_sink", 16.60, 16.96, -6.60, -6.20, 0.70, 0.95, M["black"]); cut.hide_render = True; cut.hide_viewport = True; PARTS.pop("CUT_sink")
ke = slab("KIT_carc_e", 16.52, 17.12, -8.0, -5.70, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
ks = slab("KIT_carc_s", 14.10, 16.519, -8.0, -7.40, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
te = slab("KIT_top_e", 16.48, 17.12, -8.0, -5.70, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
ts = slab("KIT_top_s", 14.10, 16.479, -8.0, -7.36, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
for o in (ke, te):
    bo = o.modifiers.new("sink", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; o.modifiers.move(len(o.modifiers) - 1, 0)
slab("KIT_plinth_e", 16.57, 17.12, -8.0, -5.70, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
slab("KIT_plinth_s", 14.10, 16.569, -8.0, -7.45, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
e = [-7.38, -6.95, -6.40, -5.70]
for i in range(3): slab(f"KIT_de{i}", 16.50, 16.519, e[i] + 0.002, e[i + 1] - 0.002, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
e = [14.10, 14.70, 15.30, 15.90, 16.48]
for i in range(4): slab(f"KIT_ds{i}", e[i] + 0.002, e[i + 1] - 0.002, -7.399, -7.38, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_upper", 14.10, 16.48, -8.0, -7.64, 1.50, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
for i in range(4): slab(f"KIT_us{i}", e[i] + 0.002, e[i + 1] - 0.002, -7.639, -7.62, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash_s", 14.10, 16.479, -8.0, -7.992, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_splash_e", 17.112, 17.12, -7.992, -5.70, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_tall", 16.52, 17.12, -5.699, -4.60, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_tall_door", 16.50, 16.519, -5.697, -4.602, 0.02, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_hob", 14.75, 15.35, -7.95, -7.45, 0.90, 0.906, M["blackglass"], bev=0.001, part="KITCHEN", kind="built")
for i, (a, b, c, d2, e2, f) in enumerate([(16.60, 16.96, -6.60, -6.20, 0.70, 0.703), (16.60, 16.603, -6.60, -6.20, 0.703, 0.90), (16.957, 16.96, -6.60, -6.20, 0.703, 0.90),
                                         (16.603, 16.957, -6.60, -6.597, 0.703, 0.90), (16.603, 16.957, -6.203, -6.20, 0.703, 0.90)]):
    slab(f"KIT_sink{i}", a, b, c, d2, e2, f, M["steel"], part="KITCHEN", kind="built")
tube("KIT_tap", [(17.075, -6.40, 0.901), (17.075, -6.40, 1.16), (17.05, -6.40, 1.21), (16.99, -6.40, 1.22), (16.85, -6.40, 1.20), (16.82, -6.40, 1.14)], 0.011, M["bronze"])
slab("DIN_top", 14.55, 15.45, -6.80, -5.00, 0.715, 0.755, M["trav"], bev=0.01, seg=3, part="DIN_table")
for i, yc in enumerate((-6.35, -5.45)): slab(f"DIN_leg{i}", 14.92, 15.08, yc - 0.10, yc + 0.10, 0.001, 0.714, M["bronze"], bev=0.004, part="DIN_table")
for i, (x, y, r) in enumerate([(14.31, -6.35, 90), (14.31, -5.45, 90), (15.69, -6.35, -90), (15.69, -5.45, -90)]):
    put(asset("dining_chair_02", f"DIN_chair{i}"), x, y, 0.001, rot=r)
pa = asset("modern_ceiling_lamp_01", "PENDANT_dining", "pendant", Vector((0, 0, 1))); put(pa, 15.0, -5.9, 0.0)
pa.location.z = CH - 0.001 - bbox(PARTS["PENDANT_dining"]["objs"])[1].z
# ------------------------------------------------ living: sofa on the east wall, TV on the west wall
s = snap(); make_sofa("L", 2.6); place(s, 17.12, -2.68, 180)
slab("RUG_living", 13.90, 16.05, -4.20, -1.45, 0.001, 0.013, M["rug"], bev=0.004, part="RUG_living", kind="floor")
put(asset("modern_coffee_table_01", "COFFEE_table"), 14.95, -2.80, 0.0135, rot=90)
put(asset("ceramic_vase_01", "VASE_coffee"), 14.95, -2.60, bbox(PARTS["COFFEE_table"]["objs"])[1].z + 0.001)
put(asset("mid_century_lounge_chair", "LOUNGE_chair"), 15.10, -0.90, 0.001, rot=0)
put(asset("side_table_tall_01", "SIDE_table"), 16.62, -0.85, 0.001)
put(asset("ceramic_vase_03", "VASE_side"), 16.62, -0.85, bbox(PARTS["SIDE_table"]["objs"])[1].z + 0.001)
put(asset("potted_plant_01", "PLANT_living"), 13.20, -4.05, 0.001)
mco = put(asset("modern_wooden_cabinet", "MEDIA_console"), 13.40, -2.28, 0.001, rot=90)
mco.location.x += (12.70 + 0.016) - bbox(PARTS["MEDIA_console"]["objs"])[0].x; bpy.context.view_layer.update()
slab("TV_living", 12.710, 12.738, -3.00, -1.56, 1.02, 1.84, M["tvscreen"], bev=0.004, part="TV_living", kind="hung", d=Vector((-1, 0, 0)))
art_on_wall(0, "/home/user/v2/art0.png", -2.25, 17.12, "-x"); art_on_wall(1, "/home/user/v2/art1.png", -3.11, 17.12, "-x")
# ------------------------------------------------ master suite
s = snap(); make_bed("M", 1.80, 2.00); place(s, 0.43, -2.00, 180)
slab("TV_master", 4.382, 4.410, -2.65, -1.35, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_master", kind="hung", d=Vector((1, 0, 0)))
wardrobe("ml", 0.43, 1.02, -6.09, -4.30, "+x", 3); wardrobe("mr", 2.45, 3.129, -5.45, -4.30, "-x", 2)
s = snap(); make_vanity("MB", 1.6, 2); place(s, 1.95, -8.0 + 0.010, 0)
s = snap(); make_wc("MB"); place(s, 0.440, -6.95, -90)
slab("GLASS_sh_mb", 2.95, 2.96, -7.99, -7.00, 0.007, 2.05, M["glass"], part="GLASS_sh_mb", kind="floor"); rain("mb", 3.47, -7.55)
# ------------------------------------------------ bedroom 2 and 3
s = snap(); make_bed("B2", 1.80, 2.00); place(s, 8.50, -1.95, 0)
slab("TV_bed2", 4.590, 4.618, -2.60, -1.30, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed2", kind="hung", d=Vector((-1, 0, 0)))
wardrobe("b2", 5.75, 8.499, -4.449, -3.86, "+y", 4)
s = snap(); make_bed("B3", 1.60, 2.00); place(s, 12.60, -2.05, 0)
slab("TV_bed3", 8.670, 8.698, -2.70, -1.40, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed3", kind="hung", d=Vector((-1, 0, 0)))
wardrobe("b3", 9.85, 12.599, -4.449, -3.86, "+y", 4)
# ------------------------------------------------ bath, laundry, maid's room + bath, powder, foyer
s = snap(); make_vanity("B1", 0.7, 1); place(s, 4.100, -6.40, -90)
s = snap(); make_wc("B1"); place(s, 4.90, -8.0 + 0.010, 0)
slab("GLASS_sh_b1", 5.71, 5.72, -7.99, -7.40, 0.007, 2.05, M["glass"], part="GLASS_sh_b1", kind="floor"); rain("b1", 6.33, -7.45)
slab("LAU_washer", 5.95, 6.60, -6.70, -6.06, 0.001, 0.85, M["ceramic"], bev=0.01, part="LAU_washer", kind="floor")
slab("LAU_dryer", 5.95, 6.60, -6.70, -6.06, 0.852, 1.70, M["ceramic"], bev=0.01, part="LAU_dryer", kind="floor")
for i, (z0, z1) in enumerate(((0.25, 0.68), (1.10, 1.53))):
    slab(f"LAU_door{i}", 6.06, 6.49, -6.0595, -6.054, z0, z1, M["blackglass"], part=f"LAU_door{i}", kind="hung", d=Vector((0, -1, 0)))
s = snap(); make_bed("MR", 0.90, 1.90, stands=False); place(s, 10.30, -8.0, -90)
s = snap(); make_vanity("MD", 0.5, 1); place(s, 7.050, -6.95, -90)
s = snap(); make_wc("MD"); place(s, 8.25, -5.65 - 0.010, 180)
slab("GLASS_sh_md", 7.05, 7.60, -6.41, -6.40, 0.007, 2.05, M["glass"], part="GLASS_sh_md", kind="floor"); rain("md", 7.45, -6.00)
s = snap(); make_vanity("PW", 0.6, 1); place(s, 12.590, -6.35, 90)
s = snap(); make_wc("PW"); place(s, 11.45, -7.55 + 0.010, 0)
slab("FOY_console", 12.716, 13.01, -7.40, -6.50, 0.80, 0.84, M["trav"], bev=0.004, part="FOY_console", kind="hung", d=Vector((-1, 0, 0)))
slab("FOY_mirror", 12.706, 12.712, -7.35, -6.55, 1.05, 2.05, M["mirror"], part="FOY_mirror", kind="hung", d=Vector((-1, 0, 0)))

CFG = dict(dir=D, hdr_rot=200, sun=(-48, 0, 25),
    portals=[(2.57, 0.07, 2.52, 0), (6.42, 0.07, 2.38, 0), (10.91, 0.07, 2.32, 0), (14.37, 0.07, 3.35, 0)],
    fills=[(2.4, -2.2, 50), (6.5, -2.2, 50), (10.6, -2.2, 50), (14.9, -2.2, 60), (15.0, -6.3, 50), (8.0, -5.0, 30), (2.2, -7.1, 35), (5.0, -6.8, 25), (9.9, -6.8, 20),
           (7.8, -6.6, 15), (11.8, -6.6, 15), (13.35, -6.8, 20), (1.75, -5.2, 20)],
    cams=[("CAM_living", (13.25, -4.30, 1.40), (16.6, -0.6), 15, 0.03), ("CAM_kitchen", (13.30, -4.50, 1.45), (16.8, -7.9), 16, 0.0),
          ("CAM_master", (4.05, -4.10, 1.42), (0.8, -0.7), 15, 0.03), ("CAM_bed2", (4.95, -4.00, 1.42), (8.3, -0.6), 15, 0.03), ("CAM_bed3", (9.05, -4.00, 1.42), (12.4, -0.6), 15, 0.03)],
    walk_box=(-0.2, 17.6, -8.4, 1.7), entry=(13.27, -7.70),
    rooms={"living": (12.75, 17.05, -4.2, -0.4), "kitchen": (13.5, 16.4, -7.3, -4.6), "foyer": (12.72, 13.98, -7.95, -5.7), "corridor": (3.3, 12.6, -5.5, -4.6),
           "master": (0.5, 4.38, -4.3, -0.4), "wic_m": (1.03, 2.44, -6.05, -4.56), "master_bath": (0.45, 3.97, -7.98, -6.22), "bed2": (4.6, 8.48, -3.8, -0.4),
           "bed3": (8.68, 12.58, -3.8, -0.4), "bath": (4.11, 5.69, -7.98, -5.67), "maid_room": (8.77, 10.94, -7.98, -5.67), "maid_bath": (7.06, 8.64, -7.43, -5.67),
           "powder": (11.07, 12.58, -7.53, -5.67), "balcony1": (1.35, 7.55, 0.15, 1.45), "balcony2": (9.8, 16.0, 0.15, 1.45)})
exec(open("/home/user/u/lib_tail.py").read())
finish(CFG)
