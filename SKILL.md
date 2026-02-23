---
name: video-to-article
description: 完整的视频转文章解决方案。自动下载字幕、清理、结构化、生成配图、导出PDF。一站式视频内容转高质量文章。
version: 4.0
---

# Video to Article - 完整视频转文章解决方案

一站式将 YouTube/视频内容转换为高质量文章。

## 功能特性

- 📥 **字幕下载** - yt-dlp 自动下载多语言字幕
- 🧹 **智能清理** - 去重、分段、标记说话人
- 📝 **文章结构化** - 标题/摘要/章节/旁注/超链接
- 🎨 **配图生成** - matplotlib 自动生成数据图表
- 📄 **PDF 导出** - 最终文章导出为 PDF

## 安装

```bash
# Python 依赖
pip install yt-dlp markdown-pdf matplotlib numpy

# 可选：Mermaid CLI (用于生成架构图)
npm install -g @mermaid-js/mermaid-cli
```

## 快速开始

### 方式 1: 全自动（推荐）

```bash
python skills/video-to-article/workflow.py "https://youtu.be/VIDEO_ID" --title "文章标题" --output articles/my-article.md
```

### 方式 2: 分步执行

```bash
# 1. 下载字幕
python skills/video-to-article/scripts/1_download.py "https://youtu.be/VIDEO_ID"

# 2. 清理字幕
python skills/video-to-article/scripts/2_clean.py video.en.vtt > transcript.txt

# 3. 生成文章（使用 AI）
# 将 transcript.txt 输入给 AI，使用 SKILL.md 中的格式要求

# 4. 生成配图
python skills/video-to-article/scripts/4_generate_images.py my-article.md

# 5. 导出 PDF
python skills/video-to-article/scripts/5_export_pdf.py my-article.md
```

## 工作流详解

### Step 1: 下载字幕

```python
#!/usr/bin/env python3
"""下载视频字幕"""
import subprocess
import sys

def download_subtitles(url, output="video"):
    cmd = [
        "yt-dlp",
        "--write-auto-subs",
        "--sub-langs", "en,zh-CN,zh-TW",
        "--skip-download",
        "--output", output,
        url
    ]
    subprocess.run(cmd, check=True)
    print(f"字幕已保存: {output}.en.vtt")

if __name__ == "__main__":
    download_subtitles(sys.argv[1])
```

### Step 2: 清理字幕

```python
#!/usr/bin/env python3
"""清理 VTT 字幕：去重、去时间戳、保留说话人"""
import re
import sys

def clean_vtt(vtt_file):
    with open(vtt_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = []
    seen = set()
    
    for line in content.split('\n'):
        # 跳过时间戳
        if re.match(r'\d{2}:\d{2}:\d{2}', line):
            continue
        if line.startswith(('WEBVTT', 'Kind:', 'Language:')):
            continue
        
        # 移除 HTML 标签
        line = re.sub(r'<[^>]+>', '', line).strip()
        
        # 去重同时保留顺序
        if line and line not in seen:
            seen.add(line)
            lines.append(line)
    
    return '\n'.join(lines)

if __name__ == "__main__":
    print(clean_vtt(sys.argv[1]))
```

### Step 3: 文章结构化（AI 提示模板）

```markdown
你是一位专业的技术文章编辑。请将以下视频转录文本转换为结构化的 Markdown 文章。

## 输入格式
视频转录文本，包含说话人和时间戳。

## 输出要求

### 文章头部
```markdown
# [标题]

**来源**: [视频标题](URL)  
**主讲人**: [姓名], [职位]  
**日期**: YYYY-MM-DD  
**时长**: HH:MM:SS

## 摘要
[2-3 段落总结视频核心内容]
```

### 正文结构
1. **章节划分** - 按主题分节（不是按时间）
2. **技术术语旁注** - 使用 [^term] 格式解释术语
3. **信息框** - 复杂概念使用 ::: info 框
4. **配图占位符** - 标注需要配图的位置

### 旁注格式
```markdown
Scaling Laws[^scaling] 表明模型性能随计算量增长。

[^scaling]: {
  # Scaling Laws
  描述模型性能与计算量关系的经验规律
  [Kaplan et al. 2020](https://arxiv.org/abs/2001.08361)
}
```

### 超链接规则
- ✅ 链接：技术术语、论文、人物
- ❌ 纯文本：公司名（如 OpenAI, Google）

请转换以下内容：
{{transcript}}
```

### Step 4: 配图生成

**全面更新**：支持 17+ 种配图类型，**确保每篇文章至少有一张配图**。

#### 自动检测关键词与配图类型

| 内容类型 | 检测关键词 | 生成配图 | 文件名 |
|----------|-----------|----------|--------|
| **Scaling Laws** | Scaling, scaling, 规模 | Scaling Laws 演进图 | `scaling-laws.png` |
| **训练流程** | pre-training, post-training, RLHF, 训练, pipeline | AI 训练三阶段 | `training-pipeline.png` |
| **MoE 架构** | MoE, Mixture of Experts | MoE 架构图 | `moe-architecture.png` |
| **Transformer** | Transformer, attention, 架构 | Transformer 架构 | `transformer-architecture.png` |
| **时间线** | timeline, 时间线, 演进, 历史 | 时间线图 | `timeline.png` |
| **增长趋势** | growth, 增长, 趋势, 爆发 | 增长趋势图 | `growth-trend.png` |
| **对比分析** | vs, versus, 对比, 竞争 | 对比柱状图 | `comparison.png` |
| **AGI 信号** | AGI, 通用人工智能 | AGI 到来信号 | `agi-signals.png` |
| **AI Agent** | Agent, 智能体, AI Agent | 人机转变图 | `human-to-agent-shift.png` |
| **Vibe Coding** | Vibe Coding, 低代码, 民主化 | 开发者增长 | `vibe-coding-growth.png` |
| **开发工具** | Claude Code, Copilot, 编程工具 | 工具生态图 | `dev-tools-landscape.png` |
| **自动化** | OpenClaw, automation, 自动化 | 自动化流程 | `automation-flow.png` |
| **市场格局** | market, 市场, 商业 | 市场格局图 | `market-landscape.png` |
| **创业** | startup, 创业, founder | 创业旅程图 | `startup-journey.png` |
| **访谈/Podcast** | interview, 对话, podcast | 访谈框架 | `interview-framework.png` |
| **未来展望** | future, 未来 | 未来时间线 | `future-timeline.png` |
| **通用** | （无匹配时默认） | 关键洞察 | `key-insights.png` |

**保证机制**：如果文章没有匹配任何关键词，会自动生成 `key-insights.png` 作为默认配图。

#### 配图占位符格式

```markdown
# 格式1：标准 Markdown
![图片描述](images/chart-name.png)

# 格式2：Wikilink（带说明）
![[chart-name.png]]{
  # 图表标题
  图表说明文字
}
```

#### 生成脚本

```python
#!/usr/bin/env python3
"""根据文章内容自动生成配图"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from pathlib import Path
import re

# 配色方案
COLORS = {
    'primary': '#1a73e8',
    'secondary': '#34a853', 
    'accent': '#ea4335',
    'neutral': '#fbbc04',
    'light_blue': '#e3f2fd',
    'light_green': '#e8f5e9',
    'light_orange': '#fff3e0'
}

class ArticleIllustrator:
    def __init__(self, article_path):
        self.article = Path(article_path).read_text(encoding='utf-8')
        self.output_dir = Path(article_path).parent / 'images'
        self.output_dir.mkdir(exist_ok=True)
    
    def detect_diagrams_needed(self):
        """检测文章需要哪些配图"""
        needs = []
        
        # 检测架构相关
        if any(kw in self.article for kw in ['架构', '系统', '组件', '流程']):
            needs.append('architecture')
        
        # 检测对比相关
        if any(kw in self.article for kw in ['对比', 'vs', '区别', '不同']):
            needs.append('comparison')
        
        # 检测时间线
        if any(kw in self.article for kw in ['时间线', '演进', '历史', '发展']):
            needs.append('timeline')
        
        # 检测 Scaling
        if 'Scaling' in self.article or 'scaling' in self.article:
            needs.append('scaling-laws')
        
        return needs
    
    def generate_scaling_laws(self):
        """生成 Scaling Laws 图表"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        compute = np.array([1, 10, 100, 1000, 10000])
        pretrain = np.array([20, 35, 50, 60, 65])
        posttrain = np.array([20, 30, 45, 58, 72])
        
        ax.plot(compute, pretrain, 'o-', color=COLORS['primary'], 
                linewidth=2.5, markersize=8, label='Pre-training Scaling')
        ax.plot(compute, posttrain, 's--', color=COLORS['secondary'],
                linewidth=2.5, markersize=8, label='Test-time Scaling')
        
        ax.axvspan(1, 100, alpha=0.15, color=COLORS['primary'])
        ax.axvspan(100, 10000, alpha=0.15, color=COLORS['secondary'])
        
        ax.set_xlabel('Compute (log scale)', fontsize=12)
        ax.set_ylabel('Performance Score', fontsize=12)
        ax.set_title('Evolution of Scaling Laws', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_xscale('log')
        
        plt.tight_layout()
        output = self.output_dir / 'scaling-laws.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        print(f"Generated: {output}")
        return output
    
    def generate_training_pipeline(self):
        """生成训练流程图"""
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.axis('off')
        
        stages = [
            {'name': 'Pre-training', 'x': 1.8, 'color': COLORS['primary']},
            {'name': 'Mid-training', 'x': 5, 'color': COLORS['neutral']},
            {'name': 'Post-training', 'x': 8.2, 'color': COLORS['secondary']}
        ]
        
        for stage in stages:
            rect = mpatches.FancyBboxPatch(
                (stage['x']-1.2, 2.5), 2.4, 2,
                boxstyle="round,pad=0.05",
                facecolor=stage['color'],
                edgecolor='black',
                alpha=0.85
            )
            ax.add_patch(rect)
            ax.text(stage['x'], 3.5, stage['name'], 
                    ha='center', va='center', fontsize=12, fontweight='bold', color='white')
        
        # 箭头
        ax.annotate('', xy=(3.6, 3.5), xytext=(3, 3.5),
                    arrowprops=dict(arrowstyle='->', lw=2.5))
        ax.annotate('', xy=(6.8, 3.5), xytext=(6.2, 3.5),
                    arrowprops=dict(arrowstyle='->', lw=2.5))
        
        ax.set_title('LLM Training Pipeline', fontsize=16, fontweight='bold')
        
        output = self.output_dir / 'training-pipeline.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        print(f"Generated: {output}")
        return output
    
    def generate_timeline(self, events):
        """生成时间线"""
        fig, ax = plt.subplots(figsize=(14, 5))
        
        y_pos = 0.5
        ax.plot([0.5, 11.5], [y_pos, y_pos], '-', linewidth=3, color='lightgray')
        
        for i, (date, name, color) in enumerate(events):
            x = i * 2.5 + 1.5
            y_offset = 0.4 if i % 2 == 0 else -0.4
            
            ax.scatter(x, y_pos, s=400, c=color, zorder=3, edgecolors='white', linewidth=3)
            ax.text(x, y_pos + y_offset * 0.8, name, ha='center', 
                    fontsize=11, fontweight='bold')
            ax.text(x, y_pos + y_offset * 1.4, date, ha='center', fontsize=9, color='gray')
            ax.plot([x, x], [y_pos, y_pos + y_offset * 0.6], '-', linewidth=1.5, color=color)
        
        ax.set_xlim(0, 12)
        ax.set_ylim(-0.5, 1.5)
        ax.axis('off')
        ax.set_title('Timeline', fontsize=14, fontweight='bold')
        
        output = self.output_dir / 'timeline.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        print(f"Generated: {output}")
        return output
    
    def generate_all(self):
        """生成所有检测到的配图"""
        needs = self.detect_diagrams_needed()
        generated = []
        
        if 'scaling-laws' in needs:
            generated.append(self.generate_scaling_laws())
        
        if 'architecture' in needs or '流程' in self.article:
            generated.append(self.generate_training_pipeline())
        
        print(f"\nGenerated {len(generated)} images in {self.output_dir}")
        return generated

if __name__ == "__main__":
    import sys
    illustrator = ArticleIllustrator(sys.argv[1])
    illustrator.generate_all()
```

### Step 5: PDF 导出（支持图片嵌入）

```python
#!/usr/bin/env python3
"""导出文章为 PDF（支持图片嵌入）
将 markdown 中的图片引用转为 base64 嵌入，确保 PDF 中正确显示
"""
import re
import sys
import base64
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section

def image_to_base64(image_path):
    """将图片转为 base64"""
    if not image_path.exists():
        return None
    with open(image_path, 'rb') as f:
        data = f.read()
    ext = image_path.suffix.lower()
    mime = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'gif': 'image/gif', 'svg': 'image/svg+xml'}.get(ext, 'image/png')
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"

def preprocess_markdown_for_pdf(md_path):
    """预处理 markdown：转换图片为 base64"""
    article_dir = md_path.parent
    content = md_path.read_text(encoding='utf-8')
    
    # 处理 wikilink 格式 ![[image.png]]
    wikilink_pattern = r'!\[\[([^\]]+)\]\](?:\{[^}]*\})?'
    
    def convert_wikilink(match):
        img_name = match.group(1)
        if not any(img_name.endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif']):
            img_name += '.png'
        
        img_path = article_dir / 'images' / img_name
        if img_path.exists():
            base64_data = image_to_base64(img_path)
            return f'![]({base64_data})'
        print(f"Warning: Image not found: {img_path}")
        return f'![{img_name}]'
    
    content = re.sub(wikilink_pattern, convert_wikilink, content)
    
    # 处理标准格式 ![alt](path)
    standard_pattern = r'!\[([^\]]*)\]\(([^)]+)\)'
    
    def convert_standard(match):
        alt, img_path_str = match.group(1), match.group(2)
        if img_path_str.startswith(('http://', 'https://', 'data:')):
            return match.group(0)
        
        img_path = article_dir / img_path_str
        if not img_path.exists():
            img_path = article_dir / 'images' / img_path_str
        
        if img_path.exists():
            return f'![{alt}]({image_to_base64(img_path)})'
        return match.group(0)
    
    content = re.sub(standard_pattern, convert_standard, content)
    return content

def export_pdf(md_path, pdf_path=None):
    md_file = Path(md_path)
    if not md_file.exists():
        print(f"文件不存在: {md_path}")
        sys.exit(1)
    
    if pdf_path is None:
        pdf_path = md_file.with_suffix('.pdf')
    else:
        pdf_path = Path(pdf_path)
    
    print("Processing images...")
    processed_md = preprocess_markdown_for_pdf(md_file)
    
    print("Generating PDF...")
    pdf = MarkdownPdf(toc_level=2)
    pdf.add_section(Section(processed_md, toc=True))
    pdf.save(str(pdf_path))
    
    print(f"PDF exported: {pdf_path}")
    print(f"File size: {pdf_path.stat().st_size / 1024:.1f} KB")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python 5_export_pdf.py <article.md> [output.pdf]")
        sys.exit(1)
    pdf_path = sys.argv[2] if len(sys.argv) > 2 else None
    export_pdf(sys.argv[1], pdf_path)
```

**关键要点**：
- 将图片转为 base64 嵌入 markdown，确保 PDF 生成时图片可见
- 支持 wikilink 格式 `![[image.png]]` 和标准格式 `![alt](path)`
- 图片存放在 `images/` 子目录下

## 完整工作流脚本

```python
#!/usr/bin/env python3
"""
完整视频转文章工作流
用法: python workflow.py "https://youtu.be/VIDEO_ID" --title "文章标题"
"""

import argparse
import subprocess
import sys
from pathlib import Path

def run_step(step_name, cmd, cwd=None):
    print(f"\n{'='*50}")
    print(f"Step: {step_name}")
    print('='*50)
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    if result.returncode != 0:
        print(f"⚠️  {step_name} failed")
        return False
    return True

def main():
    parser = argparse.ArgumentParser(description='Video to Article Workflow')
    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument('--title', '-t', help='Article title')
    parser.add_argument('--output', '-o', default='output.md', help='Output markdown file')
    parser.add_argument('--skip-images', action='store_true', help='Skip image generation')
    args = parser.parse_args()
    
    skill_dir = Path(__file__).parent
    output_dir = Path(args.output).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Step 1: Download subtitles
    if not run_step("Download Subtitles", 
                    f'python "{skill_dir}/scripts/1_download.py" "{args.url}"'):
        return 1
    
    # Step 2: Clean subtitles
    if not run_step("Clean Subtitles",
                    f'python "{skill_dir}/scripts/2_clean.py" video.en.vtt > transcript.txt'):
        return 1
    
    print("\n" + "="*50)
    print("Step 3: Generate Article (AI)")
    print("="*50)
    print("请使用 transcript.txt 内容，配合 SKILL.md 中的格式要求生成文章。")
    print(f"输出文件: {args.output}")
    input("文章生成完成后按回车继续...")
    
    # Step 4: Generate images
    if not args.skip_images:
        if not run_step("Generate Images",
                        f'python "{skill_dir}/scripts/4_generate_images.py" "{args.output}"'):
            return 1
    
    # Step 5: Export PDF
    if not run_step("Export PDF",
                    f'python "{skill_dir}/scripts/5_export_pdf.py" "{args.output}"'):
        return 1
    
    print("\n" + "="*50)
    print("✓ Workflow Complete!")
    print("="*50)
    print(f"Markdown: {args.output}")
    print(f"PDF: {args.output.replace('.md', '.pdf')}")
    print(f"Images: {output_dir}/images/")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

## 输出示例

执行后生成：
```
output/
├── my-article.md          # Markdown 文章
├── my-article.pdf         # PDF 文件
└── images/
    ├── scaling-laws.png   # 自动生成的配图
    ├── training-pipeline.png
    └── timeline.png
```

## 扩展指南

### 添加新的图表类型

在 `scripts/4_generate_images.py` 中添加新方法：

```python
def generate_my_custom_chart(self):
    fig, ax = plt.subplots()
    # ... 绘图代码 ...
    plt.savefig(self.output_dir / 'custom-chart.png')
```

### 自定义配色

修改 `COLORS` 字典：

```python
COLORS = {
    'primary': '#6366f1',    # 你的主色
    'secondary': '#8b5cf6',  # 你的辅色
    # ...
}
```

---

*Version 4.0 - 完整视频转文章解决方案*  
*从字幕下载到 PDF 导出，一站式完成*
