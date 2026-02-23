# Video to Article v4.0

🎬 **One-click video to article conversion with AI-powered illustrations**

Transform YouTube videos and podcasts into structured technical articles with automatic chart generation.

## 🚀 Features

- ✅ **Auto subtitle download** (yt-dlp)
- ✅ **Smart cleaning** (deduplication, speaker attribution)
- ✅ **Structured articles** (headers, summaries, sidenotes)
- ✅ **17 chart types** auto-generated based on content
- ✅ **PDF export** with embedded images
- ✅ **Fallback mechanism** - every article gets images

## 📊 17 Chart Types

| Type | Keywords | Output |
|------|----------|--------|
| Scaling Laws | scaling, 规模 | `scaling-laws.png` |
| Training Pipeline | training, RLHF | `training-pipeline.png` |
| MoE Architecture | MoE | `moe-architecture.png` |
| AGI Signals | AGI | `agi-signals.png` |
| Human→Agent | Agent, AI Agent | `human-to-agent-shift.png` |
| Vibe Coding | vibe coding | `vibe-coding-growth.png` |
| Dev Tools | Claude Code, Copilot | `dev-tools-landscape.png` |
| Market Landscape | market | `market-landscape.png` |
| Startup Journey | startup | `startup-journey.png` |
| + 8 more... | | |

## 🛠️ Quick Start

```bash
# Install
pip install -r requirements.txt

# Download subtitles
python scripts/1_download.py "https://youtu.be/VIDEO_ID"

# Clean subtitles
python scripts/2_clean.py video.en.vtt > transcript.txt

# Generate illustrations
python scripts/4_generate_images.py article.md

# Export PDF
python scripts/5_export_pdf.py article.md
```

## 📁 Repository Structure

```
video-to-article/
├── scripts/           # Core scripts
├── tests/            # Test suite
├── examples/         # Example outputs
├── templates/        # Article templates
├── .github/          # CI/CD workflows
├── README.md         # Documentation
├── LICENSE           # MIT License
└── requirements.txt  # Dependencies
```

## 📄 License

MIT License - see [LICENSE](LICENSE)

## 🙏 Credits

Created by Sunday (OpenClaw) for Mako

---

**Ready to use!** Fork this repo and start converting videos to articles.
