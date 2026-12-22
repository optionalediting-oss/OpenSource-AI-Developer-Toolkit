"""Print a basic audit of mesh objects in the current Blender file.

Run inside Blender: Scripting > open this file > Run Script
or: blender -b scene.blend --python mesh_audit.py
"""
import bpy

print("\n=== MESH AUDIT ===")
total_polygons = 0
for obj in sorted(bpy.context.scene.objects, key=lambda item: item.name.lower()):
    if obj.type != "MESH":
        continue
    mesh = obj.data
    polygons = len(mesh.polygons)
    total_polygons += polygons
    dims = tuple(round(float(v), 3) for v in obj.dimensions)
    material_slots = len(obj.material_slots)
    missing_materials = sum(1 for slot in obj.material_slots if slot.material is None)
    scale_ok = all(abs(float(v) - 1.0) < 1e-4 for v in obj.scale)
    print(
        f"{obj.name}: verts={len(mesh.vertices)}, faces={polygons}, "
        f"dimensions={dims}, material_slots={material_slots}, "
        f"empty_slots={missing_materials}, unit_scale={scale_ok}"
    )
print(f"TOTAL POLYGONS: {total_polygons}")
print("Note: this is a quick structural check, not a full topology/UV validation.")
