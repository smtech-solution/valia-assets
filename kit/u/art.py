def art_on_wall(i, img, c, wall, face, w=0.60, h=0.80, zc=1.62):
    """Framed print on a wall. face: '+x','-x','+y','-y' = direction the art faces (into the room); wall = wall face coordinate."""
    pm = bpy.data.materials.new(f"print{i}"); pm.use_nodes = True; pnt = pm.node_tree; pb = pnt.nodes["Principled BSDF"]
    it = pnt.nodes.new("ShaderNodeTexImage"); it.image = _img(img); pnt.links.new(it.outputs["Color"], pb.inputs["Base Color"])
    pb.inputs["Roughness"].default_value = 0.8
    sgn = 1 if face[0] == "+" else -1; ax = face[1]
    def off(a, b): return (wall + sgn * a, wall + sgn * b) if sgn > 0 else (wall + sgn * b, wall + sgn * a)
    d = Vector((-sgn, 0, 0)) if ax == "x" else Vector((0, -sgn, 0))
    u0, u1, z0, z1 = c - w / 2, c + w / 2, zc - h / 2, zc + h / 2
    def box(nm, a, b, p0, p1, q0, q1, m):
        if ax == "x": return slab(nm, a, b, p0, p1, q0, q1, m, bev=0.002 if m is not pm else 0.0, part=f"ART{i}", kind="hung", d=d)
        return slab(nm, p0, p1, a, b, q0, q1, m, bev=0.002 if m is not pm else 0.0, part=f"ART{i}", kind="hung", d=d)
    a, b = off(0.006, 0.032); cv = box(f"ART{i}_canvas", a, b, u0 + 0.025, u1 - 0.025, z0 + 0.025, z1 - 0.025, pm)
    uvl = cv.data.uv_layers["UVMap"]
    for poly in cv.data.polygons:
        for li in poly.loop_indices:
            co = cv.data.vertices[cv.data.loops[li].vertex_index].co; u = co.y if ax == "x" else co.x
            uu = (u - (u0 + 0.025)) / (w - 0.05); uu = uu if (ax == "x") == (sgn > 0) else 1 - uu
            uvl.data[li].uv = (uu, (co.z - (z0 + 0.025)) / (h - 0.05))
    a, b = off(0.006, 0.040)
    for nm, p0, p1, q0, q1 in (("l", u0, u0 + 0.025, z0, z1), ("r", u1 - 0.025, u1, z0, z1), ("b", u0 + 0.025, u1 - 0.025, z0, z0 + 0.025), ("t", u0 + 0.025, u1 - 0.025, z1 - 0.025, z1)):
        box(f"ART{i}_frame_{nm}", a, b, p0, p1, q0, q1, M["frame"])
