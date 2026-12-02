# Valia 3BR Type-C1 (Emaar plan page 11, unit 05). Metres: x east, y north (origin = top-left of the 144-dpi page crop, 178 px/m).
# Main balcony on the west (x 1.70-3.26), master balcony on the west of the master suite; entry from the south into the foyer.
exec(open("/home/user/u/lib_head.py").read()); exec(open("/home/user/u/art.py").read())
D = "/home/user/u/3brc1"
def W(n, x0, x1, y0, y1, m=None): return slab(f"WAL_{n}", x0, x1, y0, y1, 0, CH, m or M["wall"])
def HD(n, x0, x1, y0, y1): return slab(f"WAL_hdr_{n}", x0, x1, y0, y1, DH, CH, M["wall"])
def LN(n, x0, x1, y0, y1): return slab(f"WAL_lin_{n}", x0, x1, y0, y1, GZ, CH, M["wall"])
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
def drop(names):
    for n in names:
        p = PARTS.pop(n, None)
        if p:
            for o in p["objs"]: bpy.data.objects.remove(o, do_unlink=True)
        r = bpy.data.objects.get(n)
        if r: bpy.data.objects.remove(r, do_unlink=True)
# ------------------------------------------------ floors, ceilings (abutting, never overlapping)
FL = [("a", 3.26, 8.20, -9.10, -0.83), ("b", 8.20, 11.86, -9.10, -0.83), ("c", 11.86, 16.16, -9.51, -1.86),
      ("d", 8.70, 11.86, -11.10, -9.10), ("e", 1.20, 8.70, -13.69, -9.10), ("f", 8.70, 9.44, -13.69, -11.10)]
for n, a, b, c, d in FL:
    slab(f"FLR_{n}", a, b, c, d, -0.20, 0.0, M["floor"]); slab(f"CEIL_{n}", a, b, c, d, CH, CH + 0.20, M["ceil"])
for n, a, b, c, d in (("bt", 7.66, 10.47, -6.54, -4.94), ("pw", 7.66, 10.47, -7.73, -6.63), ("mb", 6.11, 9.03, -13.48, -11.70), ("db", 13.10, 15.64, -9.03, -7.93)):
    slab(f"FLR_{n}", a, b, c, d, 0.003, 0.006, M["bathfloor"])
# ------------------------------------------------ envelope: west glazing to the main balcony, north glazing (kitchen corner, bedroom 2, bedroom 3)
W("kcorner", 3.26, 3.46, -0.99, -0.79)
glaze_y("W", 3.36, -8.36, -0.99, 5, open_bays=(2,)); LN("W", 3.26, 3.42, -8.36, -0.99)
glaze_x("KN", -0.89, 3.46, 4.33, 1); LN("KN", 3.46, 4.33, -0.99, -0.83)
W("n_k", 4.33, 8.81, -0.99, -0.79)
glaze_x("B2", -0.89, 8.81, 11.21, 2); LN("B2", 8.81, 11.21, -0.99, -0.83)
W("n_b2", 11.21, 11.82, -0.99, -0.79)
W("b23", 11.82, 12.20, -5.03, -0.79)
W("n_b3a", 12.20, 13.01, -2.02, -1.82); glaze_x("B3", -1.92, 13.01, 15.44, 2); LN("B3", 13.01, 15.44, -2.02, -1.86); W("n_b3b", 15.44, 16.16, -2.02, -1.82)
W("e_b3", 15.98, 16.16, -5.64, -2.02); W("e_conn", 15.64, 16.16, -5.84, -5.64); W("e_maid", 15.64, 15.82, -9.03, -5.84)
W("s_lau", 11.66, 15.82, -9.51, -9.03)
W("pier", 3.28, 3.48, -9.03, -8.36); W("s_liv", 3.28, 5.48, -9.42, -9.03); W("s_mn", 1.21, 3.28, -9.42, -9.12)
W("s_wiw", 5.48, 7.51, -9.12, -9.03); HD("master", 7.51, 8.70, -9.12, -9.03)
W("shaft", 8.70, 9.44, -11.64, -9.01)
# foyer + entry door (south)
W("foy_e", 11.30, 11.66, -11.10, -9.03); W("ent_a", 9.44, 9.89, -11.10, -10.90); HD("entry", 9.89, 11.03, -11.10, -10.90); W("ent_b", 11.03, 11.30, -11.10, -10.90)
slab("DOOR_entry", 9.892, 11.028, -11.02, -10.98, 0.0, DH - 0.003, M["oak"], part="DOOR_entry", kind="built")
tube("DOOR_entry_handle", [(10.88, -10.978, 0.95), (10.88, -10.94, 0.95), (10.88, -10.94, 1.35), (10.88, -10.978, 1.35)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
# master suite (west glazing to its own balcony)
W("mw1", 1.21, 1.42, -10.47, -9.42); glaze_y("MW", 1.30, -12.92, -10.47, 2, open_bays=(0,)); LN("MW", 1.20, 1.36, -12.92, -10.47); W("mw2", 1.21, 1.42, -13.48, -12.92)
W("ms", 1.21, 9.44, -13.69, -13.48)
W("m_wiw", 5.37, 5.48, -13.48, -10.92)
W("mbn1", 5.48, 7.46, -11.70, -11.55); HD("mbath", 7.46, 8.45, -11.70, -11.55); W("mbn2", 8.45, 8.70, -11.70, -11.55); W("mbn3", 8.70, 9.03, -11.70, -11.64)
W("mbe", 9.03, 9.44, -13.48, -11.64); W("mb_niche", 5.48, 6.11, -13.48, -11.70); W("mb_stub", 7.15, 7.26, -13.472, -12.94)
# bath / powder / kitchen side
W("kb", 8.16, 8.25, -4.81, -0.99); W("kduct", 7.57, 8.16, -1.62, -0.99)
W("bn", 7.55, 10.58, -4.94, -4.81); W("bw", 7.55, 7.66, -7.82, -4.94); W("bniche", 7.668, 8.74, -5.37, -4.948)
W("be0", 10.47, 10.58, -4.81, -4.20); W("be1", 10.47, 10.58, -5.48, -4.94); HD("bath", 10.47, 10.58, -6.47, -5.48); W("be2", 10.47, 10.58, -7.82, -6.47)
W("bp", 7.66, 10.47, -6.63, -6.54); W("ps1", 7.66, 8.38, -7.82, -7.73); HD("powder", 8.38, 9.39, -7.82, -7.73); W("ps2", 9.39, 10.47, -7.82, -7.73)
# bedroom doors, vestibule, maid, laundry
HD("bed2", 10.58, 11.82, -5.08, -4.98); W("stub3", 11.82, 11.91, -5.35, -5.03); HD("bed3", 11.82, 11.91, -6.49, -5.35)
W("vs", 11.91, 13.39, -6.58, -6.49); W("mv", 13.30, 13.39, -6.49, -5.03); W("mn", 13.39, 15.64, -5.73, -5.64)
HD("maid", 13.01, 13.10, -7.73, -6.58)
W("lw", 11.82, 11.91, -9.03, -7.80); W("lstub", 11.91, 12.00, -7.89, -7.80); HD("lau", 12.00, 13.01, -7.89, -7.80); W("le", 13.01, 13.10, -9.03, -7.73)
W("dbn1", 13.10, 13.80, -7.93, -7.82); HD("dbath", 13.80, 14.76, -7.93, -7.82); W("dbn2", 14.76, 15.64, -7.93, -7.82)
clad("BT", 7.66, 10.47, -6.54, -4.94, gaps=(("e", -6.47, -5.48),))
clad("PW", 7.66, 10.47, -7.73, -6.63, gaps=(("s", 8.38, 9.39),))
clad("MB", 6.11, 9.03, -13.48, -11.70, gaps=(("n", 7.46, 8.45),))
clad("DB", 13.10, 15.64, -9.03, -7.93, gaps=(("n", 13.80, 14.76),))
# ------------------------------------------------ balconies
slab("BAL_floor", 1.70, 3.26, -8.36, -0.79, -0.25, -0.05, M["balfloor"]); slab("BAL_threshold", 3.22, 3.26, -8.36, -0.99, -0.048, -0.002, M["frame"])
slab("BAL_soffit", 1.70, 3.26, -8.36, -0.79, CH, CH + 0.25, M["lacquer"])
slab("BAL_glass_w", 1.725, 1.737, -8.348, -0.802, -0.05, 1.04, M["glass"], part="BALUSTRADE"); slab("BAL_rail_w", 1.715, 1.747, -8.348, -0.802, 1.04, 1.08, M["bronze"], part="BALUSTRADE", bev=0.004)
slab("BAL_glass_n", 1.747, 3.25, -0.814, -0.802, -0.05, 1.04, M["glass"], part="BALUSTRADE"); slab("BAL_rail_n", 1.747, 3.25, -0.822, -0.792, 1.04, 1.08, M["bronze"], part="BALUSTRADE", bev=0.004)
slab("BAL_glass_s", 1.747, 3.27, -8.348, -8.336, -0.05, 1.04, M["glass"], part="BALUSTRADE"); slab("BAL_rail_s", 1.747, 3.27, -8.358, -8.328, 1.04, 1.08, M["bronze"], part="BALUSTRADE", bev=0.004)
slab("BAL_floor2", -0.36, 1.20, -13.69, -10.47, -0.25, -0.05, M["balfloor"]); slab("BAL_threshold2", 1.19, 1.20, -12.92, -10.47, -0.048, -0.002, M["frame"])
slab("BAL_wall2_n", -0.36, 1.21, -10.47, -10.27, -0.25, CH, M["lacquer"]); slab("BAL_soffit2", -0.36, 1.20, -13.69, -10.47, CH, CH + 0.25, M["lacquer"])
slab("BAL2_glass_w", -0.335, -0.323, -13.668, -10.47, -0.05, 1.04, M["glass"], part="BALUSTRADE2"); slab("BAL2_rail_w", -0.345, -0.313, -13.668, -10.47, 1.04, 1.08, M["bronze"], part="BALUSTRADE2", bev=0.004)
slab("BAL2_glass_s", -0.313, 1.20, -13.668, -13.656, -0.05, 1.04, M["glass"], part="BALUSTRADE2"); slab("BAL2_rail_s", -0.313, 1.20, -13.678, -13.646, 1.04, 1.08, M["bronze"], part="BALUSTRADE2", bev=0.004)
put(asset("outdoor_table_chair_set_01", "BALCONY_set"), 2.48, -4.60, -0.05 + 0.0005, rot=0)
put(asset("potted_plant_01", "PLANT_bal_n"), 2.40, -1.30, -0.05 + 0.0005); put(asset("potted_plant_01", "PLANT_bal_s"), 2.40, -7.80, -0.05 + 0.0005)
put(asset("potted_plant_01", "PLANT_bal2"), 0.25, -13.15, -0.05 + 0.0005)
# sheers (ceiling curtain pockets above each track, as in the other units)
slab("POCKET_W", 3.42, 3.75, -8.36, -0.99, GZ, CH, M["ceil"]); slab("POCKET_B2", 8.81, 11.21, -1.30, -0.99, GZ, CH, M["ceil"])
slab("POCKET_B3", 13.01, 15.44, -2.34, -2.02, GZ, CH, M["ceil"]); slab("POCKET_MW", 1.36, 1.70, -12.92, -10.47, GZ, CH, M["ceil"])
sheer_y("SHEER_w1", 3.60, -1.80, -1.10); sheer_y("SHEER_w2", 3.60, -8.30, -7.60)
curtain("SHEER_b2a", 8.88, 9.45, -1.08, 0.012, GZ - 0.002, M["sheer"]); curtain("SHEER_b2b", 10.60, 11.15, -1.08, 0.012, GZ - 0.002, M["sheer"])
curtain("SHEER_b3a", 13.08, 13.60, -2.12, 0.012, GZ - 0.002, M["sheer"]); curtain("SHEER_b3b", 14.85, 15.37, -2.12, 0.012, GZ - 0.002, M["sheer"])
sheer_y("SHEER_m1", 1.52, -11.05, -10.52); sheer_y("SHEER_m2", 1.52, -12.88, -12.35)
for i, (x, y) in enumerate([(4.4, -2.0), (6.4, -2.0), (4.4, -3.8), (6.4, -3.8), (4.4, -5.6), (6.6, -5.6), (4.4, -7.4), (6.6, -7.4), (5.5, -8.5),
                            (8.6, -8.4), (10.3, -8.4), (11.2, -6.0), (11.9, -7.2), (10.4, -10.0), (9.8, -1.8), (9.8, -3.6), (13.4, -3.0), (14.9, -4.2),
                            (12.6, -5.8), (14.3, -6.8), (14.4, -8.5), (12.45, -8.45), (9.4, -5.7), (9.0, -7.2), (7.2, -10.3), (6.4, -10.3),
                            (2.4, -10.4), (4.4, -10.4), (2.4, -12.4), (4.4, -12.4), (6.62, -12.05), (8.2, -12.6)]):
    downlight(i, x, y)
# ------------------------------------------------ kitchen: tall pantry + run on the north wall, sink run on the east wall, tall unit at its end
slab("KIT_pantry", 4.33, 5.10, -1.62, -0.99, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_pantry_door", 4.332, 5.098, -1.64, -1.621, 0.02, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_carc_n", 5.10, 7.57, -1.60, -0.99, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
slab("KIT_top_n", 5.10, 7.57, -1.64, -0.99, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
slab("KIT_plinth_n", 5.10, 7.57, -1.55, -0.99, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
xs = [5.10, 5.72, 6.34, 6.96, 7.57]
for i in range(4): slab(f"KIT_dn{i}", xs[i] + 0.002, xs[i + 1] - 0.002, -1.619, -1.601, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_upper", 5.10, 7.57, -1.35, -0.99, 1.50, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
for i in range(4): slab(f"KIT_un{i}", xs[i] + 0.002, xs[i + 1] - 0.002, -1.369, -1.351, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash_n", 5.10, 7.57, -0.997, -0.99, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_hob", 5.70, 6.30, -1.50, -1.10, 0.90, 0.906, M["blackglass"], bev=0.001, part="KITCHEN", kind="built")
cut = slab("CUT_sink", 7.66, 8.06, -2.95, -2.55, 0.70, 0.95, M["black"]); cut.hide_render = True; cut.hide_viewport = True; PARTS.pop("CUT_sink")
ke = slab("KIT_carc_e", 7.57, 8.16, -4.20, -1.62, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
te = slab("KIT_top_e", 7.53, 8.16, -4.20, -1.64, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
for o in (ke, te):
    bo = o.modifiers.new("sink", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; o.modifiers.move(len(o.modifiers) - 1, 0)
slab("KIT_plinth_e", 7.62, 8.16, -4.20, -1.62, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
ye = [-4.20, -3.555, -2.91, -2.265, -1.62]
for i in range(4): slab(f"KIT_de{i}", 7.551, 7.569, ye[i] + 0.002, ye[i + 1] - 0.002, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash_e", 8.153, 8.16, -4.20, -1.62, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_tall", 7.57, 8.16, -4.81, -4.20, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_tall_door", 7.549, 7.568, -4.798, -4.202, 0.02, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
for i, (a, b, c, d2, e, f) in enumerate([(7.66, 8.06, -2.95, -2.55, 0.70, 0.703), (7.66, 7.663, -2.95, -2.55, 0.703, 0.90), (8.057, 8.06, -2.95, -2.55, 0.703, 0.90),
                                        (7.663, 8.057, -2.95, -2.947, 0.703, 0.90), (7.663, 8.057, -2.553, -2.55, 0.703, 0.90)]):
    slab(f"KIT_sink{i}", a, b, c, d2, e, f, M["steel"], part="KITCHEN", kind="built")
tube("KIT_tap", [(8.115, -2.75, 0.901), (8.115, -2.75, 1.16), (8.09, -2.75, 1.21), (8.03, -2.75, 1.22), (7.89, -2.75, 1.20), (7.86, -2.75, 1.14)], 0.011, M["bronze"])
# dining: travertine table, 6 chairs, pendant
slab("DIN_top", 4.35, 6.35, -3.78, -2.82, 0.715, 0.755, M["trav"], bev=0.01, seg=3, part="DIN_table")
for i, xc in enumerate((4.85, 5.85)):
    slab(f"DIN_leg{i}", xc - 0.10, xc + 0.10, -3.38, -3.22, 0.001, 0.714, M["bronze"], bev=0.004, part="DIN_table")
for i, (x, y, r) in enumerate([(4.75, -2.58, 0), (5.35, -2.58, 0), (5.95, -2.58, 0), (4.75, -4.02, 180), (5.35, -4.02, 180), (5.95, -4.02, 180)]):
    put(asset("dining_chair_02", f"DIN_chair{i}"), x, y, 0.001, rot=r)
pa = asset("modern_ceiling_lamp_01", "PENDANT_dining", "pendant", Vector((0, 0, 1))); put(pa, 5.35, -3.30, 0.0)
pa.location.z = CH - 0.001 - bbox(PARTS["PENDANT_dining"]["objs"])[1].z
# ------------------------------------------------ living: sofa facing south to the TV on the south wall
s = snap(); make_sofa("L", 2.8); place(s, 5.55, -5.05, -90)
slab("RUG_living", 3.65, 7.10, -8.15, -6.12, 0.001, 0.013, M["rug"], bev=0.004, part="RUG_living", kind="floor")
put(asset("modern_coffee_table_01", "COFFEE_table"), 5.45, -7.00, 0.0135)
put(asset("ceramic_vase_01", "VASE_coffee"), 5.37, -7.15, bbox(PARTS["COFFEE_table"]["objs"])[1].z + 0.001)
put(asset("mid_century_lounge_chair", "LOUNGE_chair"), 4.10, -7.15, 0.0135, rot=90)
put(asset("side_table_tall_01", "SIDE_table"), 3.88, -5.60, 0.001)
put(asset("ceramic_vase_03", "VASE_side"), 3.88, -5.60, bbox(PARTS["SIDE_table"]["objs"])[1].z + 0.001)
put(asset("potted_plant_01", "PLANT_living"), 3.90, -8.62, 0.001)
mco = put(asset("modern_wooden_cabinet", "MEDIA_console"), 5.70, -8.60, 0.001, rot=180)
mco.location.y += (-9.03 + 0.016) - bbox(PARTS["MEDIA_console"]["objs"])[0].y; bpy.context.view_layer.update()
mc = bbox(PARTS["MEDIA_console"]["objs"])[1].z
put(asset("ceramic_vase_01", "VASE_console"), 4.95, -8.82, mc + 0.001, s=0.8); put(asset("potted_plant_02", "PLANT_console"), 6.50, -8.82, mc + 0.001, s=0.55)
slab("TV_living", 5.00, 6.40, -9.020, -8.992, 1.02, 1.84, M["tvscreen"], bev=0.004, part="TV_living", kind="hung", d=Vector((0, -1, 0)))
art_on_wall(0, "/home/user/v2/art0.png", -5.75, 7.55, "-x"); art_on_wall(1, "/home/user/v2/art1.png", -6.70, 7.55, "-x")
# ------------------------------------------------ bedroom 2 (bed on the west wall, TV on the east wall, wardrobe on the south)
s = snap(); make_bed("B", 1.60, 2.00); place(s, 8.25, -2.60, 180)
slab("TV_bed2", 11.782, 11.810, -3.25, -1.95, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed2", kind="hung", d=Vector((1, 0, 0)))
wardrobe("b2", 8.25, 10.47, -4.81, -4.22, "+y", 3)
# ------------------------------------------------ bedroom 3 (bed on the east wall, TV on the west wall, wardrobe alcove on the south)
s = snap(); make_bed("C", 1.60, 2.00); place(s, 15.98, -3.50, 0)
slab("TV_bed3", 12.210, 12.238, -4.15, -2.85, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed3", kind="hung", d=Vector((-1, 0, 0)))
wardrobe("b3", 13.39, 15.98, -5.64, -5.03, "+y", 4)
# ------------------------------------------------ maid's room (single bed, headboard on the north wall)
s = snap(); make_bed("D", 0.90, 1.90); drop(["NIGHTD_s", "VASE_nightD_s", "PENDANT_bedD_s"]); place(s, 15.00, -5.73, 90)
# ------------------------------------------------ master suite (bed on the south wall, TV on the north wall), walk-in wardrobe, bath
s = snap(); make_bed("M", 1.80, 2.00); place(s, 3.40, -13.48, -90)
slab("TV_master", 2.75, 4.05, -9.448, -9.421, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_master", kind="hung", d=Vector((0, 1, 0)))
wardrobe("wn", 5.48, 7.42, -9.62, -9.12, "-y", 3); wardrobe("ws", 5.48, 7.42, -11.55, -11.00, "+y", 3)
s = snap(); make_vanity("MB", 1.5, 2); place(s, 8.15, -13.48 + 0.010, 0)
s = snap(); make_wc("MB"); place(s, 9.03 - 0.010, -12.15, 90)
slab("GLASS_sh_mb", 7.20, 7.21, -12.939, -12.35, 0.007, 2.05, M["glass"], part="GLASS_sh_mb", kind="floor")
lathe("RAIN_mb", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (6.62, -12.60, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)
# bath (shower in the west bay under the duct niche, WC + vanity on the north wall)
s = snap(); make_vanity("BT", 0.8, 1); place(s, 9.95, -4.94 - 0.010, 180)
s = snap(); make_wc("BT"); place(s, 9.15, -4.94 - 0.010, 180)
slab("GLASS_sh_bt", 8.745, 8.755, -5.85, -5.371, 0.007, 2.05, M["glass"], part="GLASS_sh_bt", kind="floor")
lathe("RAIN_bt", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (8.20, -5.95, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)
# powder room
s = snap(); make_vanity("PW", 0.6, 1); place(s, 7.66 + 0.010, -7.18, -90)
s = snap(); make_wc("PW"); place(s, 10.47 - 0.010, -7.18, 90)
# maid's bath
s = snap(); make_wc("DB"); place(s, 13.10 + 0.010, -8.45, -90)
s = snap(); make_vanity("DB", 0.6, 1); place(s, 14.30, -9.03 + 0.010, 0)
slab("GLASS_sh_db", 14.95, 14.96, -9.021, -8.45, 0.007, 2.05, M["glass"], part="GLASS_sh_db", kind="floor")
lathe("RAIN_db", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (15.30, -8.55, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)
# ------------------------------------------------ laundry cupboard, foyer
slab("LAU_washer", 12.15, 12.80, -9.02, -8.37, 0.001, 0.85, M["ceramic"], bev=0.01, part="LAU_washer", kind="floor")
slab("LAU_dryer", 12.15, 12.80, -9.02, -8.37, 0.852, 1.70, M["ceramic"], bev=0.01, part="LAU_dryer", kind="floor")
for i, (z0, z1) in enumerate(((0.25, 0.68), (1.10, 1.53))):
    slab(f"LAU_door{i}", 12.26, 12.69, -8.3695, -8.364, z0, z1, M["blackglass"], part=f"LAU_door{i}", kind="hung", d=Vector((0, -1, 0)))
slab("FOY_console", 9.446, 9.740, -10.45, -9.65, 0.80, 0.84, M["trav"], bev=0.004, part="FOY_console", kind="hung", d=Vector((-1, 0, 0)))
slab("FOY_mirror", 9.446, 9.452, -10.40, -9.70, 1.05, 2.05, M["mirror"], part="FOY_mirror", kind="hung", d=Vector((-1, 0, 0)))

CFG = dict(dir=D, hdr_rot=110, sun=(-48, 0, 115),
    portals=[(3.22, -4.67, 7.3, 90), (3.90, -0.78, 0.85, 0), (10.01, -0.78, 2.4, 0), (14.22, -1.81, 2.4, 0), (1.16, -11.70, 2.45, 90)],
    fills=[(5.5, -6.8, 60), (5.4, -2.9, 50), (9.8, -2.6, 50), (14.0, -3.5, 50), (3.4, -11.3, 55), (14.3, -6.8, 25), (9.0, -5.7, 25), (9.0, -7.2, 15),
           (9.6, -8.4, 30), (11.2, -6.2, 25), (10.4, -10.0, 20), (6.6, -10.3, 25), (7.6, -12.6, 30), (14.4, -8.5, 20), (12.6, -5.8, 15)],
    cams=[("CAM_living", (7.25, -4.55, 1.40), (3.6, -8.6), 15, 0.03), ("CAM_kitchen", (6.9, -7.6, 1.45), (4.4, -1.1), 16, 0.0),
          ("CAM_bed", (11.55, -4.45, 1.42), (8.5, -1.3), 15, 0.03), ("CAM_bed3", (12.45, -4.80, 1.42), (15.7, -2.3), 15, 0.03),
          ("CAM_master", (5.15, -9.75, 1.42), (1.6, -13.2), 15, 0.03)],
    walk_box=(-0.5, 16.3, -13.9, -0.6), entry=(10.45, -10.60),
    rooms={"living": (3.5, 7.5, -9.0, -4.7), "kitchen": (3.5, 7.5, -4.7, -1.65), "bedroom2": (8.3, 11.8, -4.2, -1.0), "bedroom3": (12.21, 15.95, -5.0, -2.05),
           "bath": (8.75, 10.46, -6.53, -4.95), "powder": (7.67, 10.46, -7.72, -6.64), "corridor": (7.6, 11.8, -9.0, -7.83), "lobby": (10.6, 11.8, -7.8, -5.1),
           "vestibule": (11.92, 13.29, -6.48, -5.04), "maid": (13.11, 15.63, -7.81, -5.74), "maid_bath": (13.11, 15.63, -9.02, -7.94),
           "foyer": (9.45, 11.29, -11.08, -9.05), "wiw": (5.49, 8.69, -10.99, -9.63), "master": (1.43, 5.36, -13.47, -9.43),
           "master_bath": (6.12, 9.02, -13.47, -11.71), "balcony": (1.75, 3.24, -8.33, -0.83), "balcony2": (-0.3, 1.18, -13.6, -10.5)})
exec(open("/home/user/u/lib_tail.py").read())
finish(CFG)
