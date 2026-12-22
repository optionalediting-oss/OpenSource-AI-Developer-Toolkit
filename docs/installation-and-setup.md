# Installation & Setup Handbook

## Before installing any tool
1. Open the official repository and read its README.
2. Check license, release history, supported operating systems, and known issues.
3. Check required Python, Node, CMake, compiler, GPU driver, CUDA/ROCm, and application versions.
4. Prefer a tagged release or documented commit over an unknown fork.
5. Use a virtual environment or container where practical.
6. Review install scripts before execution; avoid administrator/root permissions unless necessary.
7. Record the exact versions that worked.

## Python project baseline

```bash
python --version
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Only install dependencies using the upstream project's documented command. A `requirements.txt` file is not proof that dependencies are safe or current.

## Git workflow

```bash
git clone https://github.com/OWNER/PROJECT.git
cd PROJECT
git status
git log --oneline -10
git switch -c experiment/my-test
```

Keep experimental changes on a branch. Do not commit secrets, generated model weights, large caches, or third-party assets without rights.

## GPU and model setup
- Confirm GPU model, VRAM, driver, and supported compute stack.
- Read the model card for memory and runtime requirements.
- Start with a small example and default resolution.
- Monitor GPU memory and disk cache.
- Avoid mixing PyTorch/CUDA versions without checking compatibility.
- Use lower-resolution or hosted inference if the local device cannot handle the model.

## Blender setup
- Download Blender from the official website.
- Keep add-ons and scripts in a separate test profile when possible.
- Check add-on compatibility with your Blender version.
- Test Python scripts on a disposable copy of a .blend file.
- Save versioned backups before batch operations.

## Troubleshooting order
1. Capture the complete error and version information.
2. Reproduce with the smallest official example.
3. Verify Python/runtime and GPU driver compatibility.
4. Reinstall in a clean environment rather than repeatedly patching dependencies.
5. Search official issues and release notes.
6. Report a minimal reproduction to upstream maintainers.

## Security
Never paste API keys into source files, prompts, public issues, screenshots, or client-side apps. Use environment variables or secret managers and rotate any exposed credential immediately.