# Antigravity Skills & Plugins Installer for Windows (PowerShell)
param (
    [ValidateSet("global", "workspace")]
    [string]$Target = "global",
    [string]$Branch = "skills_new_2026_12"
)

$ErrorActionPreference = "Stop"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " Antigravity Skills Ecosystem Installer   " -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

$CurrentDir = if ($MyInvocation.MyCommand.Path) { Split-Path -Parent $MyInvocation.MyCommand.Path } else { "" }
$RepoSkillsDir = if ($CurrentDir) { Join-Path $CurrentDir "skills" } else { "" }
$RepoPluginsDir = if ($CurrentDir) { Join-Path $CurrentDir "plugins" } else { "" }

if ($Target -eq "workspace") {
    $DestSkillsDir = Join-Path (Get-Location) ".agents\skills"
    $DestPluginsDir = ""
} else {
    $UserHome = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::UserProfile)
    $DestSkillsDir = Join-Path $UserHome ".gemini\config\skills"
    $DestPluginsDir = Join-Path $UserHome ".gemini\config\plugins"
}

function Copy-CleanTree {
    param (
        [string]$SourceDir,
        [string]$DestDir
    )
    if (-not (Test-Path $SourceDir)) { return }
    if (-not (Test-Path $DestDir)) {
        New-Item -ItemType Directory -Force -Path $DestDir | Out-Null
    }
    $null = robocopy $SourceDir $DestDir /E /XD __pycache__ .git node_modules /XF *.pyc *.pyo .env .env.* /NFL /NDL /NJH /NJS /NC /NS
    if ($LASTEXITCODE -ge 8) {
        throw "Failed to copy $SourceDir to $DestDir (robocopy exit code: $LASTEXITCODE)"
    }
}

$tempZip = $null
$tempExtract = $null

try {
    if ($RepoSkillsDir -and (Test-Path $RepoSkillsDir)) {
        Write-Host "Installing from local repository..." -ForegroundColor Yellow
        $srcSkills = $RepoSkillsDir
        $srcPlugins = $RepoPluginsDir
    } else {
        Write-Host "Downloading latest skills from GitHub (branch: $Branch)..." -ForegroundColor Cyan
        $tempZip = Join-Path $env:TEMP "antigravity-skills-$Branch.zip"
        $tempExtract = Join-Path $env:TEMP "antigravity-skills-extract"
        if (Test-Path $tempExtract) { Remove-Item -Recurse -Force $tempExtract }

        $zipUrl = "https://github.com/kohma0714t-arch/antigravity-skills/archive/refs/heads/$Branch.zip"
        Invoke-WebRequest -Uri $zipUrl -OutFile $tempZip
        Expand-Archive -Path $tempZip -DestinationPath $tempExtract -Force

        $rootFolder = Get-ChildItem -Path $tempExtract -Directory | Select-Object -First 1
        if (-not $rootFolder) { throw "Failed to locate extracted repository root." }
        $srcSkills = Join-Path $rootFolder.FullName "skills"
        $srcPlugins = Join-Path $rootFolder.FullName "plugins"
    }

    Write-Host "Installing skills to: $DestSkillsDir" -ForegroundColor Yellow
    Copy-CleanTree -SourceDir $srcSkills -DestDir $DestSkillsDir

    if ($DestPluginsDir -and $srcPlugins -and (Test-Path $srcPlugins)) {
        Write-Host "Installing plugins to: $DestPluginsDir" -ForegroundColor Yellow
        Copy-CleanTree -SourceDir $srcPlugins -DestDir $DestPluginsDir
        Write-Host ""
        Write-Host "[Notice] To enable installed plugins, run /plugin in Antigravity or verify ~/.gemini/config/config.json contains:" -ForegroundColor Cyan
        Write-Host '  "app-dev-suite": { "enabled": true }'
        Write-Host '  "game-creator-suite": { "enabled": true }'
        Write-Host '  "webgame-creator-pack": { "enabled": true }'
    }

    Write-Host ""
    Write-Host "Successfully installed Antigravity skills!" -ForegroundColor Green
    Get-ChildItem $DestSkillsDir -Directory | Select-Object Name | Format-Table
} finally {
    if ($tempZip -and (Test-Path $tempZip)) { Remove-Item -Force $tempZip -ErrorAction SilentlyContinue }
    if ($tempExtract -and (Test-Path $tempExtract)) { Remove-Item -Recurse -Force $tempExtract -ErrorAction SilentlyContinue }
}
