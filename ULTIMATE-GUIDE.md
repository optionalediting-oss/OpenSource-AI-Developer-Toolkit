# The Ultimate Open-Source AI, 3D & Developer Guide

A practical handbook for discovering tools, selecting models, building repeatable workflows, integrating AI assistants, and shipping reliable work. This guide links to upstream projects; it does not redistribute their code, model weights, datasets, or assets.

## 1. Start here: choose a workflow

| Goal | Recommended starting point | Next steps |
|---|---|---|
| Make a 3D model from an image | TripoSR, Stable Fast 3D, TRELLIS.2, Hunyuan3D | Inspect mesh, UVs, materials; clean in Blender |
| Make a 3D model from text | Hunyuan3D, TRELLIS-family tools, hosted model demos | Generate reference image if needed; refine geometry and texture |
| Create a character | Blender + UniRig / rigging tools | Retopology, UVs, skin weights, facial rig, animation tests |
| Create a scanned environment | COLMAP + Gaussian Splatting / Open3D | Capture consistent photos, reconstruct, clean, optimize |
| Make realistic materials | Blender + Poly Haven / ambientCG | Use PBR maps and correct color space |
| Automate a 3D app | Blender MCP / Blender Skills | Use a sandbox file, inspect scripts, save checkpoints |
| Build an AI application | Ollama / vLLM / LiteLLM / provider APIs | Select model, secure keys, add rate limits and evaluation |
| Build a real-time 3D application | Godot / Wicked Engine / Bevy / O3DE | Add physics, navigation, asset optimization and profiling |

## 2. 3D creation: end-to-end pipeline

### A. Plan the asset
- Define the asset's purpose, target platform, scale, camera distance, and performance budget.
- Decide whether it is a hero asset, background prop, deforming character, environment piece, or scanned object.
- Gather references from sources whose licenses allow your intended use.
- Choose output format early: GLB/glTF is a strong interchange option; FBX, OBJ, USD, and engine-native formats may be required by specific pipelines.

### B. Generate or model
- Manual creation: Blender modeling, sculpting, curves, Geometry Nodes, and procedural materials.
- Image-to-3D: start with one clean reference image, preferably with a clear silhouette and minimal occlusion.
- Text-to-3D: use a concise prompt describing shape, proportions, material, and view; iterate with reference images.
- Multi-view reconstruction: capture overlapping photos with stable exposure and focus; avoid reflective/transparent surfaces where possible.
- Treat AI output as a starting mesh, not guaranteed production-ready geometry.

### C. Geometry cleanup
- Apply or verify object scale and transforms.
- Inspect normals, holes, non-manifold edges, intersecting shells, and duplicate vertices.
- Retopologize for clean edge flow when deformation or close-up quality matters.
- Keep topology density proportional to silhouette and deformation needs.
- Separate material regions and moving parts when useful.
- Create LODs for assets viewed at different distances.

### D. UVs and materials
- Create non-overlapping UVs unless the target pipeline intentionally uses tiling or layered materials.
- Set texel density consistently across related assets.
- Use PBR maps where supported: base color, roughness, metallic, normal, ambient occlusion, and opacity.
- Keep color data and non-color data in the correct color spaces.
- Check normal-map convention (OpenGL vs DirectX) for the destination renderer.
- Pack textures efficiently; use texture atlases or trim sheets where they make sense.

### E. Rigging and animation
- Establish a clean rest pose and consistent naming.
- Place joints at anatomical/mechanical pivots.
- Test deformation at extreme poses, not only neutral pose.
- Check weight painting around shoulders, elbows, hips, knees, fingers, and joints.
- Validate root motion, animation scale, frame rate, looping, and foot sliding.
- Use animation compression or runtime libraries where appropriate.

### F. Export and validation
- Apply intended transforms; verify forward/up axes and units.
- Export only required objects and dependencies.
- Re-import the export into a clean scene.
- Verify mesh count, material assignments, textures, animation clips, skeleton hierarchy, and bounding dimensions.
- Test in the actual target application/device. A successful export dialog is not proof of a valid asset.

## 3. AI 3D model selection

| Tool/project | Typical use | Things to verify |
|---|---|---|
| [TripoSR](https://github.com/VAST-AI-Research/TripoSR) | Fast image-to-3D experiments | Geometry quality, texture support, current license and dependencies |
| [Stable Fast 3D](https://github.com/Stability-AI/stable-fast-3d) | Image-to-3D with UV/textured output | Model access conditions, hardware, current terms |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | Image-conditioned 3D asset generation | GPU/runtime requirements, model and dependency licenses |
| [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | Shape and texture generation | Checkpoint-specific terms and VRAM |
| [Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | Shape plus PBR material workflow | Community license, regional/commercial restrictions |
| [threestudio](https://github.com/threestudio-project/threestudio) | Research framework for text/image-guided 3D | Research dependencies, reproducibility, hardware |

Do not rank models by a single demo. Compare silhouette accuracy, topology, watertightness, UV quality, texture consistency, material response, repeatability, runtime, and licensing.

## 4. Hardware planning

Hardware requirements vary by model version, resolution, precision, batch size, and software stack. Always consult the current upstream README/model card before downloading weights.

- **CPU/RAM:** enough memory for the model loader, mesh processing, Blender, and asset cache.
- **GPU/VRAM:** the main constraint for local generative models. Choose smaller checkpoints, lower resolution, quantization, or hosted inference if VRAM is limited.
- **Storage:** model checkpoints and caches can be tens of gigabytes. Keep a separate model/cache directory and monitor disk space.
- **Drivers:** align GPU driver, CUDA/ROCm, PyTorch, and model requirements. Avoid randomly mixing versions.
- **Mobile/low-power devices:** prefer cloud inference or lightweight viewers/editors; do not assume desktop AI models will run locally.

## 5. Real-time 3D stack

- **Creation:** Blender.
- **Interchange:** glTF/GLB, OpenUSD, FBX or target-specific formats.
- **Rendering/engine:** Godot, Bevy, Wicked Engine, O3DE, bgfx.
- **Physics:** Jolt Physics, Bullet, ReactPhysics3D.
- **Navigation:** Recast Navigation.
- **Animation:** ozz-animation.
- **Effects:** Effekseer.
- **Optimization:** meshoptimizer, LODs, texture compression, instancing, occlusion culling, batching.

Profile on target hardware. Watch frame time, draw calls, shader compilation, memory, streaming stalls, and GPU bandwidth—not just average FPS on a development PC.

## 6. AI agents and MCP: safe integration

1. Pick the exact application and tasks the agent must perform.
2. Use a maintained integration from its official repository.
3. Read install scripts and source before running them.
4. Use a dedicated test project, not irreplaceable production files.
5. Grant only the permissions required for the task.
6. Keep credentials in environment variables or a secret manager.
7. Review every file change, command, and generated script.
8. Save checkpoints and use version control before automation.
9. Disable network or shell access if the workflow does not need it.
10. Remove unused tokens and integrations after testing.

Useful starting points: [MCP specification](https://modelcontextprotocol.io/), [MCP servers](https://github.com/modelcontextprotocol/servers), [Blender MCP](https://github.com/ahujasid/mcp-for-blender), [Unity MCP](https://github.com/CoplayDev/unity-mcp), [Godot MCP](https://github.com/Coding-Solo/godot-mcp).

## 7. Local and hosted AI infrastructure

- **Ollama:** convenient local model runtime and API.
- **llama.cpp:** efficient inference for supported quantized models and hardware.
- **vLLM:** serving engine for high-throughput deployments.
- **LiteLLM:** unified API/proxy layer across providers.
- **Hugging Face:** model, dataset, and demo discovery.
- **Hosted provider APIs:** easiest way to start when local hardware is insufficient.

Architecture checklist:
- Keep API keys on the server; never ship secrets in browser/mobile code.
- Add authentication, quotas, rate limits, request-size limits, and timeouts.
- Validate user input and constrain tool permissions.
- Log usage without storing sensitive prompts unnecessarily.
- Add retries with backoff and provider fallbacks.
- Track model version, prompt version, latency, errors, and cost.
- Evaluate output quality on a representative test set before release.

## 8. Dataset and asset management

For every dataset, model, texture, HDRI, sound, font, and 3D asset, record:
- Official source URL and download date.
- Exact version, commit, or model revision.
- License and attribution requirements.
- Commercial-use and redistribution status.
- Any restrictions on modification or generated outputs.
- Checksums for large files when practical.

Never assume that a free download means unrestricted commercial use.

## 9. Quality assurance checklist

### 3D asset
- [ ] Correct scale, origin, and transforms.
- [ ] Clean silhouette and geometry.
- [ ] No unintended holes, duplicate faces, or broken normals.
- [ ] UVs and texture resolution appropriate for target.
- [ ] Materials respond correctly under different lighting.
- [ ] Rig and animation tested at extreme poses.
- [ ] LODs and collision meshes created where needed.
- [ ] Export re-imported and tested in target application.
- [ ] License and source recorded.

### AI service
- [ ] Model and dependency licenses reviewed.
- [ ] Secrets are not committed or exposed client-side.
- [ ] Authentication, rate limits, and quotas enforced.
- [ ] Input validation and abuse controls implemented.
- [ ] Timeouts, retries, and error handling tested.
- [ ] Logs avoid unnecessary personal or confidential data.
- [ ] Cost and latency measured under realistic load.
- [ ] Model updates tested before production rollout.

### Repository
- [ ] README explains purpose and setup.
- [ ] License applies only to original repository content.
- [ ] Third-party notices and links retained.
- [ ] No credentials, private files, or large unlicensed assets.
- [ ] Installation steps tested from a clean environment.
- [ ] Dependencies and versions documented.

## 10. Useful command-line patterns

These are generic examples; adapt paths and commands to each upstream project's official installation guide.

```bash
# Clone a public source repository
git clone https://github.com/OWNER/PROJECT.git
cd PROJECT

# Inspect status and recent history
git status
git log --oneline -10

# Create a clean Python environment
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

# Install only after reviewing the project's requirements
python -m pip install -r requirements.txt

# Save your own work in version control
git add .
git commit -m "Describe your changes"
```

Do not run unknown install scripts with administrator privileges. Check the repository's supported Python/runtime version first.

## 11. Learning roadmap

- **Stage 1 — Foundations:** Blender navigation, transforms, mesh editing, materials, lighting, Git basics.
- **Stage 2 — Asset pipeline:** UVs, PBR, topology, rigging, animation, GLB export.
- **Stage 3 — AI-assisted creation:** test image-to-3D models, compare results, automate repeatable Blender steps.
- **Stage 4 — Optimization:** LODs, texture budgets, mesh compression, profiling, asset validation.
- **Stage 5 — AI engineering:** APIs, local inference, agent permissions, evaluation, monitoring, deployment.

## 12. Further directories

- [3D creation resources](docs/3d-creation.md)
- [AI models and media](docs/ai-models.md)
- [Engines and graphics](docs/engines-graphics.md)
- [Agents and automation](docs/agents-automation.md)
- [APIs and datasets](docs/apis-datasets.md)
- [Maintainer's public repository index](docs/maintainer-public-repositories.md)
- [Licensing guide](docs/licensing.md)

---
This handbook is educational and is not a warranty of compatibility, security, model quality, or license suitability. Verify current details at each official upstream source.