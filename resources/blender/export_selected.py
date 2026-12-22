"""Export selected Blender objects to GLB or FBX.

Usage:
  blender -b scene.blend --python export_selected.py -- --format GLB --output //exports/selection.glb
  blender -b scene.blend --python export_selected.py -- --format FBX --output //exports/selection.fbx

Select objects before running. The script does not modify source meshes.
"""
import bpy
import argparse
import sys
from pathlib import Path

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
parser = argparse.ArgumentParser()
parser.add_argument("--format", choices=["GLB", "FBX"], default="GLB")
parser.add_argument("--output", default="//exports/selection.glb")
args = parser.parse_args(argv)

selected = list(bpy.context.selected_objects)
if not selected:
    raise RuntimeError("Nothing selected. Select one or more objects and run again.")

output = bpy.path.abspath(args.output)
Path(output).parent.mkdir(parents=True, exist_ok=True)

if args.format == "GLB":
    bpy.ops.export_scene.gltf(filepath=output, export_format="GLB", use_selection=True)
else:
    bpy.ops.export_scene.fbx(filepath=output, use_selection=True, add_leaf_bones=False)

print(f"Exported {len(selected)} selected object(s) to: {output}")
