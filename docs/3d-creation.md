# 3D Creation, AI Modeling & Digital Assets

## Core creation software

- [Blender](https://www.blender.org/) — free, open-source 3D suite for modeling, sculpting, UVs, materials, animation, compositing, and rendering.
- [Blender Skills](https://github.com/EL4CTEO/blender-skills) — agent-oriented Blender skills and tools for scene creation, animation, rendering, and export validation.
- [Blender MCP](https://github.com/ahujasid/mcp-for-blender) — connect compatible AI assistants to Blender for prompt-assisted modeling and scene manipulation. Third-party integration.

## AI text/image-to-3D

- [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) — high-resolution 3D asset generation from text/image workflows.
- [Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) — 3D asset generation with PBR material/texture capabilities. Check model-specific terms before commercial use.
- [Official Hunyuan 3D model page](https://3d-models.hunyuan.tencent.com/) — model and asset information.
- [Hugging Face image-to-3D models](https://huggingface.co/models?pipeline_tag=image-to-3d) — discover models and inspect each model card.

## Character rigging & animation

- [UniRig](https://github.com/VAST-AI-Research/UniRig) — research project for automated character rigging.
- [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) — runtime animation library and tools for skeletal animation.
- [Effekseer](https://github.com/effekseer/Effekseer) — real-time particle/effect authoring and playback.

## 3D scanning, reconstruction & splatting

- [3D Gaussian Splatting](https://github.com/graphdeco-inria/gaussian-splatting) — reference implementation for radiance-field rendering from captured imagery.
- [COLMAP](https://github.com/colmap/colmap) — structure-from-motion and multi-view stereo reconstruction.
- [Open3D](https://github.com/isl-org/Open3D) — 3D data processing, point clouds, meshes, and visualization.

## Mesh processing & optimization

- [meshoptimizer](https://github.com/zeux/meshoptimizer) — mesh simplification, GPU cache/fetch optimization, compression, and glTF tooling.
- [Assimp](https://github.com/assimp/assimp) — import library for many 3D asset formats.
- [glTF Blender I/O](https://github.com/KhronosGroup/glTF-Blender-IO) — glTF 2.0 import/export for Blender.

## Asset libraries

- [Poly Haven](https://polyhaven.com/) — HDRIs, textures, and 3D models; review current asset license.
- [ambientCG](https://ambientcg.com/) — PBR materials, textures, and HDRIs; review site terms.
- [Sketchfab](https://sketchfab.com/) — 3D model platform; licenses vary by asset.
- [Kenney Assets](https://kenney.nl/assets) — asset packs; check terms for each pack.

## Suggested workflow

1. Block out scale and shapes in Blender.
2. Generate or source assets with appropriate rights.
3. Clean topology, normals, and mesh scale.
4. Create UVs and PBR maps.
5. Rig and animate; test skinning and motion.
6. Optimize polygons, textures, and LODs.
7. Export, re-import, and validate materials, dimensions, and animation.

AI-generated meshes often need retopology, UV work, and manual review. Model weights and output terms may differ from the code license.