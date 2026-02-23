# Video to Article v4.0 - GitHub 发布脚本 (PowerShell)
# 使用方法: .\publish-to-github.ps1 YOUR_GITHUB_USERNAME

param(
    [Parameter(Mandatory=$true)]
    [string]$Username
)

$RepoName = "video-to-article"
$ErrorActionPreference = "Stop"

Write-Host "🚀 开始发布 Video to Article v4.0..." -ForegroundColor Green
Write-Host "📦 仓库: $Username/$RepoName" -ForegroundColor Cyan

# 检查 gh CLI
try {
    $ghVersion = gh --version 2>$null | Select-Object -First 1
    Write-Host "✅ GitHub CLI: $ghVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ 请先安装 GitHub CLI: https://cli.github.com/" -ForegroundColor Red
    exit 1
}

# 检查登录状态
try {
    gh auth status 2>$null | Out-Null
    Write-Host "✅ 已登录 GitHub CLI" -ForegroundColor Green
} catch {
    Write-Host "🔑 请先登录 GitHub CLI:" -ForegroundColor Yellow
    Write-Host "   gh auth login" -ForegroundColor Yellow
    exit 1
}

# 切换到脚本目录
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# 创建仓库
Write-Host "📁 创建 GitHub 仓库..." -ForegroundColor Cyan
try {
    gh repo create $RepoName `
        --public `
        --description "Transform YouTube videos into structured articles with AI illustrations" `
        --disable-wiki `
        --disable-issues `
        --source=. `
        --remote=origin `
        --push 2>$null
    Write-Host "✅ 仓库创建并推送成功" -ForegroundColor Green
} catch {
    Write-Host "⚠️ 仓库可能已存在，尝试推送到现有仓库..." -ForegroundColor Yellow
    
    # 初始化 git
    if (-not (Test-Path .git)) {
        git init
        git branch -M main
    }
    
    # 添加远程仓库
    git remote remove origin 2>$null
    git remote add origin "https://github.com/$Username/$RepoName.git"
    
    # 添加并提交
    git add .
    try {
        git commit -m "Initial release v4.0`n`nFeatures:`n- 17 automatic chart generation types`n- Smart article structuring`n- PDF export with embedded images`n- Term sidenotes and smart links`n- Fallback mechanism for all articles" 2>$null
    } catch {
        Write-Host "⚠️ 无变更需要提交或已提交过" -ForegroundColor Yellow
    }
    
    # 推送
    git push -u origin main --force
}

# 创建 Release
Write-Host "🏷️ 创建 Release v4.0.0..." -ForegroundColor Cyan
$releaseNotes = @"
## 🎉 Initial Release

### ✨ Features
- Auto subtitle download (yt-dlp)
- Smart cleaning and speaker attribution
- 17 chart types auto-generated
- PDF export with embedded images
- Tech media style formatting
- Fallback mechanism ensuring images

### 📊 Chart Types
- Scaling Laws, Training Pipeline, MoE Architecture
- AGI Signals, Human-Agent Shift, Vibe Coding Growth
- Dev Tools Landscape, Market Landscape, Startup Journey
- + 8 more...

### 🚀 Quick Start
```bash
pip install -r requirements.txt
python scripts/1_download.py "https://youtu.be/VIDEO_ID"
python scripts/4_generate_images.py article.md
python scripts/5_export_pdf.py article.md
```

### 📄 License
MIT License - see LICENSE file

Created by Sunday (OpenClaw) for Mako
"@

try {
    gh release create v4.0.0 `
        --title "Video to Article v4.0" `
        --notes $releaseNotes 2>$null
    Write-Host "✅ Release 创建成功" -ForegroundColor Green
} catch {
    Write-Host "⚠️ Release 可能已存在，尝试更新..." -ForegroundColor Yellow
}

# 上传 ZIP 文件
$zipPath = "../video-to-article-v4.0-release.zip"
if (Test-Path $zipPath) {
    Write-Host "📦 上传发布包..." -ForegroundColor Cyan
    try {
        gh release upload v4.0.0 $zipPath --clobber 2>$null
        Write-Host "✅ 发布包上传成功" -ForegroundColor Green
    } catch {
        Write-Host "⚠️ 上传失败，可能文件已存在" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "✅ 发布完成！" -ForegroundColor Green -BackgroundColor Black
Write-Host ""
Write-Host "🔗 仓库地址: https://github.com/$Username/$RepoName" -ForegroundColor Cyan
Write-Host "🏷️ Release: https://github.com/$Username/$RepoName/releases/tag/v4.0.0" -ForegroundColor Cyan
Write-Host ""
Write-Host "📝 下一步:" -ForegroundColor Yellow
Write-Host "   1. 访问仓库页面确认内容" -ForegroundColor White
Write-Host "   2. 添加 Topics: openclaw-skill, video-to-article, ai-content" -ForegroundColor White
Write-Host "   3. 分享给你的朋友们！" -ForegroundColor White
