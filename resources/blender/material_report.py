"""List materials and users in the current Blender file."""
import bpy

print("\n=== MATERIAL REPORT ===")
for material in sorted(bpy.data.materials, key=lambda item: item.name.lower()):
    users = [obj.name for obj in bpy.data.objects if any(slot.material == material for slot in obj.material_slots)]
    print(f"{material.name}: users={len(users)} [{', '.join(users)}]")
print(f"Total materials: {len(bpy.data.materials)}")
