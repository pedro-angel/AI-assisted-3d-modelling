import bpy
import bmesh
import math


def create_neg_parametric_disc(
    diameter=25.0, thickness=2.5, segments=64, arc_resolution=16
):
    """Create a parametric disc with a concave side wall profile.

    Generates a manifold, watertight mesh suitable for 3D printing.

    Args:
        diameter (float): Outer diameter at the top and bottom faces.
        thickness (float): Height (thickness) of the disc.
        segments (int): Angular resolution along the rotation.
        arc_resolution (int): Resolution of the inward edge arc.
    """

    obj_name = "NegParametricDisc"

    if obj_name in bpy.data.objects:
        old_obj = bpy.data.objects[obj_name]
        old_mesh = old_obj.data
        bpy.data.objects.remove(old_obj, do_unlink=True)
        if old_mesh:
            bpy.data.meshes.remove(old_mesh)

    mesh = bpy.data.meshes.new(obj_name)
    obj = bpy.data.objects.new(obj_name, mesh)
    bpy.context.collection.objects.link(obj)

    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)

    bm = bmesh.new()
    R = diameter / 2.0
    h = thickness / 2.0

    profile_verts = []
    profile_verts.append(bm.verts.new((0.0, 0.0, h)))
    profile_verts.append(bm.verts.new((R, 0.0, h)))

    start_angle = math.pi / 2.0
    end_angle = -math.pi / 2.0

    for i in range(1, arc_resolution):
        t = i / arc_resolution
        angle = start_angle + (end_angle - start_angle) * t
        px = R - h * math.cos(angle)
        pz = h * math.sin(angle)
        profile_verts.append(bm.verts.new((px, 0.0, pz)))

    profile_verts.append(bm.verts.new((R, 0.0, -h)))
    profile_verts.append(bm.verts.new((0.0, 0.0, -h)))

    profile_edges = []
    for i in range(len(profile_verts) - 1):
        try:
            edge = bm.edges.new((profile_verts[i], profile_verts[i + 1]))
            profile_edges.append(edge)
        except ValueError:
            pass  # Ignore duplicates created by the spin operation

    # When spinning open edges there may still be a seam, so remove doubles.
    bmesh.ops.spin(
        bm,
        geom=profile_edges + profile_verts,
        axis=(0.0, 0.0, 1.0),
        angle=-2 * math.pi,
        steps=segments,
        cent=(0.0, 0.0, 0.0),
        use_duplicate=False,
    )

    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.001)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    bm.to_mesh(mesh)
    bm.free()

    print(f"Created {obj_name} (Concave) with D={diameter}, T={thickness}")


# ------------------------------------------------------------------------
# PARAMETERS
# ------------------------------------------------------------------------
DISC_DIAMETER = 25.0
DISC_THICKNESS = DISC_DIAMETER / 10.0  # 2.5
RESOLUTION = 64
ARC_RESOLUTION = 16


if __name__ == "__main__":
    create_neg_parametric_disc(
        diameter=DISC_DIAMETER,
        thickness=DISC_THICKNESS,
        segments=RESOLUTION,
        arc_resolution=ARC_RESOLUTION,
    )
