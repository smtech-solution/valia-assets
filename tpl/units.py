# Page specs per unit. Coordinates in plan metres (x east, y north); yaw: 0 = north, 90 = west, -90 = east, 180 = south.
# rooms: mini-plan boxes [x0, x1, y0, y1, label]; spots: room button -> [x, y, yaw]; pano: outside.py camera (x, y, z).
U = {}
U["2bra1"] = dict(
    title="Valia 2 Bedroom Type A1 walk-through", h1="Valia, Dubai Creek Harbour · 2 Bedroom Type A1",
    sub="116.37 m² (1,252.60 sq ft) incl. balcony · built to the published floor plan",
    entry=[6.05, -8.60], pano=[14.10, -2.75, 1.50],
    rooms=[[8.29, 13.25, -5.0, -0.91, "Living"], [4.29, 8.29, -5.0, -0.51, "Kitchen"], [0.22, 4.12, -5.05, -1.55, "Master"], [0.22, 2.75, -6.85, -5.05, ""],
           [0.22, 3.27, -9.0, -6.95, "Bath"], [2.85, 6.92, -6.33, -5.05, ""], [3.5, 5.16, -8.0, -6.42, "WC"], [5.26, 6.92, -9.0, -6.33, ""], [4.29, 5.14, -5.14, -4.3, ""],
           [7.0, 9.9, -6.93, -5.11, ""], [7.0, 9.82, -9.0, -7.02, "Bath"], [9.91, 13.25, -9.0, -5.11, "Bed 2"], [13.31, 14.91, -8.9, -0.55, "Balcony"]],
    spots=[["entry", "Entrance", 6.05, -8.6, 0], ["living", "Living", 9.2, -4.4, -45], ["kitchen", "Kitchen", 8.1, -4.5, 75], ["master", "Master bedroom", 3.6, -4.5, 45],
           ["mbath", "Master bath", 2.4, -6.5, 180], ["bed2", "Bedroom 2", 10.4, -5.7, -135], ["bath2", "Bathroom 2", 8.6, -6.5, 180], ["powder", "Powder room", 6.0, -7.25, 90],
           ["balcony", "Balcony", 14.1, -5.0, 0]])
U["2bra2"] = dict(U["2bra1"], mirror=15.1, title="Valia 2 Bedroom Type A2 walk-through", h1="Valia, Dubai Creek Harbour · 2 Bedroom Type A2")
U["3bra"] = dict(
    title="Valia 3 Bedroom Type A walk-through", h1="Valia, Dubai Creek Harbour · 3 Bedroom Type A",
    sub="155.32 m² (1,671.85 sq ft) incl. balconies · built to the published floor plan",
    entry=[13.27, -7.60], pano=[10.0, 0.80, 1.50],
    rooms=[[12.7, 17.12, -4.3, -0.1, "Living"], [14.0, 17.12, -8.0, -4.3, "Kitchen"], [12.7, 14.0, -8.0, -5.65, ""], [0.43, 4.42, -4.45, -0.1, "Master"], [0.43, 3.13, -6.1, -4.45, ""],
           [0.43, 3.99, -8.0, -6.2, "Bath"], [4.58, 8.5, -4.45, -0.1, "Bed 2"], [8.66, 12.6, -4.45, -0.1, "Bed 3"], [3.24, 12.7, -5.55, -4.45, ""], [4.09, 5.71, -8.0, -5.65, "Bath"],
           [5.81, 6.94, -6.75, -5.65, ""], [7.04, 8.66, -7.45, -5.65, ""], [8.76, 10.95, -8.0, -5.65, "Maid"], [11.05, 12.6, -7.55, -5.65, "WC"],
           [1.31, 7.61, 0.06, 1.56, "Balcony"], [9.75, 16.05, 0.06, 1.56, "Balcony"]],
    spots=[["entry", "Entrance", 13.27, -7.6, 0], ["living", "Living", 13.5, -4.0, -40], ["kitchen", "Kitchen", 14.0, -4.7, -140], ["master", "Master bedroom", 3.85, -3.9, 45],
           ["mbath", "Master bath", 2.3, -5.75, 180], ["bed2", "Bedroom 2", 5.1, -3.95, -45], ["bed3", "Bedroom 3", 9.2, -3.95, -45], ["bath", "Bathroom", 5.1, -5.1, 180],
           ["maid", "Maid's room", 9.5, -5.1, 180], ["powder", "Powder room", 12.25, -5.1, 180], ["balcony", "Balcony", 13.5, 0.8, -90]])
U["3brb"] = dict(
    title="Valia 3 Bedroom Type B walk-through", h1="Valia, Dubai Creek Harbour · 3 Bedroom Type B",
    sub="153.49 m² (1,652.15 sq ft) incl. balconies · built to the published floor plan",
    entry=[3.37, -7.40], pano=[8.0, 0.80, 1.50],
    rooms=[[0.19, 3.94, -4.0, -0.1, "Living"], [0.19, 2.84, -7.75, -4.0, "Kitchen"], [2.92, 4.07, -7.75, -5.45, ""], [4.07, 8.24, -4.2, -0.1, "Bed 2"], [8.34, 12.65, -4.2, -0.1, "Bed 3"],
           [12.75, 16.4, -3.75, -0.1, "Master"], [12.75, 16.4, -5.45, -3.75, ""], [12.75, 16.4, -7.75, -5.55, "Bath"], [4.07, 12.65, -5.45, -4.2, ""], [4.17, 5.98, -7.2, -5.45, "WC"],
           [6.08, 8.24, -7.75, -5.45, "Maid"], [8.34, 9.56, -7.75, -5.45, ""], [9.66, 10.8, -6.45, -5.45, ""], [10.9, 12.65, -7.75, -5.45, "Bath"],
           [0.19, 3.08, 0.06, 1.56, ""], [5.14, 11.35, 0.06, 1.56, "Balcony"], [13.45, 16.4, 0.06, 1.56, ""]],
    spots=[["entry", "Entrance", 3.37, -7.4, 0], ["living", "Living", 3.5, -4.3, 45], ["kitchen", "Kitchen", 3.4, -4.6, 135], ["bed2", "Bedroom 2", 7.55, -3.9, 45],
           ["bed3", "Bedroom 3", 11.75, -3.9, 45], ["master", "Master bedroom", 13.25, -4.0, -30], ["mbath", "Master bath", 15.1, -5.0, 180], ["bath", "Bathroom", 11.4, -5.0, 180],
           ["maid", "Maid's room", 6.6, -5.0, 180], ["powder", "Powder room", 4.85, -5.0, 180], ["balcony", "Balcony", 8.0, 0.8, 90]])
U["1brb"] = dict(
    title="Valia 1 Bedroom Type B walk-through", h1="Valia, Dubai Creek Harbour · 1 Bedroom Type B",
    sub="75.89 m² (816.88 sq ft) incl. balcony · built to the published floor plan",
    entry=[5.05, -7.50], pano=[4.4, 0.80, 1.50],
    rooms=[[0.58, 4.34, -4.75, -0.1, "Bedroom"], [4.43, 8.13, -4.75, -0.1, "Living"], [4.43, 8.13, -7.83, -4.75, "Kitchen"], [0.58, 2.36, -7.83, -4.85, "Bath"],
           [2.46, 4.4, -6.04, -4.85, ""], [2.46, 3.9, -6.9, -6.04, ""], [4.03, 5.6, -7.83, -6.04, ""], [1.27, 7.57, 0.06, 1.56, "Balcony"]],
    spots=[["entry", "Entrance", 5.05, -7.5, 0], ["living", "Living", 5.0, -4.4, -45], ["kitchen", "Kitchen", 5.0, -5.2, -135], ["bed", "Bedroom", 3.7, -4.3, 45],
           ["bath", "Bathroom", 2.9, -5.4, 90], ["balcony", "Balcony", 4.4, 0.8, -90]])
U["1bra2"] = dict(
    mirror=7.85, title="Valia 1 Bedroom Type A2 walk-through", h1="Valia, Dubai Creek Harbour · 1 Bedroom Type A2",
    sub="76.28 m² (821 sq ft) incl. balcony · built to the published floor plan",
    entry=[3.92, -6.90], pano=[3.9, 0.70, 1.50],
    rooms=[[0, 3.9, -4.7, 0, "Living"], [4.05, 7.85, -4, 0, "Bed"], [0, 3.1, -7.2, -4.7, "Kitchen"], [3.1, 4.5, -7.2, -5.1, ""], [3.9, 6.1, -5.1, -4, ""],
           [6.1, 7.85, -5.1, -4, ""], [4.85, 7.85, -7.1, -5.1, "Bath"], [0.78, 7.08, 0.06, 1.45, "Balcony"]],
    spots=[["entry", "Entrance", 3.92, -6.9, 0], ["living", "Living", 2.4, -3.4, -20], ["kitchen", "Kitchen", 2.2, -5.2, 135], ["bed", "Bedroom", 5.4, -2.6, -30],
           ["bath", "Bathroom", 6.3, -5.55, 180], ["laundry", "Laundry", 5.3, -4.6, -90], ["balcony", "Balcony", 3.9, 0.75, 0]])
