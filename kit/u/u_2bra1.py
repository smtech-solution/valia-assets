# Valia 2BR Type-A1 (Emaar plan page 7). Metres: x east, y north (origin = top-left of the plan's wall trace). Glazing on the east (x=13.25).
exec(open("/home/user/u/lib_head.py").read()); exec(open("/home/user/u/art.py").read())
D = "/home/user/u/2bra1"
def W(n, x0, x1, y0, y1, m=None): return slab(f"WAL_{n}", x0, x1, y0, y1, 0, CH, m or M["wall"])
def HD(n, x0, x1, y0, y1): return slab(f"WAL_hdr_{n}", x0, x1, y0, y1, DH, CH, M["wall"])
# ------------------------------------------------ floors, ceilings
slab("FLR_a", 4.12, 13.31, -9.25, -0.30, -0.20, 0.0, M["floor"])
slab("FLR_b", 0.02, 4.12, -9.25, -1.45, -0.20, 0.0, M["floor"])
for n, a, b, c, d in (("bm", 0.22, 3.27, -9.0, -6.95), ("pw", 3.5, 5.16, -8.0, -6.42), ("b2", 7.0, 9.82, -9.0, -7.02)):
    slab(f"FLR_{n}", a, b, c, d, 0.0, 0.006, M["bathfloor"])
slab("CEIL_a", 4.12, 13.45, -9.25, -0.30, CH, CH + 0.20, M["ceil"])
slab("CEIL_b", 0.02, 4.12, -9.25, -1.45, CH, CH + 0.20, M["ceil"])
# ------------------------------------------------ envelope
W("west", 0.02, 0.22, -9.0, -1.45)
W("s1", 0.02, 5.60, -9.25, -9.0); W("s2", 6.50, 13.15, -9.25, -9.0); HD("entry", 5.60, 6.50, -9.25, -9.0)
slab("DOOR_entry", 5.602, 6.498, -9.17, -9.13, 0.0, DH - 0.003, M["oak"], part="DOOR_entry", kind="built")
tube("DOOR_entry_handle", [(6.35, -9.128, 0.95), (6.35, -9.09, 0.95), (6.35, -9.09, 1.35), (6.35, -9.128, 1.35)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
W("mk", 4.12, 4.29, -5.14, -0.30); W("nk", 4.29, 8.29, -0.51, -0.30); W("nl", 8.29, 12.35, -0.91, -0.30)
W("cne", 13.15, 13.45, -0.55, -0.30); W("pier", 13.15, 13.45, -5.15, -4.95); W("pse", 13.15, 13.45, -9.25, -8.90)
slab("WAL_lin_L", 13.15, 13.45, -4.95, -0.55, GZ, CH, M["wall"]); slab("WAL_lin_B", 13.15, 13.45, -8.90, -5.15, GZ, CH, M["wall"])
slab("WAL_lin_N", 12.35, 13.15, -0.55, -0.30, GZ, CH, M["wall"])
glaze_y("L", 13.25, -4.95, -0.55, 3, open_bays=(1,)); glaze_y("B", 13.25, -8.90, -5.15, 3, open_bays=(1,))
glaze_x("M", -1.55, 0.22, 4.12, 3); glaze_x("N", -0.45, 12.35, 13.15, 1)
slab("POCKET_L", 12.93, 13.15, -4.95, -0.55, GZ, CH, M["ceil"]); slab("POCKET_B", 12.93, 13.15, -8.90, -5.15, GZ, CH, M["ceil"])
slab("POCKET_M", 0.22, 4.12, -1.87, -1.40, GZ, CH, M["ceil"])
# ------------------------------------------------ interior walls (doorways open, headers above)
W("wic_n1", 0.22, 1.00, -5.05, -4.95); HD("wic", 1.00, 2.10, -5.05, -4.95); W("wic_n2", 2.10, 2.75, -5.05, -4.95)
W("mbs_a", 2.85, 3.05, -5.05, -4.95); HD("mbs", 3.05, 4.05, -5.05, -4.95); W("mbs_b", 4.05, 4.12, -5.05, -4.95)
W("wic_e", 2.75, 2.85, -6.95, -4.95)
W("mb_n", 0.22, 2.05, -6.95, -6.85); HD("mb", 2.05, 2.75, -6.95, -6.85)
W("mb_e", 3.27, 3.50, -9.0, -6.95); W("shaft1", 2.85, 3.50, -6.95, -6.33)
W("pw_n", 3.50, 5.26, -6.42, -6.33); W("pw_e1", 5.16, 5.26, -6.85, -6.42); HD("pw", 5.16, 5.26, -7.65, -6.85); W("pw_e2", 5.16, 5.26, -8.10, -7.65)
W("pw_s", 3.50, 5.16, -8.10, -8.0); W("store", 3.50, 5.26, -9.0, -8.10)
W("lau_n", 4.29, 5.24, -4.30, -4.19); W("lau_e", 5.14, 5.24, -5.14, -4.30)
W("fe", 6.92, 7.00, -9.0, -6.95)
W("w2a", 6.92, 7.00, -5.85, -5.11); HD("w2", 6.92, 7.00, -6.80, -5.85); W("w2b", 6.92, 7.00, -6.95, -6.80)
W("lb", 6.92, 13.15, -5.11, -5.0)
W("b2n_a", 7.00, 8.10, -7.02, -6.93); HD("b2", 8.10, 9.10, -7.02, -6.93); W("b2n_b", 9.10, 9.82, -7.02, -6.93)
W("b2e", 9.82, 9.91, -9.0, -6.93)
slab("WAL_duct2", 7.008, 7.90, -7.75, -7.028, 0.006, CH, M["bathwall"])
clad("MB", 0.22, 3.27, -9.0, -6.95, gaps=(("n", 2.05, 2.75),))
clad("PW", 3.50, 5.16, -8.0, -6.42, gaps=(("e", -7.65, -6.85),))
clad("B2", 7.00, 9.82, -9.0, -7.02, gaps=(("n", 8.10, 9.10),))
# ------------------------------------------------ balcony (east, full length)
slab("BAL_floor", 13.31, 14.91, -8.90, -0.55, -0.25, -0.05, M["balfloor"])
slab("BAL_threshold", 13.31, 13.37, -8.90, -0.55, -0.05, 0.0, M["frame"])
slab("BAL_wall_n", 13.45, 14.91, -0.55, -0.35, -0.25, CH, M["lacquer"]); slab("BAL_wall_s", 13.45, 14.91, -9.10, -8.90, -0.25, CH, M["lacquer"])
slab("BAL_soffit", 13.45, 14.91, -8.90, -0.55, CH, CH + 0.25, M["lacquer"])
slab("BAL_glass", 14.855, 14.867, -8.898, -0.552, -0.05, 1.04, M["glass"], part="BALUSTRADE")
slab("BAL_rail", 14.845, 14.877, -8.898, -0.552, 1.04, 1.08, M["bronze"], part="BALUSTRADE", bev=0.004)
put(asset("outdoor_table_chair_set_01", "BALCONY_set"), 14.10, -2.40, -0.05 + 0.0005, rot=0)
put(asset("potted_plant_01", "PLANT_bal_n"), 14.40, -1.00, -0.05 + 0.0005); put(asset("potted_plant_01", "PLANT_bal_s"), 14.40, -8.40, -0.05 + 0.0005)
# sheers + downlights
sheer_y("SHEER_l1", 13.05, -1.30, -0.60); sheer_y("SHEER_l2", 13.05, -4.90, -4.20)
sheer_y("SHEER_b1", 13.05, -5.85, -5.20); sheer_y("SHEER_b2", 13.05, -8.85, -8.15)
curtain("SHEER_m1", 0.26, 0.95, -1.75, 0.012, GZ - 0.002, M["sheer"]); curtain("SHEER_m2", 3.40, 4.08, -1.75, 0.012, GZ - 0.002, M["sheer"])
for i, (x, y) in enumerate([(9.5, -2.2), (11.8, -2.2), (9.5, -4.0), (11.8, -4.0), (5.6, -2.0), (5.6, -3.8), (4.0, -5.7), (6.0, -5.7),
                            (6.05, -7.3), (6.05, -8.4), (1.3, -2.2), (3.3, -2.2), (3.3, -4.4), (1.55, -5.6), (1.55, -6.4), (1.0, -7.7),
                            (1.7, -8.3), (4.4, -7.2), (8.6, -7.6), (8.9, -8.5), (8.4, -6.3), (10.6, -6.0), (12.4, -6.0), (12.3, -7.4), (4.7, -4.7)]):
    downlight(i, x, y)
# ------------------------------------------------ kitchen (L on the west + north walls) and dining
cut = slab("CUT_sink", 6.20, 6.60, -0.98, -0.62, 0.70, 0.95, M["black"]); cut.hide_render = True; cut.hide_viewport = True; PARTS.pop("CUT_sink")
kw = slab("KIT_carc_w", 4.29, 4.89, -4.00, -1.111, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
kn = slab("KIT_carc_n", 4.29, 7.45, -1.11, -0.512, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
tw = slab("KIT_top_w", 4.29, 4.93, -4.00, -1.151, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
tn = slab("KIT_top_n", 4.29, 7.45, -1.15, -0.512, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
for o in (kn, tn):
    bo = o.modifiers.new("sink", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; o.modifiers.move(len(o.modifiers) - 1, 0)
slab("KIT_plinth_w", 4.29, 4.84, -4.00, -1.111, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
slab("KIT_plinth_n", 4.29, 7.45, -1.06, -0.512, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
ys = [-4.0, -3.30, -2.60, -1.90, -1.13]
for i in range(4): slab(f"KIT_dw{i}", 4.891, 4.91, ys[i] + 0.002, ys[i + 1] - 0.002, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
xs = [4.93, 5.55, 6.17, 6.80, 7.45]
for i in range(4): slab(f"KIT_dn{i}", xs[i] + 0.002, xs[i + 1] - 0.002, -1.13, -1.111, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_upper", 4.29, 7.45, -0.87, -0.512, 1.50, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
for i in range(4): slab(f"KIT_un{i}", xs[i] + 0.002, xs[i + 1] - 0.002, -0.889, -0.871, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_un_c", 4.29, 4.928, -0.889, -0.871, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash_n", 4.298, 7.45, -0.519, -0.512, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_splash_w", 4.29, 4.298, -4.00, -0.519, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_tall", 7.46, 8.18, -1.11, -0.512, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_tall_door", 7.462, 8.178, -1.13, -1.111, 0.02, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_hob", 4.38, 4.86, -2.97, -2.37, 0.90, 0.906, M["blackglass"], bev=0.001, part="KITCHEN", kind="built")
for i, (a, b, c, d2, e, f) in enumerate([(6.20, 6.60, -0.98, -0.62, 0.70, 0.703), (6.20, 6.203, -0.98, -0.62, 0.703, 0.90), (6.597, 6.60, -0.98, -0.62, 0.703, 0.90),
                                        (6.203, 6.597, -0.98, -0.977, 0.703, 0.90), (6.203, 6.597, -0.623, -0.62, 0.703, 0.90)]):
    slab(f"KIT_sink{i}", a, b, c, d2, e, f, M["steel"], part="KITCHEN", kind="built")
tube("KIT_tap", [(6.40, -0.575, 0.901), (6.40, -0.575, 1.16), (6.40, -0.60, 1.21), (6.40, -0.66, 1.22), (6.40, -0.80, 1.20), (6.40, -0.83, 1.14)], 0.011, M["bronze"])
# dining: travertine table on two bronze pedestals, 4 chairs, pendant
slab("DIN_top", 6.48, 7.38, -3.98, -1.98, 0.715, 0.755, M["trav"], bev=0.01, seg=3, part="DIN_table")
for i, yc in enumerate((-3.45, -2.51)):
    slab(f"DIN_leg{i}", 6.85, 7.01, yc - 0.10, yc + 0.10, 0.001, 0.714, M["bronze"], bev=0.004, part="DIN_table")
for i, (x, y, r) in enumerate([(6.24, -3.45, 90), (6.24, -2.51, 90), (7.62, -3.45, -90), (7.62, -2.51, -90)]):
    put(asset("dining_chair_02", f"DIN_chair{i}"), x, y, 0.001, rot=r)
pa = asset("modern_ceiling_lamp_01", "PENDANT_dining", "pendant", Vector((0, 0, 1))); put(pa, 6.93, -2.98, 0.0)
pa.location.z = CH - 0.001 - bbox(PARTS["PENDANT_dining"]["objs"])[1].z
# ------------------------------------------------ living: sofa on the north wall facing the TV on the south wall
s = snap(); make_sofa("L", 2.8); place(s, 10.63, -0.91, -90)
slab("RUG_living", 8.95, 11.95, -4.30, -2.02, 0.001, 0.013, M["rug"], bev=0.004, part="RUG_living", kind="floor")
put(asset("modern_coffee_table_01", "COFFEE_table"), 10.63, -3.05, 0.0135)
put(asset("ceramic_vase_01", "VASE_coffee"), 10.55, -3.25, bbox(PARTS["COFFEE_table"]["objs"])[1].z + 0.001)
put(asset("mid_century_lounge_chair", "LOUNGE_chair"), 12.58, -3.10, 0.001, rot=-90)
put(asset("side_table_tall_01", "SIDE_table"), 12.55, -1.40, 0.001)
put(asset("ceramic_vase_03", "VASE_side"), 12.55, -1.40, bbox(PARTS["SIDE_table"]["objs"])[1].z + 0.001)
put(asset("potted_plant_01", "PLANT_living"), 8.75, -1.45, 0.001)
mco = put(asset("modern_wooden_cabinet", "MEDIA_console"), 10.90, -4.30, 0.001, rot=180)
mco.location.y += (-5.0 + 0.016) - bbox(PARTS["MEDIA_console"]["objs"])[0].y; bpy.context.view_layer.update()
mc = bbox(PARTS["MEDIA_console"]["objs"])[1].z
put(asset("ceramic_vase_01", "VASE_console"), 10.10, -4.80, mc + 0.001, s=0.8); put(asset("potted_plant_02", "PLANT_console"), 11.75, -4.80, mc + 0.001, s=0.55)
slab("TV_living", 10.17, 11.63, -4.990, -4.962, 1.02, 1.84, M["tvscreen"], bev=0.004, part="TV_living", kind="hung", d=Vector((0, -1, 0)))
art_on_wall(0, "/home/user/v2/art0.png", 10.18, -0.91, "-y"); art_on_wall(1, "/home/user/v2/art1.png", 11.08, -0.91, "-y")
# ------------------------------------------------ master suite (bed on the west wall, TV on the east wall, walk-in wardrobe, bath)
s = snap(); make_bed("M", 1.80, 2.00); place(s, 0.22, -3.37, 180)
slab("TV_master", 4.082, 4.110, -4.00, -2.74, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_master", kind="hung", d=Vector((1, 0, 0)))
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
wardrobe("ml", 0.22, 0.80, -6.75, -5.06, "+x", 3); wardrobe("mr", 2.17, 2.749, -6.20, -5.06, "-x", 2)
s = snap(); make_vanity("MB", 1.5, 2); place(s, 1.30, -9.0 + 0.010, 0)
s = snap(); make_wc("MB"); place(s, 0.230, -7.45, -90)
slab("GLASS_sh_mb", 2.30, 2.31, -8.990, -7.95, 0.007, 2.05, M["glass"], part="GLASS_sh_mb", kind="floor")
lathe("RAIN_mb", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (2.79, -8.45, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)
# powder room
s = snap(); make_vanity("PW", 0.6, 1); place(s, 3.510, -6.85, -90)
s = snap(); make_wc("PW"); place(s, 3.510, -7.62, -90)
# ------------------------------------------------ bedroom 2 (bed on the south wall), walk-in wardrobe 2, bath 2
s = snap(); make_bed("B", 1.60, 2.00); place(s, 11.45, -9.0, -90)
slab("TV_bed2", 10.80, 12.10, -5.148, -5.120, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed2", kind="hung", d=Vector((0, 1, 0)))
wardrobe("w2", 7.00, 9.85, -5.69, -5.111, "-y", 4)
s = snap(); make_vanity("B2", 0.8, 1); place(s, 9.810, -7.55, 90)
s = snap(); make_wc("B2"); place(s, 9.810, -8.55, 90)
slab("GLASS_sh_b2", 7.95, 7.96, -8.990, -8.00, 0.007, 2.05, M["glass"], part="GLASS_sh_b2", kind="floor")
lathe("RAIN_b2", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (7.47, -8.40, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)
# ------------------------------------------------ laundry, foyer
slab("LAU_washer", 4.34, 4.99, -4.95, -4.31, 0.001, 0.85, M["ceramic"], bev=0.01, part="LAU_washer", kind="floor")
slab("LAU_dryer", 4.34, 4.99, -4.95, -4.31, 0.852, 1.70, M["ceramic"], bev=0.01, part="LAU_dryer", kind="floor")
for i, (z0, z1) in enumerate(((0.25, 0.68), (1.10, 1.53))):
    slab(f"LAU_door{i}", 4.45, 4.88, -4.956, -4.9505, z0, z1, M["blackglass"], part=f"LAU_door{i}", kind="hung", d=Vector((0, 1, 0)))
slab("FOY_console", 6.62, 6.914, -8.30, -7.40, 0.80, 0.84, M["trav"], bev=0.004, part="FOY_console", kind="hung", d=Vector((1, 0, 0)))
slab("FOY_mirror", 6.908, 6.914, -8.25, -7.45, 1.05, 2.05, M["mirror"], part="FOY_mirror", kind="hung", d=Vector((1, 0, 0)))

CFG = dict(dir=D, hdr_rot=110, sun=(-48, 0, -65),
    portals=[(13.32, -2.75, 4.4, -90), (13.32, -7.03, 3.75, -90), (2.17, -1.47, 3.9, 0), (12.75, -0.37, 0.8, 0)],
    fills=[(10.6, -3.0, 60), (6.0, -2.8, 50), (2.2, -3.3, 50), (11.4, -7.0, 50), (5.0, -5.7, 25), (6.05, -7.8, 25), (1.6, -8.0, 35), (8.4, -8.0, 35),
           (4.3, -7.2, 15), (1.55, -5.9, 20), (8.4, -6.0, 20)],
    cams=[("CAM_living", (7.6, -4.6, 1.40), (12.8, -1.2), 15, 0.03), ("CAM_kitchen", (9.6, -3.7, 1.45), (4.6, -0.8), 16, 0.0),
          ("CAM_bed", (10.3, -5.5, 1.42), (12.6, -8.8), 15, 0.03), ("CAM_master", (3.85, -1.85, 1.42), (0.6, -4.4), 15, 0.03)],
    walk_box=(-0.2, 15.1, -9.4, -0.2), entry=(6.05, -8.60),
    rooms={"living": (8.3, 13.2, -4.95, -0.95), "kitchen": (4.3, 8.2, -4.9, -0.55), "master": (0.25, 4.1, -4.94, -1.6), "wic_m": (0.82, 2.15, -6.8, -5.06),
           "master_bath": (0.25, 3.25, -8.98, -6.96), "corridor": (2.86, 6.9, -6.32, -5.06), "powder": (3.52, 5.15, -7.98, -6.43), "foyer": (5.27, 6.9, -8.98, -6.34),
           "wic2": (7.01, 9.9, -6.92, -5.72), "bath2": (7.01, 9.81, -8.98, -7.03), "bedroom2": (9.92, 13.2, -8.98, -5.12), "balcony": (13.4, 14.85, -8.85, -0.6)})
exec(open("/home/user/u/lib_tail.py").read())
finish(CFG)
