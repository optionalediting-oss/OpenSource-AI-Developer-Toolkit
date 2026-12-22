# 3D Creation, AI Modeling & Digital Assets

## Core creation software
- [Blender](https://www.blender.org/) — modeling, sculpting, UVs, materials, animation, compositing, rendering, and Python automation.
- [Blender Skills](https://github.com/EL4CTEO/blender-skills) — reusable Blender automation skills and workflows.
- [Blender MCP](https://github.com/ahujasid/mcp-for-blender) — AI assistant integration for Blender; review permissions and source before use.

## AI image-to-3D and text-to-3D
- [TripoSR](https://github.com/VAST-AI-Research/TripoSR) — image-to-3D research implementation.
- [Stable Fast 3D](https://github.com/Stability-AI/stable-fast-3d) — image-to-3D asset generation.
- [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) — image-conditioned 3D asset generation.
- [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) — high-resolution shape and texture generation.
- [Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) — shape and PBR material generation.
- [threestudio](https://github.com/threestudio-project/threestudio) — modular research framework for diffusion-guided 3D generation.
- [Hugging Face 3D model discovery](https://huggingface.co/models?pipeline_tag=image-to-3d) — browse model cards and checkpoints.

## Rigging, animation, and effects
- [UniRig](https://github.com/VAST-AI-Research/UniRig) — automated character rigging research.
- [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) — skeletal animation runtime.
- [Effekseer](https://github.com/effekseer/Effekseer) — real-time effects authoring/runtime.

## Reconstruction and scanning
- [COLMAP](https://github.com/colmap/colmap) — structure-from-motion and multi-view stereo.
- [3D Gaussian Splatting](https://github.com/graphdeco-inria/gaussian-splatting) — view synthesis from captured imagery.
- [Open3D](https://github.com/isl-org/Open3D) — point cloud, mesh, and 3D data processing.

## Mesh and interchange
- [meshoptimizer](https://github.com/zeux/meshoptimizer) — simplification, optimization, compression, and glTF utilities.
- [Assimp](https://github.com/assimp/assimp) — import library for many 3D formats.
- [glTF Blender I/O](https://github.com/KhronosGroup/glTF-Blender-IO) — glTF import/export for Blender.
- [OpenUSD](https://openusd.org/) — framework and ecosystem for describing, composing, and exchanging 3D scene data.

## Materials and assets
- [Poly Haven](https://polyhaven.com/) — HDRIs, textures, and 3D models; check current license.
- [ambientCG](https://ambientcg.com/) — PBR materials and HDRIs; check site terms.
- [Sketchfab](https://sketchfab.com/) — 3D model platform; individual asset licenses vary.
- [Kenney Assets](https://kenney.nl/assets) — asset packs; check each pack's terms.

## Choosing a model
Compare silhouette fidelity, topology, watertightness, UV layout, PBR maps, material consistency, repeatability, inference speed, hardware, and exact model license. A visually impressive render does not guarantee a usable mesh.

## Production pipeline
1. Define scale, target platform, camera distance, and polygon/texture budget.
2. Create references and generate or model the base asset.
3. Inspect silhouette and geometry before spending time on textures.
4. Repair topology, normals, holes, intersections, and transforms.
5. Create UVs and PBR maps; verify color spaces and normal-map convention.
6. Rig and test deformation if the asset moves.
7. Add LODs, collision proxies, and compressed textures where needed.
8. Export to the target format and re-import into a clean scene.
9. Test in the actual target runtime and record source/license.

AI meshes frequently need manual cleanup, retopology, UV work, and material correction. See [the ultimate guide](../ULTIMATE-GUIDE.md) for detailed QA and hardware planning.