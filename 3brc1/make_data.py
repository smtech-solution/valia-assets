# One-off: turn the traced Blender shell (geom.json, Emaar p.11) + plan labels into the walk-through data file.
# After this, c1_data.json is the single source of truth; edit it, not this script.
import json
G = json.load(open("/home/claude/c1w/geom.json"))
r3 = lambda v: [round(x, 3) for x in v]
def box(n):  # Blender bbox [x0,y0,z0,x1,y1,z1] -> [x0,x1,y0,y1,z0,z1]
    b = G[n]; return r3([b[0], b[3], b[1], b[4], b[2], b[5]])

CH, DH = 2.95, 2.40
walls = []
for n in sorted(G):
    if n.startswith("WAL_"):
        k = "header" if n.startswith("WAL_hdr_") else ("lintel" if n.startswith("WAL_lin_") else "wall")
        walls.append({"id": n[4:], "kind": k, "box": box(n)})
walls.append({"id": "bal2_n", "kind": "wall", "box": box("BAL_wall2_n")})

doors = []
names = {"bath": "Bath", "bed2": "Bedroom 2", "bed3": "Bedroom 3", "dbath": "Maid's bath", "entry": "Entrance", "lau": "Laundry",
         "maid": "Maid's room", "master": "Master suite", "mbath": "Master bath", "powder": "Powder room"}
for n in sorted(G):
    if n.startswith("WAL_hdr_"):
        b = box(n); k = n[8:]; along_x = (b[1] - b[0]) > (b[3] - b[2])
        doors.append({"id": k, "to": names[k], "type": "entry" if k == "entry" else "hinged", "box": b[:4],
                      "width": round((b[1] - b[0]) if along_x else (b[3] - b[2]), 3), "height": DH, "axis": "x" if along_x else "y"})

windows = []
for run, side in (("W", "west"), ("KN", "north"), ("B2", "north"), ("B3", "north"), ("MW", "west")):
    mull = sorted([box(n) for n in G if n.startswith(f"GLZ_mull_{run}")])
    glass = [box(n) for n in sorted(G) if n.startswith(f"GLZ_glass_{run}")]
    windows.append({"id": run, "type": "floor-to-ceiling glazing", "faces": side, "sill": box(f"GLZ_sill_{run}"), "head": box(f"GLZ_head_{run}"),
                    "mullions": mull, "panes": glass,
                    "sliding_doors": {"W": [[-5.394, -3.955]], "MW": [[-12.885, -11.712]]}.get(run, [])})

def R(id, name, plan, rect, floor):
    a = round((rect[1] - rect[0]) * (rect[3] - rect[2]), 2)
    return {"id": id, "name": name, "plan_label": plan, "rect": rect, "floor": floor, "rect_area_m2": a}
rooms = [
    R("foyer", "Foyer", "1.70 x 1.90", [9.45, 11.29, -11.08, -9.05], "marble"),
    R("corridor", "Corridor", "4.30 x 1.20", [7.6, 11.8, -9.0, -7.83], "marble"),
    R("living", "Living", "4.10 x 4.30", [3.5, 7.5, -9.0, -4.7], "marble"),
    R("kitchen", "Kitchen + Dining", "4.13 x 3.05", [3.5, 7.5, -4.7, -1.65], "marble"),
    R("balcony", "Balcony", "7.60 x 1.50", [1.75, 3.24, -8.33, -0.83], "deck"),
    R("powder", "Powder room", "2.90 x 1.10", [7.67, 10.46, -7.72, -6.64], "stone"),
    R("bath", "Bath", "2.90 x 1.65", [7.67, 10.46, -6.53, -4.95], "stone"),
    R("lobby", "Corridor", "2.50 x 1.20", [10.6, 11.8, -7.8, -5.1], "marble"),
    R("bedroom2", "Bedroom 2", "3.60 x 3.25", [8.3, 11.8, -4.2, -1.0], "oak"),
    R("vestibule", "Bedroom 3 lobby", "-", [11.92, 13.29, -6.48, -5.04], "oak"),
    R("bedroom3", "Bedroom 3", "3.80 x 3.00", [12.21, 15.95, -5.0, -2.05], "oak"),
    R("passage", "Service passage", "-", [11.92, 13.0, -7.79, -6.59], "marble"),
    R("laundry", "Laundry", "1.10 x 1.15", [12.01, 13.0, -9.02, -7.9], "stone"),
    R("maid", "Maid's room", "2.25 x 2.10", [13.11, 15.63, -7.81, -5.74], "oak"),
    R("maid_bath", "Maid's bath", "2.50 x 1.10", [13.11, 15.63, -9.02, -7.94], "stone"),
    R("wiw", "Walk-in wardrobe", "2.13 x 1.20", [5.49, 8.69, -10.99, -9.13], "oak"),
    R("master", "Master bedroom", "4.00 x 4.10", [1.43, 5.36, -13.47, -9.43], "oak"),
    R("master_bath", "Master bath", "3.15 x 1.85", [6.12, 9.02, -13.47, -11.71], "stone"),
    R("balcony2", "Master balcony", "3.10 x 1.30", [-0.3, 1.18, -13.6, -10.5], "deck"),
]
floors = [{"box": box(n), "finish": "marble"} for n in ("FLR_a", "FLR_b", "FLR_c", "FLR_d", "FLR_e", "FLR_f")]
floors += [{"box": box(n), "finish": "stone"} for n in ("FLR_bt", "FLR_pw", "FLR_mb", "FLR_db")]
floors += [{"box": box(n), "finish": "deck"} for n in ("BAL_floor", "BAL_floor2")]
floors += [{"box": box(n), "finish": "bronze"} for n in ("BAL_threshold", "BAL_threshold2")]
ceilings = [box(n) for n in sorted(G) if n.startswith("CEIL_")] + [box("BAL_soffit"), box("BAL_soffit2")]
balustrades = [{"glass": box(f"BAL_glass_{s}"), "rail": box(f"BAL_rail_{s}")} for s in "nsw"]
balustrades += [{"glass": [-0.335, -0.323, -13.668, -10.47, -0.05, 1.04], "rail": [-0.345, -0.313, -13.668, -10.47, 1.04, 1.08]},
                {"glass": [-0.313, 1.2, -13.668, -13.656, -0.05, 1.04], "rail": [-0.313, 1.2, -13.678, -13.646, 1.04, 1.08]}]
def mat_of(n):
    if "_top" in n or "_splash" in n: return "marble"
    if "hob" in n: return "blackglass"
    if "sink" in n: return "steel"
    if "plinth" in n: return "black"
    if "_p" in n and n.startswith("WARD"): return "bronze"
    return "oak"
builtins = [{"id": n, "box": box(n), "mat": mat_of(n)} for n in sorted(G) if n.startswith(("KIT_", "WARD_")) and n != "KIT_tap"]
builtins.append({"id": "DOOR_entry", "box": box("DOOR_entry"), "mat": "walnut"})

# furniture: centre x,y in plan metres; yaw = the way its front faces (0 north, 90 west, 180 south, -90 east); w across, d deep
F = lambda t, x, y, yaw, w, d, **k: dict(type=t, x=x, y=y, yaw=yaw, w=w, d=d, **k)
furniture = [
    F("sofa", 5.45, -5.50, 180, 2.6, 0.95, room="living"), F("tv", 5.70, -9.006, 0, 1.4, 0.028, z=1.02, h=0.82),
    F("console", 5.70, -8.81, 0, 1.8, 0.44, h=0.5), F("rug", 5.375, -7.135, 0, 3.45, 2.03),
    F("coffee_round", 5.45, -7.00, 0, 0.9, 0.9, h=0.36), F("lounge_chair", 4.10, -7.15, -90, 0.75, 0.8),
    F("side_table", 3.88, -5.60, 0, 0.42, 0.42, h=0.6), F("plant", 3.90, -8.62, 0, 0.5, 0.5, h=1.5),
    F("dining_table", 5.35, -3.30, 0, 2.0, 0.96, h=0.755), F("pendant", 5.35, -3.30, 0, 1.2, 0.3, z=2.25),
    *[F("dining_chair", x, y, a, 0.48, 0.52) for x, y, a in ((4.75, -2.58, 180), (5.35, -2.58, 180), (5.95, -2.58, 180), (4.75, -4.02, 0), (5.35, -4.02, 0), (5.95, -4.02, 0))],
    F("bed", 9.31, -2.60, -90, 1.6, 2.12, room="bedroom2"), F("nightstand", 8.46, -1.55, -90, 0.5, 0.42), F("nightstand", 8.46, -3.65, -90, 0.5, 0.42),
    F("tv", 11.796, -2.60, 90, 1.3, 0.028, z=1.0, h=0.71),
    F("bed", 14.92, -3.50, 90, 1.6, 2.12, room="bedroom3"), F("nightstand", 15.77, -2.45, 90, 0.42, 0.42), F("nightstand", 15.77, -4.55, 90, 0.42, 0.42),
    F("tv", 12.214, -3.50, -90, 1.3, 0.028, z=1.0, h=0.71),
    F("bed", 15.00, -6.68, 180, 0.9, 1.9, room="maid"), F("nightstand", 14.25, -5.93, 180, 0.42, 0.4),
    F("bed", 3.40, -12.42, 0, 1.8, 2.12, room="master"), F("nightstand", 2.25, -13.26, 0, 0.5, 0.44), F("nightstand", 4.55, -13.26, 0, 0.5, 0.44),
    F("bench", 3.40, -11.08, 0, 1.4, 0.42, h=0.45), F("tv", 3.40, -9.4345, 180, 1.3, 0.027, z=1.0, h=0.71), F("armchair", 2.15, -10.1, -135, 0.75, 0.8),
    F("rug", 3.40, -11.6, 0, 2.6, 1.6),
    F("vanity", 8.15, -13.235, 0, 1.5, 0.49), F("wc", 8.765, -12.15, 90, 0.36, 0.53), F("shower_glass", 7.205, -12.645, 0, 0.01, 0.589), F("rain", 6.62, -12.60, 0, 0.3, 0.3),
    F("vanity", 9.95, -5.185, 180, 0.8, 0.49), F("wc", 9.15, -5.205, 180, 0.36, 0.53), F("shower_glass", 8.75, -5.61, 0, 0.01, 0.479), F("rain", 8.20, -5.95, 0, 0.3, 0.3),
    F("vanity", 7.905, -7.18, -90, 0.6, 0.49), F("wc", 10.205, -7.18, 90, 0.36, 0.53),
    F("wc", 13.365, -8.45, -90, 0.36, 0.53), F("vanity", 14.30, -8.785, 0, 0.6, 0.49), F("shower_glass", 14.955, -8.735, 0, 0.01, 0.571), F("rain", 15.30, -8.55, 0, 0.3, 0.3),
    F("washer_stack", 12.475, -8.695, 0, 0.65, 0.65, h=1.7),
    F("console", 9.593, -10.05, -90, 0.8, 0.294, h=0.84, hung=True), F("mirror", 9.449, -10.05, -90, 0.7, 0.006, z=1.05, h=1.0),
    F("bistro_set", 2.45, -6.75, 0, 1.2, 1.2), F("plant", 2.40, -1.30, 0, 0.5, 0.5, h=1.3), F("plant", 2.40, -7.85, 0, 0.5, 0.5, h=1.3),
    F("plant", 0.25, -13.15, 0, 0.5, 0.5, h=1.3), F("lounge_chair", 0.45, -11.6, -90, 0.75, 0.8, outdoor=True),
]
sheers = [{"x": 3.60, "y0": -1.80, "y1": -1.10}, {"x": 3.60, "y0": -8.30, "y1": -7.60}, {"y": -1.08, "x0": 8.88, "x1": 9.45}, {"y": -1.08, "x0": 10.60, "x1": 11.15},
          {"y": -2.12, "x0": 13.08, "x1": 13.60}, {"y": -2.12, "x0": 14.85, "x1": 15.37}, {"x": 1.52, "y0": -11.05, "y1": -10.52}, {"x": 1.52, "y0": -12.88, "y1": -12.35}]
downlights = [[4.4, -2.0], [6.4, -2.0], [4.4, -3.8], [6.4, -3.8], [4.4, -5.6], [6.6, -5.6], [4.4, -7.4], [6.6, -7.4], [5.5, -8.5], [8.6, -8.4], [10.3, -8.4], [11.2, -6.0],
              [11.9, -7.2], [10.4, -10.0], [9.8, -1.8], [9.8, -3.6], [13.4, -3.0], [14.9, -4.2], [12.6, -5.8], [14.3, -6.8], [14.4, -8.5], [12.45, -8.45], [9.4, -5.7],
              [9.0, -7.2], [7.2, -10.3], [6.4, -10.3], [2.4, -10.4], [4.4, -10.4], [2.4, -12.4], [4.4, -12.4], [6.65, -12.5], [8.2, -12.6]]
spots = {"entry": [10.45, -10.4, 0], "living": [7.0, -5.0, 138], "kitchen": [6.9, -4.6, 38], "master": [5.0, -10.0, 135], "mbath": [7.9, -12.0, 180],
         "bed2": [11.2, -4.3, 43], "bed3": [12.6, -4.6, -52], "bath": [10.0, -5.9, 90], "maid": [13.6, -7.2, -49], "balcony": [2.5, -3.0, 150]}
tour = [
    {"stop": "entry", "label": "Foyer"},
    {"via": [[10.45, -9.6], [10.3, -8.45], [8.0, -8.45], [7.3, -8.3], [7.1, -7.0], [7.05, -6.2]]}, {"stop": "living", "label": "Living"},
    {"stop": "kitchen", "label": "Kitchen + Dining"},
    {"via": [[6.4, -4.65], [4.6, -4.67], [3.36, -4.67], [2.6, -4.2]]}, {"stop": "balcony", "label": "Balcony"},
    {"via": [[2.6, -4.2], [3.36, -4.67], [4.6, -4.67], [6.4, -4.65], [7.05, -5.0], [7.1, -6.0], [7.3, -8.3], [8.1, -8.45], [8.1, -9.07], [8.05, -9.6], [7.8, -10.3], [6.4, -10.3], [5.45, -10.2]]},
    {"stop": "master", "label": "Master bedroom"},
    {"via": [[5.45, -10.2], [6.4, -10.3], [7.95, -10.5], [7.95, -11.62]]}, {"stop": "mbath", "label": "Master bath"},
    {"via": [[7.95, -11.62], [7.95, -10.5], [8.1, -9.6], [8.1, -9.07], [8.4, -8.45], [10.3, -8.45], [11.15, -7.6], [11.15, -6.2], [10.525, -5.975]]},
    {"stop": "bath", "label": "Bath"},
    {"via": [[10.525, -5.975], [11.2, -5.6], [11.2, -5.03]]}, {"stop": "bed2", "label": "Bedroom 2"},
    {"via": [[11.2, -5.03], [11.3, -5.75], [11.865, -5.92], [12.6, -5.9], [12.6, -5.03]]}, {"stop": "bed3", "label": "Bedroom 3"},
    {"via": [[12.6, -5.03], [12.6, -5.9], [11.865, -5.92], [11.35, -6.4], [11.4, -7.15], [12.5, -7.15], [13.055, -7.15]]}, {"stop": "maid", "label": "Maid's room"},
]
data = {
    "schema": "walkthrough/1",
    "project": {"name": "Valia", "development": "Dubai Creek Harbour", "developer": "Emaar", "unit_type": "3 Bedroom Type C1", "unit": "05", "levels": "53-55",
                "areas_m2": {"suite": 140.52, "balcony": 16.90, "total": 157.42}, "areas_sqft": {"suite": 1512.54, "balcony": 181.91, "total": 1694.45}},
    "source": {"document": "Emaar Valia floor plans, page 11 (3 Bedroom Type-C1)", "scale": "traced at 178 px/m from a 144 dpi crop",
               "notes": ["Plan gives no ceiling height; 2.95 m used (door heads 2.40 m).", "Plan labels are finish-to-finish room sizes; rects are walkable interiors."]},
    "units": "metres", "axes": "x east, y north (plan rows run south as y goes negative), z up; origin top-left of the plan crop",
    "levels": [{
        "id": "L53-55", "name": "Levels 53-55 · Unit 05", "elevation": 0.0, "ceiling": CH, "door_height": DH, "stairs": [],
        "bounds": [-0.5, 16.3, -13.9, -0.6], "minimap_viewbox": [-0.5, 0.6, 16.9, 13.3],
        "rooms": rooms, "floors": floors, "ceilings": ceilings, "walls": walls, "doors": doors, "windows": windows,
        "balustrades": balustrades, "builtins": builtins, "furniture": furniture, "sheers": sheers, "downlights": downlights,
        "spots": spots, "entry": spots["entry"], "tour": tour,
    }],
}
json.dump(data, open("/home/claude/c1w/c1_data.json", "w"), indent=1)
print("rooms", len(rooms), "walls", len(walls), "doors", len(doors), "windows", len(windows), "builtins", len(builtins), "furniture", len(furniture))
