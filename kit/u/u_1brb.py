# Valia 1BR Type-B (Emaar plan page 6). Metres: x east, y north; north facade glazing at y=0 under two balconies.
exec(open("/home/user/u/lib_head.py").read()); exec(open("/home/user/u/art.py").read())
D = "/home/user/u/1brb"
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
slab("FLR_a", 0.0, 8.30, -8.08, 0.06, -0.20, 0.0, M["floor"])
slab("FLR_bath", 0.58, 2.36, -7.83, -4.85, 0.0, 0.006, M["bathfloor"])
slab("CEIL", 0.0, 8.30, -8.08, 0.25, CH, CH + 0.20, M["ceil"])
# ------------------------------------------------ envelope
W("west", 0.0, 0.58, -7.83, 0.25); W("east", 8.13, 8.30, -7.83, 0.25)
W("s1", 0.0, 4.60, -8.08, -7.83); W("s2", 5.50, 8.30, -8.08, -7.83); HD("entry", 4.60, 5.50, -8.08, -7.83)
slab("DOOR_entry", 4.602, 5.498, -8.00, -7.96, 0.0, DH - 0.003, M["oak"], part="DOOR_entry", kind="built")
tube("DOOR_entry_handle", [(5.36, -7.958, 0.95), (5.36, -7.92, 0.95), (5.36, -7.92, 1.35), (5.36, -7.958, 1.35)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
for i, (a, b) in enumerate(((0.58, 1.27), (3.76, 4.43), (7.45, 8.13))): W(f"n{i}", a, b, -0.10, 0.25)
for nm, a, b, n, op in (("B", 1.27, 3.76, 2, (1,)), ("L", 4.43, 7.45, 2, (0,))):
    glaze_x(nm, 0.0, a, b, n, open_bays=op); slab(f"WAL_lin_{nm}", a, b, -0.10, 0.25, GZ, CH, M["wall"])
for nm, a, b in (("B", 0.58, 4.34), ("L", 4.43, 8.13)): slab(f"POCKET_{nm}", a, b, -0.32, -0.10, GZ, CH, M["ceil"])
# ------------------------------------------------ interior walls
W("p1", 4.34, 4.43, -4.85, -0.10)
W("bs_a", 0.58, 3.20, -4.85, -4.75); HD("bed", 3.20, 4.25, -4.85, -4.75); W("bs_b", 4.25, 4.34, -4.85, -4.75)
W("ba_e_a", 2.36, 2.46, -4.95, -4.85); HD("bath", 2.36, 2.46, -5.85, -4.95); W("ba_e_b", 2.36, 2.46, -7.83, -5.85)
W("lau_s", 2.46, 3.90, -7.00, -6.90); W("lau_e", 3.90, 4.03, -7.83, -6.04); W("duct", 2.46, 3.90, -7.83, -7.00)
slab("WAL_bath_duct", 0.588, 1.00, -7.822, -6.95, 0.006, CH, M["bathwall"])
clad("BA", 0.58, 2.36, -7.83, -4.85, gaps=(("e", -5.85, -4.95),))
# ------------------------------------------------ balcony
slab("BAL_floor", 1.27, 7.57, 0.06, 1.56, -0.25, -0.05, M["balfloor"]); slab("BAL_threshold", 1.27, 7.57, 0.06, 0.12, -0.05, 0.0, M["frame"])
slab("BAL_wall_w", 1.07, 1.27, 0.25, 1.56, -0.25, CH, M["lacquer"]); slab("BAL_wall_e", 7.57, 7.77, 0.25, 1.56, -0.25, CH, M["lacquer"])
slab("BAL_soffit", 1.27, 7.57, 0.25, 1.56, CH, CH + 0.25, M["lacquer"])
slab("BAL_glass", 1.272, 7.568, 1.505, 1.517, -0.05, 1.04, M["glass"], part="BALUSTRADE")
slab("BAL_rail", 1.272, 7.568, 1.495, 1.527, 1.04, 1.08, M["bronze"], part="BALUSTRADE", bev=0.004)
put(asset("outdoor_table_chair_set_01", "BALCONY_set"), 6.60, 0.80, -0.05 + 0.0005, rot=90)
put(asset("potted_plant_01", "PLANT_bal"), 1.90, 0.85, -0.05 + 0.0005)
for i, (a, b) in enumerate(((0.62, 1.22), (3.80, 4.30), (4.47, 5.10), (7.50, 8.09))): curtain(f"SHEER_{i}", a, b, -0.20, 0.012, GZ - 0.002, M["sheer"])
for i, (x, y) in enumerate([(1.4, -1.2), (3.4, -1.2), (1.4, -3.4), (3.4, -3.4), (5.4, -1.2), (7.3, -1.2), (5.4, -3.6), (7.3, -3.6), (3.4, -5.4),
                            (1.5, -5.6), (1.5, -7.2), (5.0, -6.6), (6.3, -6.1), (7.2, -7.0), (3.2, -6.5)]):
    downlight(i, x, y)
# ------------------------------------------------ kitchen (east + south walls) and dining
cut = slab("CUT_sink", 7.68, 8.04, -6.33, -5.93, 0.70, 0.95, M["black"]); cut.hide_render = True; cut.hide_viewport = True; PARTS.pop("CUT_sink")
ke = slab("KIT_carc_e", 7.53, 8.13, -7.83, -5.60, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
ks = slab("KIT_carc_s", 5.90, 7.529, -7.83, -7.23, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
te = slab("KIT_top_e", 7.49, 8.13, -7.83, -5.60, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
ts = slab("KIT_top_s", 5.90, 7.489, -7.83, -7.19, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
for o in (ke, te):
    bo = o.modifiers.new("sink", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; o.modifiers.move(len(o.modifiers) - 1, 0)
slab("KIT_plinth_e", 7.58, 8.13, -7.83, -5.60, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
slab("KIT_plinth_s", 5.90, 7.579, -7.83, -7.28, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
e = [-7.21, -6.60, -6.10, -5.60]
for i in range(3): slab(f"KIT_de{i}", 7.51, 7.529, e[i] + 0.002, e[i + 1] - 0.002, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
e = [5.90, 6.43, 6.96, 7.49]
for i in range(3): slab(f"KIT_ds{i}", e[i] + 0.002, e[i + 1] - 0.002, -7.229, -7.21, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_upper", 5.90, 7.489, -7.83, -7.47, 1.50, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
for i in range(3): slab(f"KIT_us{i}", e[i] + 0.002, e[i + 1] - 0.002, -7.469, -7.45, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash_s", 5.90, 7.489, -7.83, -7.822, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_splash_e", 8.122, 8.13, -7.822, -5.60, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_tall", 7.53, 8.13, -5.599, -4.77, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_tall_door", 7.51, 7.529, -5.597, -4.772, 0.02, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_hob", 6.42, 7.02, -7.78, -7.28, 0.90, 0.906, M["blackglass"], bev=0.001, part="KITCHEN", kind="built")
for i, (a, b, c, d2, e2, f) in enumerate([(7.68, 8.04, -6.33, -5.93, 0.70, 0.703), (7.68, 7.683, -6.33, -5.93, 0.703, 0.90), (8.037, 8.04, -6.33, -5.93, 0.703, 0.90),
                                         (7.683, 8.037, -6.33, -6.327, 0.703, 0.90), (7.683, 8.037, -5.933, -5.93, 0.703, 0.90)]):
    slab(f"KIT_sink{i}", a, b, c, d2, e2, f, M["steel"], part="KITCHEN", kind="built")
tube("KIT_tap", [(8.085, -6.13, 0.901), (8.085, -6.13, 1.16), (8.06, -6.13, 1.21), (8.00, -6.13, 1.22), (7.86, -6.13, 1.20), (7.83, -6.13, 1.14)], 0.011, M["bronze"])
DX, DY = 6.30, -6.05
lathe("DIN_top", [(0, 0.715), (0.48, 0.715), (0.50, 0.725), (0.50, 0.745), (0.48, 0.755), (0, 0.755)], (DX, DY, 0), M["trav"], 96, part="DIN_table")
lathe("DIN_base", [(0, 0.001), (0.25, 0.001), (0.26, 0.02), (0.09, 0.10), (0.07, 0.68), (0.13, 0.712), (0, 0.712)], (DX, DY, 0), M["bronze"], 96, part="DIN_table")
for i, a in enumerate((0, 180)):
    r = math.radians(a); put(asset("dining_chair_02", f"DIN_chair{i}"), DX + 0.72 * math.cos(r), DY + 0.72 * math.sin(r), 0.001, rot=a - 90)
pa = asset("modern_ceiling_lamp_01", "PENDANT_dining", "pendant", Vector((0, 0, 1))); put(pa, DX, DY, 0.0)
pa.location.z = CH - 0.001 - bbox(PARTS["PENDANT_dining"]["objs"])[1].z
# ------------------------------------------------ living: sofa on the east wall, TV on the partition
s = snap(); make_sofa("L", 2.6); place(s, 8.13, -2.37, 180)
slab("RUG_living", 5.00, 7.05, -4.30, -1.85, 0.001, 0.013, M["rug"], bev=0.004, part="RUG_living", kind="floor")
put(asset("modern_coffee_table_01", "COFFEE_table"), 6.25, -2.75, 0.0135, rot=90)
put(asset("ceramic_vase_01", "VASE_coffee"), 6.25, -2.55, bbox(PARTS["COFFEE_table"]["objs"])[1].z + 0.001)
put(asset("mid_century_lounge_chair", "LOUNGE_chair"), 5.60, -1.10, 0.001, rot=20)
put(asset("side_table_tall_01", "SIDE_table"), 7.65, -0.70, 0.001)
put(asset("ceramic_vase_03", "VASE_side"), 7.65, -0.70, bbox(PARTS["SIDE_table"]["objs"])[1].z + 0.001)
mco = put(asset("modern_wooden_cabinet", "MEDIA_console"), 5.0, -2.30, 0.001, rot=90)
mco.location.x += (4.43 + 0.016) - bbox(PARTS["MEDIA_console"]["objs"])[0].x; bpy.context.view_layer.update()
slab("TV_living", 4.440, 4.468, -3.05, -1.60, 1.02, 1.84, M["tvscreen"], bev=0.004, part="TV_living", kind="hung", d=Vector((-1, 0, 0)))
art_on_wall(0, "/home/user/v2/art0.png", -1.92, 8.13, "-x"); art_on_wall(1, "/home/user/v2/art1.png", -2.82, 8.13, "-x")
# ------------------------------------------------ bedroom (bed on the west wall, TV on the partition, wardrobe on the south wall)
s = snap(); make_bed("B", 1.80, 2.00); place(s, 0.58, -1.87, 180)
slab("TV_bed", 4.302, 4.330, -2.55, -1.25, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed", kind="hung", d=Vector((1, 0, 0)))
wardrobe("b", 0.58, 3.04, -4.749, -4.15, "+y", 4)
# ------------------------------------------------ bath, laundry, foyer
s = snap(); make_vanity("BA", 0.7, 1); place(s, 0.590, -5.30, -90)
s = snap(); make_wc("BA"); place(s, 0.590, -6.30, -90)
slab("GLASS_sh_ba", 1.65, 2.35, -6.96, -6.95, 0.007, 2.05, M["glass"], part="GLASS_sh_ba", kind="floor"); rain("ba", 1.68, -7.40)
slab("LAU_washer", 2.70, 3.35, -6.89, -6.25, 0.001, 0.85, M["ceramic"], bev=0.01, part="LAU_washer", kind="floor")
slab("LAU_dryer", 2.70, 3.35, -6.89, -6.25, 0.852, 1.70, M["ceramic"], bev=0.01, part="LAU_dryer", kind="floor")
for i, (z0, z1) in enumerate(((0.25, 0.68), (1.10, 1.53))):
    slab(f"LAU_door{i}", 2.81, 3.24, -6.2495, -6.244, z0, z1, M["blackglass"], part=f"LAU_door{i}", kind="hung", d=Vector((0, -1, 0)))
slab("FOY_console", 4.046, 4.34, -7.50, -6.70, 0.80, 0.84, M["trav"], bev=0.004, part="FOY_console", kind="hung", d=Vector((-1, 0, 0)))
slab("FOY_mirror", 4.036, 4.042, -7.45, -6.75, 1.05, 2.05, M["mirror"], part="FOY_mirror", kind="hung", d=Vector((-1, 0, 0)))

CFG = dict(dir=D, hdr_rot=200, sun=(-48, 0, 25),
    portals=[(2.52, 0.07, 2.49, 0), (5.94, 0.07, 3.02, 0)],
    fills=[(2.4, -2.2, 55), (6.3, -2.3, 60), (6.4, -6.4, 45), (1.5, -6.3, 35), (3.4, -5.4, 20), (4.9, -6.8, 20)],
    cams=[("CAM_living", (4.80, -4.60, 1.40), (7.9, -0.6), 15, 0.03), ("CAM_kitchen", (4.80, -4.90, 1.45), (7.9, -7.6), 16, 0.0),
          ("CAM_bed", (3.90, -3.90, 1.42), (0.8, -0.6), 15, 0.03)],
    walk_box=(-0.2, 8.5, -8.2, 1.7), entry=(5.05, -7.50),
    rooms={"living": (4.5, 8.0, -4.6, -0.4), "kitchen": (4.5, 7.4, -7.1, -4.8), "foyer": (4.1, 5.8, -7.8, -6.1), "corridor": (2.5, 4.3, -5.9, -4.9),
           "bedroom": (0.65, 4.3, -4.1, -0.4), "bath": (0.6, 2.34, -6.9, -4.88), "balcony": (1.3, 7.5, 0.15, 1.45)})
exec(open("/home/user/u/lib_tail.py").read())
finish(CFG)
