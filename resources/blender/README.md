# Blender scripts

Run these scripts inside Blender via **Scripting → Open → Run Script**, or in background mode:

```bash
blender -b scene.blend --python batch_render.py
blender -b scene.blend --python mesh_audit.py
```

For command-line options, append `--` followed by arguments after the script path. Example:

```bash
blender -b scene.blend --python batch_render.py -- --output //renders/frame_#### --samples 32
```

Always test on a duplicate .blend file first. Export scripts use Blender's built-in glTF and FBX exporters.
