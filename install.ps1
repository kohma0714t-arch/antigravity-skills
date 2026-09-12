# Antigravity Skills Installer for Windows (PowerShell)
param (
    [string]$Target = "global" # "global" (~/.gemini/config/skills) or "workspace" (./.agents/skills)
)

$ErrorActionPreference = "Stop"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " Antigravity Skills Ecosystem Installer   " -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

$CurrentDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSourceDir = Join-Path $CurrentDir "skills"

# Determine target directory
if ($Target -eq "workspace") {
    $DestinationDir = Join-Path (Get-Location) ".agents\skills"
} else {
    $UserHome = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::UserProfile)
    $DestinationDir = Join-Path $UserHome ".gemini\config\skills"
}

Write-Host "Installing skills to: $DestinationDir" -ForegroundColor Yellow

if (-not (Test-Path $DestinationDir)) {
    New-Item -ItemType Directory -Force -Path $DestinationDir | Out-Null
}

if (Test-Path $SkillsSourceDir) {
    # Installed from cloned repo
    Copy-Item -Recurse -Force (Join-Path $SkillsSourceDir "*") $DestinationDir
} else {
    # If run remotely without local clone, clone or download
    Write-Host "Downloading latest skills from GitHub..." -ForegroundColor Cyan
    $tempZip = Join-Path $env:TEMP "antigravity-skills.zip"
    $tempExtract = Join-Path $env:TEMP "antigravity-skills-temp"
    
    Invoke-WebRequest -Uri "https://github.com/kohma0714t-arch/antigravity-skills/archive/refs/heads/main.zip" -OutFile $tempZip
    Expand-Archive -Path $tempZip -DestinationPath $tempExtract -Force
    
    $extractedSkills = Join-Path $tempExtract "antigravity-skills-main\skills\*"
    Copy-Item -Recurse -Force $extractedSkills $DestinationDir
    
    Remove-Item -Force $tempZip
    Remove-Item -Recurse -Force $tempExtract
}

Write-Host "`nSuccessfully installed all Antigravity skills!" -ForegroundColor Green
Get-ChildItem $DestinationDir | Select-Object Name | Format-Table
