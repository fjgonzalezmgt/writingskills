$ErrorActionPreference = "Stop"

$SkillName = "write-articles-books"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$CodexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME ".codex" }
$SkillsDir = Join-Path $CodexHome "skills"
$InstallDir = Join-Path $SkillsDir $SkillName

$SkillFile = Join-Path $ScriptDir "SKILL.md"
if (-not (Test-Path -LiteralPath $SkillFile)) {
    throw "SKILL.md no se encontro junto a este instalador."
}

New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null

if (Test-Path -LiteralPath $InstallDir) {
    Get-ChildItem -LiteralPath $InstallDir -Recurse -Force | ForEach-Object {
        $_.Attributes = "Normal"
    }
    Remove-Item -LiteralPath $InstallDir -Recurse -Force
}

New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null

Copy-Item -LiteralPath $SkillFile -Destination $InstallDir -Force

foreach ($Item in @("scripts", "assets", "references", "agents")) {
    $Source = Join-Path $ScriptDir $Item
    if (Test-Path -LiteralPath $Source) {
        Copy-Item -LiteralPath $Source -Destination $InstallDir -Recurse -Force
    }
}

Write-Host "Instalado $SkillName en $InstallDir"
