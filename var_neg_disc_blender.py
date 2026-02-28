import bpy
import bmesh
import math


def create_var_neg_parametric_disc(
    diameter=25.0,
    thickness=2.5,
    wall_radius=3.75,
    rim_height=0.4,
    segments=64,
    arc_resolution=32,
):
    """Create a concave disc with vertical rims and a curved wall.

    This generates a manifold mesh that suits 3D printing workflows.
    """

    obj_name = "VarNegParametricDisc"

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

    h_arc_start = h - rim_height

    if wall_radius < h_arc_start:
        wall_radius = h_arc_start

    dist_to_center = math.sqrt(wall_radius**2 - h_arc_start**2)
    Xc = R + dist_to_center

    theta_start = math.atan2(h_arc_start, -dist_to_center)
    theta_end = math.atan2(-h_arc_start, -dist_to_center)
    if theta_end < 0:
        theta_end += 2 * math.pi

    profile_verts = []
    profile_verts.append(bm.verts.new((0.0, 0.0, h)))  # Center top
    profile_verts.append(bm.verts.new((R, 0.0, h)))    # Rim top
    profile_verts.append(
        bm.verts.new((R, 0.0, h_arc_start))
    )
    # Rim bottom / arc start

    for i in range(1, arc_resolution):
        t = i / arc_resolution
        angle = theta_start + (theta_end - theta_start) * t
        px = Xc + wall_radius * math.cos(angle)
        pz = wall_radius * math.sin(angle)
        profile_verts.append(bm.verts.new((px, 0.0, pz)))

    profile_verts.append(
        bm.verts.new((R, 0.0, -h_arc_start))
    )
    # Arc end / rim top
    profile_verts.append(bm.verts.new((R, 0.0, -h)))
    # Rim bottom
    profile_verts.append(bm.verts.new((0.0, 0.0, -h)))
    # Center bottom

    profile_edges = []
    for i in range(len(profile_verts) - 1):
        try:
            profile_edges.append(
                bm.edges.new((profile_verts[i], profile_verts[i + 1]))
            )
        except ValueError:
            pass  # Prevent duplicate edges from stopping the loop

    # Roughly the same combinatorial pattern as the other scripts
    bmesh.ops.spin(
        bm,
        geom=profile_edges + profile_verts,
        axis=(0.0, 0.0, 1.0),
        angle=-2 * math.pi,
        steps=segments,
        cent=(0.0, 0.0, 0.0),
        use_duplicate=False,
    )

    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    bm.to_mesh(mesh)
    bm.free()

    print(
        f"Created {obj_name} with Rims={rim_height}, Arc Radius={wall_radius}"
    )


# PARAMETERS
DISC_DIAMETER = 25.0
DISC_THICKNESS = 2.9
RIM_HEIGHT_MM = 0.6
DEFAULT_WALL_RADIUS = DISC_THICKNESS * 1.25
RESOLUTION = 128


if __name__ == "__main__":
    create_var_neg_parametric_disc(
        diameter=DISC_DIAMETER,
        thickness=DISC_THICKNESS,
        wall_radius=DEFAULT_WALL_RADIUS,
        rim_height=RIM_HEIGHT_MM,
        segments=RESOLUTION,
    )
