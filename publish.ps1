# Antigravity Skills & Custom Plugins Sync and Publish Script
param (
    [string]$CommitMessage = ""
)

$ErrorActionPreference = "Stop"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " Antigravity Skills Sync & Publish Tool   " -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

$CurrentDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoSkillsDir = Join-Path $CurrentDir "skills"
$RepoPluginsDir = Join-Path $CurrentDir "plugins"

$UserHome = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::UserProfile)
$GlobalSkillsDir = Join-Path $UserHome ".gemini\config\skills"
$GlobalPluginsDir = Join-Path $UserHome ".gemini\config\plugins"

# Only sync self-maintained custom plugins (exclude marketplace plugins like notion, vercel-plugin)
$CustomPlugins = @("app-dev-suite", "game-creator-suite", "webgame-creator-pack")

Write-Host "`n[1/4] Checking directories..." -ForegroundColor Yellow
Write-Host "  Repo Skills   : $RepoSkillsDir"
Write-Host "  Global Skills : $GlobalSkillsDir"
Write-Host "  Repo Plugins  : $RepoPluginsDir"
Write-Host "  Global Plugins: $GlobalPluginsDir"

foreach ($dir in @($GlobalSkillsDir, $RepoSkillsDir, $GlobalPluginsDir, $RepoPluginsDir)) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Force -Path $dir | Out-Null
    }
}

function Sync-DirectoryNewer {
    param (
        [string]$SourceDir,
        [string]$DestDir
    )
    if (-not (Test-Path $SourceDir)) { return }
    $sourceFiles = Get-ChildItem -Path $SourceDir -Recurse -File | Where-Object {
        $_.FullName -notmatch '(\\__pycache__\\|\\\.git\\|\\node_modules\\)' -and
        $_.Name -notmatch '(\.pyc$|\.pyo$|\.env)'
    }
    foreach ($sf in $sourceFiles) {
        $relativePath = $sf.FullName.Substring($SourceDir.Length).TrimStart("\", "/")
        $destFile = Join-Path $DestDir $relativePath

        $shouldCopy = $false
        if (-not (Test-Path $destFile)) {
            $shouldCopy = $true
        } else {
            $df = Get-Item $destFile
            if ($sf.LastWriteTime -gt $df.LastWriteTime) {
                $shouldCopy = $true
            }
        }

        if ($shouldCopy) {
            $destParent = Split-Path -Parent $destFile
            if (-not (Test-Path $destParent)) {
                New-Item -ItemType Directory -Force -Path $destParent | Out-Null
            }
            Copy-Item -Path $sf.FullName -Destination $destFile -Force
            Write-Host "  Synchronized: $relativePath" -ForegroundColor Gray
        }
    }
}

Write-Host "`n[2/4] Syncing standalone skills and custom plugins (newer files take precedence)..." -ForegroundColor Yellow
Sync-DirectoryNewer -SourceDir $GlobalSkillsDir -DestDir $RepoSkillsDir
Sync-DirectoryNewer -SourceDir $RepoSkillsDir -DestDir $GlobalSkillsDir

foreach ($pl in $CustomPlugins) {
    $gPl = Join-Path $GlobalPluginsDir $pl
    $rPl = Join-Path $RepoPluginsDir $pl
    if (Test-Path $gPl) { Sync-DirectoryNewer -SourceDir $gPl -DestDir $rPl }
    if (Test-Path $rPl) { Sync-DirectoryNewer -SourceDir $rPl -DestDir $gPl }
}
Write-Host "  Sync complete!" -ForegroundColor Green

Write-Host "`n[3/4] Checking for Git changes in repository..." -ForegroundColor Yellow
Set-Location $CurrentDir
$CurrentBranch = (git branch --show-current).Trim()
if ([string]::IsNullOrWhiteSpace($CurrentBranch)) {
    throw "Unable to determine current Git branch."
}
Write-Host "  Current Branch: $CurrentBranch" -ForegroundColor Cyan

$gitStatus = git status --porcelain
if ([string]::IsNullOrWhiteSpace($gitStatus)) {
    Write-Host "No changes detected. Repository is already up to date!" -ForegroundColor Green
    return
}

Write-Host "Detected changes:" -ForegroundColor Cyan
git status --short

$defaultMessage = "chore: スキルとドキュメントを更新 (" + (Get-Date -Format "yyyy-MM-dd HH:mm") + ")"
if ([string]::IsNullOrWhiteSpace($CommitMessage)) {
    Write-Host "`n[4/4] Commit & Push to origin/$CurrentBranch" -ForegroundColor Yellow
    Write-Host "Enter commit message (Press Enter for default: '$defaultMessage'):" -ForegroundColor White
    $inputMsg = Read-Host "Commit Message"
    if ([string]::IsNullOrWhiteSpace($inputMsg)) {
        $CommitMessage = $defaultMessage
    } else {
        $CommitMessage = $inputMsg
    }
}

Write-Host "`nAdding changes to git..." -ForegroundColor Cyan
git add -A

Write-Host "Committing with message: '$CommitMessage'..." -ForegroundColor Cyan
git commit -m "$CommitMessage"

Write-Host "Pushing to GitHub (origin $CurrentBranch)..." -ForegroundColor Cyan
git push -u origin $CurrentBranch

Write-Host "`n==========================================" -ForegroundColor Green
Write-Host " Successfully published to GitHub!        " -ForegroundColor Green
Write-Host " Branch: $CurrentBranch" -ForegroundColor Green
Write-Host " URL: https://github.com/kohma0714t-arch/antigravity-skills" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
