# Video to Article

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-green.svg)](https://openclaw.ai)

🎬 **一站式视频转高质量文章解决方案**

将 YouTube/视频内容自动转换为结构化的技术文章，包含智能配图、旁注术语解释和 PDF 导出。

## ✨ 功能特性

- 📥 **字幕下载** - yt-dlp 自动下载多语言字幕
- 🧹 **智能清理** - 去重、分段、保留说话人
- 📝 **文章结构化** - 标题/摘要/章节/旁注/超链接
- 🎨 **智能配图** - 17+ 种 matplotlib 自动生成图表
- 📄 **PDF 导出** - 精美排版的 PDF 输出
- 🏷️ **术语旁注** - 自动提取技术术语并添加解释
- 🔗 **智能链接** - 人名粗体、公司纯文本、论文链接

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/makoshan/video-to-article.git
cd video-to-article

# 安装依赖
pip install -r requirements.txt
```

### 使用方法

#### 方式 1: 分步执行

```bash
# 1. 下载字幕
python scripts/1_download.py "https://youtu.be/VIDEO_ID"

# 2. 清理字幕
python scripts/2_clean.py video.en.vtt > transcript.txt

# 3. 生成配图
python scripts/4_generate_images.py article.md

# 4. 导出 PDF
python scripts/5_export_pdf.py article.md
```

#### 方式 2: 完整工作流

```bash
python workflow.py "https://youtu.be/VIDEO_ID" --title "文章标题"
```

## 📋 文章格式

生成的文章包含：

```markdown
# 文章标题

> **来源**: [视频标题](URL)  
> **嘉宾**: 主讲人信息  
> **日期**: YYYY-MM-DD

## 【核心速览】

文章核心观点预览...

## 一、章节标题

**嘉宾**: 引用内容...

::: info 信息框标题
| 表格 | 内容 |
|------|------|
| 数据 | 对比 |
:::

![[auto-generated-chart.png]]
*图表说明*

---

## 【核心要点总结】

1. 要点一
2. 要点二
```

## 🎨 自动配图类型

| 内容类型 | 检测关键词 | 生成图表 |
|----------|-----------|----------|
| Scaling Laws | scaling, 规模 | `scaling-laws.png` |
| 训练流程 | training, RLHF, 训练 | `training-pipeline.png` |
| MoE 架构 | MoE, Mixture of Experts | `moe-architecture.png` |
| AGI 信号 | AGI, 通用人工智能 | `agi-signals.png` |
| AI Agent | Agent, 智能体 | `human-to-agent-shift.png` |
| Vibe Coding | vibe coding, 开发者 | `vibe-coding-growth.png` |
| 开发工具 | Claude Code, Copilot | `dev-tools-landscape.png` |
| 市场格局 | market, 商业 | `market-landscape.png` |
| 创业 | startup, founder | `startup-journey.png` |

**保底机制**: 如果文章没有匹配任何关键词，自动生成 `key-insights.png`

## 📁 项目结构

```
video-to-article/
├── scripts/
│   ├── 1_download.py          # 字幕下载
│   ├── 2_clean.py             # 字幕清理
│   ├── 4_generate_images.py   # 配图生成 (17种图表)
│   ├── 5_export_pdf.py        # PDF 导出
│   └── regenerate_article.py  # 文章重构
├── templates/
│   └── article_template.md    # 文章模板
├── references/
│   └── example_articles/      # 示例文章
├── tests/
│   └── test_video_to_article.py  # 测试套件
├── workflow.py                # 完整工作流
├── SKILL.md                   # 详细文档
├── README.md                  # 本文件
└── requirements.txt           # 依赖清单
```

## 🛠️ 技术栈

- **Python 3.8+** - 核心语言
- **yt-dlp** - 视频字幕下载
- **matplotlib** - 数据可视化
- **markdown-pdf** - PDF 生成
- **Playwright** (可选) - 高级 PDF 渲染

## 📄 示例输出

示例文章：
- [State of AI 2026](examples/state-of-ai-2026.md) - Lex Fridman Podcast #490
- [AGI 已至](examples/agi-has-arrived.md) - The Light Cone Podcast
- [Claude Code 创造者访谈](examples/claude-code-creator.md)

## 🤝 贡献指南

欢迎提交 Issue 和 PR！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

## 📜 开源协议

[MIT License](LICENSE) © 2026 Mako

## 🙏 致谢

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - 视频下载
- [matplotlib](https://matplotlib.org/) - 数据可视化
- [markdown-pdf](https://github.com/vb64/markdown-pdf) - PDF 生成
- [OpenClaw](https://openclaw.ai) - AI 助手框架

---

**Made with ❤️ by Sunday (OpenClaw)**
