# 3D Creation, AI Modeling & Digital Assets

## Creation software & automation
- [Blender](https://www.blender.org/) — free/open-source 3D suite for modeling, sculpting, UVs, materials, animation, compositing, and rendering.
- [Blender Skills](https://github.com/EL4CTEO/blender-skills) — agent-oriented Blender skills and tools for scene creation, animation, rendering, and export validation.
- [Blender MCP](https://github.com/ahujasid/mcp-for-blender) — connect compatible AI assistants to Blender for prompt-assisted modeling and scene manipulation; third-party integration.

## AI text/image-to-3D
- [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) — high-resolution 3D asset generation.
- [Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) — 3D asset generation with PBR material/texture capabilities. Check model terms before commercial use.
- [Official Hunyuan 3D models](https://3d-models.hunyuan.tencent.com/)
- [Hugging Face image-to-3D models](https://huggingface.co/models?pipeline_tag=image-to-3d)

## Character rigging & animation
- [UniRig](https://github.com/VAST-AI-Research/UniRig) — automated character rigging research.
- [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) — skeletal animation runtime and tools.
- [Effekseer](https://github.com/effekseer/Effekseer) — real-time particle/effect authoring and playback.

## Scanning, reconstruction & splatting
- [3D Gaussian Splatting](https://github.com/graphdeco-inria/gaussian-splatting) — radiance-field rendering from captured imagery.
- [COLMAP](https://github.com/colmap/colmap) — structure-from-motion and multi-view stereo reconstruction.
- [Open3D](https://github.com/isl-org/Open3D) — point clouds, meshes, and 3D data processing.

## Mesh processing
- [meshoptimizer](https://github.com/zeux/meshoptimizer) — mesh simplification, GPU cache/fetch optimization, compression, and glTF tooling.
- [Assimp](https://github.com/assimp/assimp) — import library for many 3D formats.
- [glTF Blender I/O](https://github.com/KhronosGroup/glTF-Blender-IO) — glTF import/export for Blender.

## Asset libraries
- [Poly Haven](https://polyhaven.com/) — HDRIs, textures, 3D models; review current license.
- [ambientCG](https://ambientcg.com/) — PBR materials, textures, HDRIs; review site terms.
- [Sketchfab](https://sketchfab.com/) — 3D model platform; licenses vary per asset.
- [Kenney Assets](https://kenney.nl/assets) — asset packs; check pack terms.

## Practical pipeline
1. Block out scale and shapes in Blender.
2. Generate or source assets with appropriate rights.
3. Clean topology, normals, and scale.
4. Create UVs and PBR maps.
5. Rig/animate and test skinning.
6. Optimize polygons, textures, and LODs.
7. Export, re-import, and validate.

AI meshes commonly need retopology, UV work, and manual review. Model weights and generated-output terms may differ from code licenses.