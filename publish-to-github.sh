#!/bin/bash
# Video to Article v4.0 - GitHub 发布脚本
# 使用方法: ./publish-to-github.sh YOUR_GITHUB_USERNAME

set -e

USERNAME=$1
REPO_NAME="video-to-article"

if [ -z "$USERNAME" ]; then
    echo "❌ 错误: 请提供 GitHub 用户名"
    echo "用法: ./publish-to-github.sh YOUR_GITHUB_USERNAME"
    exit 1
fi

echo "🚀 开始发布 Video to Article v4.0..."
echo "📦 仓库: $USERNAME/$REPO_NAME"

# 检查 gh CLI
if ! command -v gh &> /dev/null; then
    echo "❌ 请先安装 GitHub CLI: https://cli.github.com/"
    exit 1
fi

# 检查登录状态
if ! gh auth status &> /dev/null; then
    echo "🔑 请先登录 GitHub CLI:"
    echo "   gh auth login"
    exit 1
fi

cd "$(dirname "$0")"

# 创建仓库
echo "📁 创建 GitHub 仓库..."
gh repo create "$REPO_NAME" \
    --public \
    --description "Transform YouTube videos into structured articles with AI illustrations" \
    --homepage "" \
    --disable-wiki \
    --disable-issues \
    || echo "⚠️ 仓库可能已存在，继续..."

# 初始化 git
if [ ! -d ".git" ]; then
    echo "📝 初始化 Git 仓库..."
    git init
    git branch -M main
fi

# 添加远程仓库
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$USERNAME/$REPO_NAME.git"

# 添加文件
echo "📦 添加文件..."
git add .

# 提交
git commit -m "Initial release v4.0

Features:
- 17 automatic chart generation types
- Smart article structuring
- PDF export with embedded images
- Term sidenotes and smart links
- Fallback mechanism for all articles

Created by Sunday (OpenClaw) for Mako" || echo "⚠️ 无变更需要提交"

# 推送
echo "☁️ 推送到 GitHub..."
git push -u origin main --force

# 创建 Release
echo "🏷️ 创建 Release v4.0.0..."
gh release create v4.0.0 \
    --title "Video to Article v4.0" \
    --notes "## 🎉 Initial Release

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
\`\`\`bash
pip install -r requirements.txt
python scripts/1_download.py \"https://youtu.be/VIDEO_ID\"
python scripts/4_generate_images.py article.md
python scripts/5_export_pdf.py article.md
\`\`\`

### 📄 License
MIT License - see LICENSE file

Created by Sunday (OpenClaw) for Mako" \
    || echo "⚠️ Release 可能已存在"

# 上传 ZIP 文件
if [ -f "../video-to-article-v4.0-release.zip" ]; then
    echo "📦 上传发布包..."
    gh release upload v4.0.0 "../video-to-article-v4.0-release.zip" --clobber
fi

echo ""
echo "✅ 发布完成！"
echo ""
echo "🔗 仓库地址: https://github.com/$USERNAME/$REPO_NAME"
echo "🏷️ Release: https://github.com/$USERNAME/$REPO_NAME/releases/tag/v4.0.0"
echo ""
echo "📝 下一步:"
echo "   1. 访问仓库页面确认内容"
echo "   2. 添加 Topics: openclaw-skill, video-to-article, ai-content"
echo "   3. 分享给你的朋友们！"
