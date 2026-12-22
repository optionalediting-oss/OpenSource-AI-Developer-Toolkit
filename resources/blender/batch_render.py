"""Render the currently open Blender scene from the command line.

Usage:
  blender -b your_scene.blend --python batch_render.py
  blender -b your_scene.blend --python batch_render.py -- --output //renders/frame_#### --format PNG --samples 64

The script changes render settings in memory and writes rendered frames.
"""
import bpy
import argparse
import sys
from pathlib import Path

def arguments():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="//renders/frame_####")
    parser.add_argument("--format", choices=["PNG", "JPEG", "OPEN_EXR"], default="PNG")
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--start", type=int, default=None)
    parser.add_argument("--end", type=int, default=None)
    return parser.parse_args(argv)

args = arguments()
scene = bpy.context.scene
scene.render.filepath = args.output
scene.render.image_settings.file_format = args.format
scene.render.resolution_percentage = 100

# Cycles-only setting; Eevee scenes safely skip it.
if scene.render.engine == "CYCLES":
    scene.cycles.samples = max(1, args.samples)

if args.start is not None:
    scene.frame_start = args.start
if args.end is not None:
    scene.frame_end = args.end

Path(bpy.path.abspath(scene.render.filepath)).parent.mkdir(parents=True, exist_ok=True)
print(f"Rendering frames {scene.frame_start}..{scene.frame_end} to {scene.render.filepath}")
bpy.ops.render.render(animation=True)
