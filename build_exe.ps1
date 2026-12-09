# Builds llama_addon_omni_neo.exe next to this script, in dist\.
#   From Omni-Neo:  powershell -ExecutionPolicy Bypass -File addons\llama\build_exe.ps1
#   From this repo: powershell -ExecutionPolicy Bypass -File .\build_exe.ps1
$ErrorActionPreference = 'Stop'
$addon = $PSScriptRoot
$omni = Split-Path (Split-Path $addon)
if (Test-Path (Join-Path $omni 'Cargo.toml')) {
	$work = Join-Path $omni 'target\addon-build\llama'
	$venv = Join-Path $omni 'target\addon-build\venv'
} else {
	$work = Join-Path $addon '.build\work'
	$venv = Join-Path $addon '.build\venv'
}
$py = Join-Path $venv 'Scripts\python.exe'

if (-not (Test-Path $py)) {
	python -m venv $venv
	& $py -m pip install -q --upgrade pip
}
& $py -m pip install -q "pyinstaller>=6.10"
if ($LASTEXITCODE) { throw 'pip install failed' }

$sep = ';'
& $py -m PyInstaller --noconfirm --clean --onefile --console `
	--name llama_addon_omni_neo `
	--distpath (Join-Path $addon 'dist') --workpath $work --specpath $work `
	--add-data "$(Join-Path $addon 'addon.json')${sep}." `
	--add-data "$(Join-Path $addon 'pathsModels.txt')${sep}." `
	--add-data "$(Join-Path $addon 'skill')${sep}skill" `
	(Join-Path $addon 'exe_main.py')
if ($LASTEXITCODE) { throw 'PyInstaller failed' }
Get-Item (Join-Path $addon 'dist\llama_addon_omni_neo.exe') | ForEach-Object { "{0} ({1:N1} MB)" -f $_.FullName, ($_.Length / 1MB) }
