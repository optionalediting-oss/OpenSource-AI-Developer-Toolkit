$ErrorActionPreference = "Stop"
$Python = if ($env:PYTHON_BIN) { $env:PYTHON_BIN } else { "py" }
$EnvDir = if ($env:ENV_DIR) { $env:ENV_DIR } else { ".venv" }
& $Python -m venv $EnvDir
& "$EnvDir\Scripts\python.exe" -m pip install --upgrade pip setuptools wheel
& "$EnvDir\Scripts\python.exe" -m pip install requests pillow pyyaml
Write-Host "Environment ready. Activate with: .\$EnvDir\Scripts\Activate.ps1"
