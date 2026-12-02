# Valia 1BR Type-A1 (Emaar plan page 3): the published v2 build, on the shared library. Glazing at y=0, inside negative.
exec(open("/home/user/u/lib_head.py").read())
D = "/home/user/u/1bra1"
# =============================================================== SHELL (plan)
# floors: main / south-west / bath (side faces touch back-to-back only)
slab("FLR_main", -0.2, 8.05, -5.10, 0.0, -0.20, 0.0, M["floor"])
slab("FLR_sw", -0.2, 4.85, -7.4, -5.10, -0.20, 0.0, M["floor"])
slab("FLR_bath", 4.85, 8.05, -7.4, -5.10, -0.20, 0.0, M["bathfloor"])
slab("CEIL", -0.2, 8.05, -7.4, 0.0, CH, CH + 0.20, M["ceil"])
# outer walls
slab("WAL_west", -0.2, 0.0, -7.2, 0.0, 0, CH, M["wall"])
slab("WAL_east", 7.85, 8.05, -7.2, 0.0, 0, CH, M["wall"])
slab("WAL_south_a", -0.2, 3.45, -7.4, -7.2, 0, CH, M["wall"])
slab("WAL_south_b", 4.40, 8.05, -7.4, -7.2, 0, CH, M["wall"])
slab("WAL_south_hdr", 3.45, 4.40, -7.4, -7.2, DH, CH, M["wall"])
slab("DOOR_entry", 3.452, 4.398, -7.33, -7.29, 0.0, DH - 0.003, M["oak"], part="DOOR_entry", kind="built")
tube("DOOR_entry_handle", [(4.25, -7.288, 0.95), (4.25, -7.25, 0.95), (4.25, -7.25, 1.35), (4.25, -7.288, 1.35)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
# living | bedroom partition (TV wall), bedroom south wall with door 4.80-5.70
slab("WAL_part", 3.90, 4.05, -4.10, 0.0, 0, CH, M["wall"])
slab("WAL_bed_s_a", 4.05, 4.80, -4.10, -4.00, 0, CH, M["wall"])
slab("WAL_bed_s_b", 5.70, 7.85, -4.10, -4.00, 0, CH, M["wall"])
slab("WAL_bed_s_hdr", 4.80, 5.70, -4.10, -4.00, DH, CH, M["wall"])
# kitchen | foyer stub, shaft, bath walls (door 5.20-6.00), laundry closet
slab("WAL_kit_stub", 3.025, 3.175, -6.20, -5.10, 0, CH, M["wall"])
slab("WAL_shaft", 4.50, 4.85, -7.2, -5.10, 0, CH, M["wall"])
slab("WAL_bath_n_a", 4.85, 5.20, -5.20, -5.10, 0, CH, M["wall"])
slab("WAL_bath_n_b", 6.00, 7.85, -5.20, -5.10, 0, CH, M["wall"])
slab("WAL_bath_n_hdr", 5.20, 6.00, -5.20, -5.10, DH, CH, M["wall"])
slab("WAL_lau_w_a", 6.05, 6.15, -5.10, -4.95, 0, CH, M["wall"])
slab("WAL_lau_w_b", 6.05, 6.15, -4.25, -4.10, 0, CH, M["wall"])
slab("WAL_lau_w_hdr", 6.05, 6.15, -4.95, -4.25, DH, CH, M["wall"])
# ceiling bulkheads (foyer + corridor), ending inside walls so no face is shared with a wall face
slab("BLK_foyer", 3.175, 4.50, -7.2, -5.10, CH - 0.35, CH, M["ceil"])
slab("BLK_corr", 3.90, 6.05, -5.10, -4.10, CH - 0.35, CH, M["ceil"])
# curtain pockets per room (not through the partition)
slab("POCKET_l", 0.0, 3.90, -0.32, 0.0, GZ, CH, M["ceil"])
slab("POCKET_b", 4.05, 7.85, -0.32, 0.0, GZ, CH, M["ceil"])
# bath tile cladding 8 mm (butt joints, back faces against walls)
slab("TILE_s", 4.85, 7.85, -7.2, -7.192, 0, CH, M["bathwall"], part="TILES")
slab("TILE_w", 4.85, 4.858, -7.192, -5.208, 0, CH, M["bathwall"], part="TILES")
slab("TILE_e", 7.842, 7.85, -7.192, -5.208, 0, CH, M["bathwall"], part="TILES")
slab("TILE_n_a", 4.858, 5.20, -5.208, -5.20, 0, CH, M["bathwall"], part="TILES")
slab("TILE_n_b", 6.00, 7.842, -5.208, -5.20, 0, CH, M["bathwall"], part="TILES")
slab("TILE_n_h", 5.20, 6.00, -5.208, -5.20, DH, CH, M["bathwall"], part="TILES")

# glazing: sill/head/mullions, glass split between mullions (never through a frame)
for nm, x0, x1, n in (("L", 0.0, 3.90, 3), ("B", 4.05, 7.85, 3)):
    slab(f"GLZ_sill_{nm}", x0, x1, -0.10, 0.06, 0.0, 0.05, M["frame"], part="GLAZING")
    slab(f"GLZ_head_{nm}", x0, x1, -0.10, 0.06, GZ - 0.06, GZ, M["frame"], part="GLAZING")
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for i, xm in enumerate(xs):
        a, b = (xm, xm + 0.035) if i == 0 else ((xm - 0.035, xm) if i == n else (xm - 0.0175, xm + 0.0175))
        slab(f"GLZ_mull_{nm}{i}", a, b, -0.10, 0.06, 0.05, GZ - 0.06, M["frame"], part="GLAZING")
    for i in range(n):
        if nm == "L" and i == 1: continue          # living middle bay = open slider to the balcony (panel pocketed)
        a = xs[i] + (0.035 if i == 0 else 0.0175); b = xs[i + 1] - (0.035 if i + 1 == n else 0.0175)
        slab(f"GLZ_glass_{nm}{i}", a, b, -0.024, -0.012, 0.05, GZ - 0.06, M["glass"], part="GLAZING")
# balcony
slab("BAL_floor", 0.78, 7.08, 0.06, 1.50, -0.25, -0.05, M["balfloor"])
slab("BAL_wall_w", 0.58, 0.78, 0.06, 1.50, -0.25, CH, M["lacquer"])
slab("BAL_wall_e", 7.08, 7.28, 0.06, 1.50, -0.25, CH, M["lacquer"])
slab("BAL_soffit", 0.78, 7.08, 0.06, 1.50, CH, CH + 0.25, M["lacquer"])
slab("BAL_glass", 0.782, 7.078, 1.455, 1.467, -0.05, 1.04, M["glass"], part="BALUSTRADE")
slab("BAL_rail", 0.782, 7.078, 1.445, 1.477, 1.04, 1.08, M["bronze"], part="BALUSTRADE", bev=0.004)
slab("BAL_threshold", 0.78, 7.08, 0.06, 0.12, -0.05, -0.0, M["frame"])

# sheers drawn to the sides, hanging from the pocket (5 mm under it)
for nm, a, b in (("lw", 0.06, 0.80), ("le", 3.15, 3.86), ("bw", 4.10, 4.80), ("be", 7.10, 7.80)):
    curtain(f"SHEER_{nm}", a, b, -0.20, 0.012, GZ - 0.002, M["sheer"])
# downlights: emissive discs 1 mm below the ceiling / bulkhead
for i, (x, y) in enumerate([(1.0, -1.2), (2.9, -1.2), (1.0, -3.4), (2.9, -3.4), (1.5, -5.9), (0.9, -6.6), (5.0, -1.2), (6.9, -1.2),
                            (5.9, -3.0), (3.8, -6.2), (5.0, -4.6), (6.3, -6.2), (7.3, -5.8)]):
    z = CH - 0.35 if ((3.10 <= x <= 4.50 and y < -5.10) or (3.90 <= x <= 6.05 and -5.10 <= y <= -4.10)) else CH
    lathe(f"DL_{i}", [(0, -0.004), (0.04, -0.004), (0.04, -0.001), (0, -0.001)], (x, y, z), M["led"], 32, kind="pendant", d=Vector((0, 0, 1)), smooth=False)

# =============================================================== LIVING
# custom contemporary sofa on the west wall, facing east (seat 0.42, depth 0.95, length 2.6)
SY0, SY1 = -3.65, -1.05
slab("SOFA_plinth", 0.10, 0.90, SY0 + 0.05, SY1 - 0.05, 0.001, 0.079, M["oakdark"], part="SOFA", kind="floor")
slab("SOFA_base", 0.03, 0.98, SY0, SY1, 0.08, 0.30, M["sofa"], bev=0.03, seg=4, part="SOFA", kind="floor")
slab("SOFA_arm_s", 0.03, 0.98, SY0, SY0 + 0.22, 0.302, 0.62, M["sofa"], bev=0.06, seg=5, part="SOFA", kind="floor")
slab("SOFA_arm_n", 0.03, 0.98, SY1 - 0.22, SY1, 0.302, 0.62, M["sofa"], bev=0.06, seg=5, part="SOFA", kind="floor")
slab("SOFA_back", 0.03, 0.24, SY0 + 0.222, SY1 - 0.222, 0.302, 0.78, M["sofa"], bev=0.05, seg=5, part="SOFA", kind="floor")
seat_split = [(SY0 + 0.226, -2.352), (-2.348, SY1 - 0.226)]
for i, (a, b) in enumerate(seat_split):
    slab(f"SOFA_seat{i}", 0.245, 0.975, a, b, 0.302, 0.45, M["sofa"], bev=0.05, seg=4, ss=1, part="SOFA", kind="floor")
sofa_parts = [o for o in PARTS["SOFA"]["objs"]]
for i, (a, b) in enumerate(seat_split):          # loose back cushions, leaning, settled against the back then onto the seat
    c = pillow_mesh(f"SOFA_backcush{i}", b - a - 0.01, 0.40, 0.17, M["sofa"], pinch=0.05)
    c.rotation_euler = (math.radians(78), 0, math.radians(90)); c.location = (0.40, (a + b) / 2, 0.70)
    bpy.context.view_layer.update()
    settle(c, [c], sofa_parts, d=(-1, 0, 0), maxd=0.3); settle(c, [c], sofa_parts, d=(0, 0, -1), maxd=0.3)
    reg("SOFA", c, "floor"); sofa_parts.append(c)
# real throw pillows (Poly Haven set), one set in each sofa corner, settled down then back
for i, yc in enumerate((SY0 + 0.80, SY1 - 0.80)):
    tp = asset("throw_pillows_01", f"PILLOWS_sofa{i}", "soft")
    put(tp, 0.78, yc, 1.00, rot=90, s=0.95)
    settle(tp, PARTS[tp.name]["objs"], sofa_parts, d=(0, 0, -1), maxd=0.9)
    settle(tp, PARTS[tp.name]["objs"], sofa_parts, d=(-1, 0, 0), maxd=0.4)
    settle(tp, PARTS[tp.name]["objs"], sofa_parts, d=(0, 0, -1), maxd=0.2)
# rug, coffee table on the rug, lounge chair off the rug, side table, plant
slab("RUG_living", 1.02, 3.30, -3.55, -1.65, 0.001, 0.013, M["rug"], bev=0.004, part="RUG_living", kind="floor")
put(asset("modern_coffee_table_01", "COFFEE_table"), 1.70, -2.35, 0.0135)
ct_top = bbox(PARTS["COFFEE_table"]["objs"])[1].z
put(asset("ceramic_vase_01", "VASE_coffee"), 1.66, -2.62, ct_top + 0.001)
put(asset("mid_century_lounge_chair", "LOUNGE_chair"), 2.65, -0.90, 0.001, rot=-45)
put(asset("side_table_tall_01", "SIDE_table"), 0.30, -0.80, 0.001)
st_top = bbox(PARTS["SIDE_table"]["objs"])[1].z
put(asset("ceramic_vase_03", "VASE_side"), 0.30, -0.80, st_top + 0.001)
put(asset("potted_plant_01", "PLANT_living"), 0.42, -4.20, 0.001)
# TV wall: slatted walnut media console + slim TV 10 mm off the partition
put(asset("modern_wooden_cabinet", "MEDIA_console"), 3.90 - 0.26 - 0.006, -2.35, 0.001, rot=-90)
mc_top = bbox(PARTS["MEDIA_console"]["objs"])[1].z
put(asset("ceramic_vase_01", "VASE_console"), 3.62, -3.20, mc_top + 0.001, s=0.8)
put(asset("potted_plant_02", "PLANT_console"), 3.60, -1.55, mc_top + 0.001, s=0.55)
slab("TV_living", 3.862, 3.890, -3.08, -1.62, 1.02, 1.84, M["tvscreen"], bev=0.004, part="TV_living", kind="hung", d=Vector((1, 0, 0)))
# art pair over the sofa, 6 mm off the wall
for i, y in enumerate((-2.80, -1.90)):
    pm = bpy.data.materials.new(f"print{i}"); pm.use_nodes = True; pnt = pm.node_tree; pb = pnt.nodes["Principled BSDF"]
    it = pnt.nodes.new("ShaderNodeTexImage"); it.image = _img(f"/home/user/v2/art{i}.png"); pnt.links.new(it.outputs["Color"], pb.inputs["Base Color"])
    pb.inputs["Roughness"].default_value = 0.8
    y0, y1, z0, z1 = y - 0.30, y + 0.30, 1.22, 2.02
    cv = slab(f"ART{i}_canvas", 0.006, 0.032, y0 + 0.025, y1 - 0.025, z0 + 0.025, z1 - 0.025, pm, part=f"ART_sofa{i}", kind="hung", d=Vector((-1, 0, 0)))
    uvl = cv.data.uv_layers["UVMap"]
    for poly in cv.data.polygons:
        for li in poly.loop_indices:
            co = cv.data.vertices[cv.data.loops[li].vertex_index].co
            uvl.data[li].uv = ((co.y - (y0 + 0.025)) / (y1 - y0 - 0.05), (co.z - (z0 + 0.025)) / (z1 - z0 - 0.05))
    for nm, a, b, c, d2 in (("l", y0, y0 + 0.025, z0, z1), ("r", y1 - 0.025, y1, z0, z1), ("b", y0 + 0.025, y1 - 0.025, z0, z0 + 0.025), ("t", y0 + 0.025, y1 - 0.025, z1 - 0.025, z1)):
        slab(f"ART{i}_frame_{nm}", 0.006, 0.040, a, b, c, d2, M["frame"], bev=0.002, part=f"ART_sofa{i}", kind="hung", d=Vector((-1, 0, 0)))

# =============================================================== KITCHEN + DINING (run on the west wall)
KY0, KY1 = -6.55, -4.85
cut = slab("CUT_sink", 0.15, 0.53, -5.37, -5.01, 0.70, 0.95, M["black"]); cut.hide_render = True; cut.hide_viewport = True; PARTS.pop("CUT_sink")
carc = slab("KIT_carcass", 0.0, 0.60, KY0, KY1, 0.10, 0.86, M["oak"], part="KITCHEN", kind="built")
top = slab("KIT_worktop", 0.0, 0.64, KY0, KY1, 0.86, 0.90, M["marble"], bev=0.003, part="KITCHEN", kind="built")
for o in (carc, top):
    bo = o.modifiers.new("sink", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"
    o.modifiers.move(len(o.modifiers) - 1, 0)
slab("KIT_plinth", 0.0, 0.55, KY0, KY1, 0.0, 0.099, M["black"], part="KITCHEN", kind="built")
fronts = [(KY0 + 0.002, -6.10), (-6.10 + 0.003, -5.55), (-5.55 + 0.003, -5.00), (-5.00 + 0.003, KY1 - 0.002)]
for i, (a, b) in enumerate(fronts):
    slab(f"KIT_door{i}", 0.601, 0.62, a, b, 0.102, 0.855, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_tall", 0.0, 0.60, -7.20 + 0.001, KY0 - 0.001, 0.0, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
slab("KIT_tall_door_lo", 0.601, 0.62, -7.198, KY0 - 0.003, 0.102, 0.84, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_oven", 0.601, 0.622, -7.10, -6.65, 0.85, 1.45, M["blackglass"], bev=0.002, part="KITCHEN", kind="built")
slab("KIT_tall_door_hi", 0.601, 0.62, -7.198, KY0 - 0.003, 1.46, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_upper", 0.0, 0.36, KY0 + 0.001, KY1, 1.50, CH - 0.001, M["oak"], part="KITCHEN", kind="built")
for i, (a, b) in enumerate(fronts):
    slab(f"KIT_udoor{i}", 0.361, 0.38, a, b, 1.502, CH - 0.004, M["oak"], bev=0.0015, part="KITCHEN", kind="built")
slab("KIT_splash", 0.0, 0.008, KY0 + 0.001, KY1, 0.90, 1.50, M["marble"], part="KITCHEN", kind="built")
slab("KIT_hob", 0.10, 0.58, -6.05, -5.45, 0.9, 0.906, M["blackglass"], bev=0.001, part="KITCHEN", kind="built")
for i, (a, b, c, d2, e, f) in enumerate([(0.15, 0.53, -5.37, -5.01, 0.70, 0.703), (0.15, 0.153, -5.37, -5.01, 0.703, 0.90),
                                        (0.527, 0.53, -5.37, -5.01, 0.703, 0.90), (0.153, 0.527, -5.37, -5.367, 0.703, 0.90),
                                        (0.153, 0.527, -5.013, -5.01, 0.703, 0.90)]):
    slab(f"KIT_sink{i}", a, b, c, d2, e, f, M["steel"], part="KITCHEN", kind="built")
tube("KIT_tap", [(0.075, -5.19, 0.901), (0.075, -5.19, 1.16), (0.10, -5.19, 1.21), (0.16, -5.19, 1.22), (0.30, -5.19, 1.20), (0.33, -5.19, 1.14)], 0.011, M["bronze"])
# dining: travertine pedestal table, 3 upholstered chairs tucked to the table, pendant above
DX, DY = 1.85, -5.95
lathe("DIN_top", [(0, 0.715), (0.53, 0.715), (0.55, 0.725), (0.55, 0.745), (0.53, 0.755), (0, 0.755)], (DX, DY, 0), M["trav"], 96, part="DIN_table")
lathe("DIN_base", [(0, 0.001), (0.27, 0.001), (0.28, 0.02), (0.10, 0.10), (0.075, 0.68), (0.14, 0.712), (0, 0.712)], (DX, DY, 0), M["bronze"], 96, part="DIN_table")
for i, a in enumerate((0, 120, 240)):
    r = math.radians(a); ch = asset("dining_chair_02", f"DIN_chair{i}")
    put(ch, DX + 0.78 * math.cos(r), DY + 0.78 * math.sin(r), 0.001, rot=a - 90)
put(asset("modern_ceiling_lamp_01", "PENDANT_dining", "pendant", Vector((0, 0, 1))), DX, DY, 0.0)
pl = bpy.data.objects["PENDANT_dining"]; pl.location.z = CH - 0.001 - bbox(PARTS["PENDANT_dining"]["objs"])[1].z
# foyer: wall-hung travertine console + mirror
slab("FOY_console", 4.20, 4.494, -6.90, -5.60, 0.80, 0.84, M["trav"], bev=0.004, part="FOY_console", kind="hung", d=Vector((1, 0, 0)))
slab("FOY_mirror", 4.488, 4.494, -6.80, -5.70, 1.05, 2.05, M["mirror"], part="FOY_mirror", kind="hung", d=Vector((1, 0, 0)))

# =============================================================== BEDROOM (bed on the east wall, wardrobe on the south wall)
BX, BY = 7.85, -1.85
slab("BED_plinth", BX - 2.10, BX - 0.12, BY - 0.85, BY + 0.85, 0.001, 0.079, M["oakdark"], part="BED", kind="floor")
slab("BED_base", BX - 2.18, BX - 0.10, BY - 0.95, BY + 0.95, 0.08, 0.34, M["bedfab"], bev=0.03, seg=4, part="BED", kind="floor")
for i in range(6):                                 # channel-tufted headboard, 6 vertical channels, 2 mm apart
    y0 = BY - 0.99 + i * 0.33; slab(f"BED_head{i}", BX - 0.10, BX - 0.002, y0 + 0.001, y0 + 0.329, 0.001, 1.30, M["bedfab"], bev=0.04, seg=5, ss=1, part="BED", kind="floor")
slab("BED_mattress", BX - 2.12, BX - 0.14, BY - 0.90, BY + 0.90, 0.342, 0.58, M["duvet"], bev=0.05, seg=4, part="BED", kind="floor")
# mattress top 0.58, x 5.73..7.71, y +-0.90; base top 0.34 (y +-0.95, x from 5.67)
DZ = 0.58 + 0.0175 + 0.006
duvet("BED_duvet", (7.30 + 5.705) / 2, BY, DZ, 7.30 - 5.705, 2 * 0.93, DZ - 0.343, DZ - 0.343, M["duvet"], foot_sign=-1, r=0.06, part="BED_duvet")
bed_parts = PARTS["BED"]["objs"] + PARTS["BED_duvet"]["objs"]
TZ = (DZ - 0.06) + 0.087                           # throw: flat-knit, 2-5 mm over the duvet top, 3 mm+ outside its wrinkled sides
duvet("BED_throw", 6.05, BY, TZ, 0.55, 2 * (0.8735 + 0.087), TZ - 0.37, 0.0, M["throw"], foot_sign=-1, r=0.087, th=0.012, part="BED_throw", wr=0.0)
for i, dy in enumerate((-0.45, 0.45)):              # sleeping pillows: lean on the headboard, rest on the mattress
    p = pillow_mesh(f"BED_pillow{i}", 0.72, 0.52, 0.17, M["duvet"]); p.rotation_euler = (math.radians(110), 0, math.radians(90))
    p.location = (BX - 0.40, BY + dy, 0.95); bpy.context.view_layer.update()
    settle(p, [p], bed_parts, d=(1, 0, 0), maxd=0.4); settle(p, [p], bed_parts, d=(0, 0, -1), maxd=0.4)
    reg("BED_pillows", p, "soft"); bed_parts.append(p)
tpb = asset("throw_pillows_01", "PILLOWS_bed", "soft"); put(tpb, BX - 0.75, BY, 0.95, rot=-90)
settle(tpb, PARTS["PILLOWS_bed"]["objs"], bed_parts, d=(0, 0, -1), maxd=0.5)
settle(tpb, PARTS["PILLOWS_bed"]["objs"], bed_parts, d=(1, 0, 0), maxd=0.4)
settle(tpb, PARTS["PILLOWS_bed"]["objs"], bed_parts, d=(0, 0, -1), maxd=0.2)
for s, nm in ((-1, "s"), (1, "n")):                # floating oak nightstands + pendants
    y = BY + s * 1.24
    slab(f"NIGHT_{nm}", BX - 0.48, BX - 0.002, y - 0.22, y + 0.22, 0.30, 0.50, M["oak"], bev=0.003, part=f"NIGHT_{nm}", kind="hung", d=Vector((1, 0, 0)))
    put(asset("ceramic_vase_03", f"VASE_night_{nm}"), BX - 0.18, y + s * 0.10, 0.501)
    put(asset("modern_ceiling_lamp_01", f"PENDANT_bed_{nm}", "pendant", Vector((0, 0, 1))), BX - 0.30, y - s * 0.05, 0.0, s=0.8)
    pb = bpy.data.objects[f"PENDANT_bed_{nm}"]; pb.location.z = CH - 0.001 - bbox(PARTS[pb.name]["objs"])[1].z
# wardrobe: carcass + 4 doors with 3 mm gaps + bronze pulls
slab("WARD_carcass", 5.75, 7.849, -3.999, -3.42, 0.0, CH - 0.001, M["oak"], part="WARDROBE", kind="built")
ws = [5.75 + i * (7.849 - 5.75) / 4 for i in range(5)]
for i in range(4):
    slab(f"WARD_door{i}", ws[i] + 0.0015, ws[i + 1] - 0.0015, -3.419, -3.40, 0.08, CH - 0.03, M["oak"], bev=0.0015, part="WARDROBE", kind="built")
    hx = ws[i + 1] - 0.05 if i % 2 == 0 else ws[i] + 0.05
    slab(f"WARD_pull{i}", hx - 0.006, hx + 0.006, -3.399, -3.375, 0.95, 1.55, M["bronze"], bev=0.002, part="WARDROBE", kind="built")
slab("TV_bed", 4.060, 4.088, -2.48, -1.22, 1.00, 1.71, M["tvscreen"], bev=0.004, part="TV_bed", kind="hung", d=Vector((-1, 0, 0)))
put(asset("modern_arm_chair_01", "ARMCHAIR_bed"), 4.80, -0.95, 0.001, rot=60)

# =============================================================== BATH
slab("BATH_vanity", 5.05, 6.25, -7.191, -6.70, 0.45, 0.85, M["oak"], bev=0.002, part="BATH_vanity", kind="hung", d=Vector((0, -1, 0)))
lathe("BATH_basin", [(0, 0.0), (0.16, 0.0), (0.20, 0.03), (0.21, 0.13), (0.20, 0.135), (0.185, 0.03), (0.0, 0.025)], (5.65, -6.93, 0.851), M["ceramic"], 96)
tube("BATH_tap", [(5.65, -7.191, 1.10), (5.65, -7.05, 1.10), (5.65, -7.03, 1.08)], 0.012, M["bronze"], kind="hung", d=Vector((0, -1, 0)))
slab("BATH_mirror", 5.15, 6.15, -7.191, -7.185, 1.25, 2.05, M["mirror"], part="BATH_mirror", kind="hung", d=Vector((0, -1, 0)))
slab("BATH_wc", 6.32, 6.68, -7.191, -6.66, 0.40, 0.75, M["ceramic"], bev=0.04, seg=6, part="BATH_wc", kind="hung", d=Vector((0, -1, 0)))
slab("BATH_wc_seat", 6.365, 6.635, -7.10, -6.705, 0.751, 0.77, M["ceramic"], bev=0.008, seg=3, part="BATH_wc_seat", kind="floor")
slab("BATH_shower_glass", 6.90, 6.91, -7.190, -6.20, 0.001, 2.05, M["glass"], part="BATH_shower_glass", kind="floor")
lathe("BATH_rain", [(0, -0.01), (0.15, -0.01), (0.15, 0.0), (0, 0.0)], (7.40, -6.60, CH - 0.001), M["steel"], 48, kind="pendant", d=Vector((0, 0, 1)), smooth=False)

# =============================================================== BALCONY (plan: planter west, lounge set east)
put(asset("potted_plant_01", "PLANT_balcony"), 1.20, 0.80, -0.05 + 0.0005)
put(asset("outdoor_table_chair_set_01", "BALCONY_set"), 6.10, 0.78, -0.05 + 0.0005, rot=90)

CFG = dict(dir=D, hdr_rot=200, sun=(-48, 0, 25),
    portals=[(1.95, 0.07, 3.90, 0), (5.95, 0.07, 3.80, 0)],
    fills=[(2.0, -2.4, 60), (1.6, -5.9, 45), (6.0, -2.0, 50), (3.8, -6.2, 25), (6.3, -6.2, 35), (5.0, -4.6, 20)],
    cams=[("CAM_living", (3.05, -5.05, 1.40), (1.2, -0.2), 15, 0.04), ("CAM_living2", (3.55, -0.55, 1.40), (0.4, -3.6), 16, 0.0),
          ("CAM_bed", (4.55, -3.65, 1.42), (7.5, -0.6), 15, 0.03), ("CAM_kitchen", (3.20, -4.25, 1.45), (0.4, -6.9), 16, 0.0)],
    walk_box=(-0.2, 8.05, -7.4, 1.5), entry=(3.92, -6.90),
    rooms={"living": (0, 3.9, -4.7, 0), "kitchen": (0, 3.1, -7.2, -4.7), "foyer": (3.1, 4.5, -7.2, -5.1), "corridor": (3.9, 6.05, -5.1, -4.1),
           "bedroom": (4.05, 7.85, -4.0, 0), "bath": (4.85, 7.85, -7.2, -5.2), "laundry": (6.15, 7.85, -5.1, -4.1), "balcony": (0.78, 7.08, 0.06, 1.45)})
exec(open("/home/user/u/lib_tail.py").read())
finish(CFG)
