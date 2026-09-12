# Antigravity Skills Sync & Publish Script
param (
    [string]$CommitMessage = ""
)

$ErrorActionPreference = "Stop"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " Antigravity Skills Sync & Publish Tool   " -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

$CurrentDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoSkillsDir = Join-Path $CurrentDir "skills"
$UserHome = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::UserProfile)
$GlobalSkillsDir = Join-Path $UserHome ".gemini\config\skills"

Write-Host "`n[1/4] Checking directories..." -ForegroundColor Yellow
Write-Host "  Repo Skills  : $RepoSkillsDir"
Write-Host "  Global Skills: $GlobalSkillsDir"

if (-not (Test-Path $GlobalSkillsDir)) {
    New-Item -ItemType Directory -Force -Path $GlobalSkillsDir | Out-Null
}
if (-not (Test-Path $RepoSkillsDir)) {
    New-Item -ItemType Directory -Force -Path $RepoSkillsDir | Out-Null
}

# --- 双方向同期 (Pattern C: Bidirectional Sync based on LastWriteTime) ---
Write-Host "`n[2/4] Syncing skills between Global and Repo (newer files take precedence)..." -ForegroundColor Yellow

# Helper function to sync two directories based on LastWriteTime
function Sync-DirectoryNewer {
    param (
        [string]$SourceDir,
        [string]$DestDir
    )
    $sourceFiles = Get-ChildItem -Path $SourceDir -Recurse -File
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

# Global -> Repo (Newer files)
Sync-DirectoryNewer -SourceDir $GlobalSkillsDir -DestDir $RepoSkillsDir
# Repo -> Global (Newer files)
Sync-DirectoryNewer -SourceDir $RepoSkillsDir -DestDir $GlobalSkillsDir

Write-Host "  Sync complete!" -ForegroundColor Green

# --- Git 差分チェック ---
Write-Host "`n[3/4] Checking for Git changes in repository..." -ForegroundColor Yellow
Set-Location $CurrentDir

$gitStatus = git status --porcelain
if ([string]::IsNullOrWhiteSpace($gitStatus)) {
    Write-Host "No changes detected. Repository is already up to date!" -ForegroundColor Green
    return
}

Write-Host "Detected changes:" -ForegroundColor Cyan
git status --short

# --- コミットメッセージの決定 (引数 or 対話入力) ---
$defaultMessage = "Update skills: " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
if ([string]::IsNullOrWhiteSpace($CommitMessage)) {
    Write-Host "`n[4/4] Commit & Push" -ForegroundColor Yellow
    Write-Host "Enter commit message (Press Enter for default: '$defaultMessage'):" -ForegroundColor White
    $inputMsg = Read-Host "Commit Message"
    if ([string]::IsNullOrWhiteSpace($inputMsg)) {
        $CommitMessage = $defaultMessage
    } else {
        $CommitMessage = $inputMsg
    }
}

# --- Git Add, Commit & Push ---
Write-Host "`nAdding changes to git..." -ForegroundColor Cyan
git add .

Write-Host "Committing with message: '$CommitMessage'..." -ForegroundColor Cyan
git commit -m "$CommitMessage"

Write-Host "Pushing to GitHub (origin main)..." -ForegroundColor Cyan
git push origin main

Write-Host "`n==========================================" -ForegroundColor Green
Write-Host " Successfully published to GitHub!        " -ForegroundColor Green
Write-Host " URL: https://github.com/kohma0714t-arch/antigravity-skills" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
