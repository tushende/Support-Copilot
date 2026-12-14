# One-time setup on Windows. Run from inside the support-copilot folder:
#   powershell -ExecutionPolicy Bypass -File setup_windows.ps1
$ErrorActionPreference = "Stop"
Write-Host "1/4 Creating the virtual environment (.venv)..."
if (!(Test-Path .venv)) { py -3.12 -m venv .venv }
Write-Host "2/4 Upgrading pip..."
.\.venv\Scripts\python.exe -m pip install --upgrade pip --quiet
Write-Host "3/4 Installing libraries from requirements.txt..."
.\.venv\Scripts\python.exe -m pip install -r requirements.txt --quiet
if (!(Test-Path .env)) { Copy-Item .env.example .env; Write-Host "Created .env - open it and paste your Gemini API key, then run this again." }
Write-Host "4/4 Checking everything..."
.\.venv\Scripts\python.exe scripts\check_env.py
Write-Host ""
Write-Host "Now switch the environment on in this terminal with:  .\.venv\Scripts\Activate.ps1"
