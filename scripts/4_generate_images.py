#!/usr/bin/env python3
"""
Step 4: 根据文章内容自动生成配图
全面更新：支持更多内容类型，确保每篇文章都有配图
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from pathlib import Path
import re
import random

# 配色方案
COLORS = {
    'primary': '#1a73e8',
    'secondary': '#34a853', 
    'accent': '#ea4335',
    'neutral': '#fbbc04',
    'purple': '#9c27b0',
    'cyan': '#00bcd4',
    'light_blue': '#e3f2fd',
    'light_green': '#e8f5e9',
    'light_orange': '#fff3e0',
    'light_purple': '#f3e5f5'
}

class ArticleIllustrator:
    def __init__(self, article_path):
        self.article = Path(article_path).read_text(encoding='utf-8')
        self.output_dir = Path(article_path).parent / 'images'
        self.output_dir.mkdir(exist_ok=True)
        self.title = self._extract_title()
    
    def _extract_title(self):
        """提取文章标题"""
        lines = self.article.split('\n')
        for line in lines:
            if line.startswith('# ') and not line.startswith('## '):
                return line.replace('# ', '').strip()
        return "Article"
    
    def detect_diagrams_needed(self):
        """
        检测文章需要哪些配图
        确保每篇文章至少有1张配图
        """
        needs = []
        article_lower = self.article.lower()
        
        # === AI/ML 技术相关 ===
        if any(kw in article_lower for kw in ['scaling law', 'scaling laws', '规模']):
            needs.append('scaling-laws')
        
        if any(kw in article_lower for kw in ['pre-training', 'post-training', 'rlhf', '训练', 'pipeline']):
            needs.append('training-pipeline')
        
        if 'moe' in article_lower or 'mixture of experts' in article_lower:
            needs.append('moe-architecture')
        
        if any(kw in article_lower for kw in ['transformer', 'attention', '架构']):
            needs.append('transformer-architecture')
        
        # === 趋势/时间相关 ===
        if any(kw in article_lower for kw in ['timeline', '时间线', '演进', '历史', '发展']):
            needs.append('timeline')
        
        if any(kw in article_lower for kw in ['growth', '增长', '趋势', '爆发']):
            needs.append('growth-trend')
        
        # === 对比/竞争相关 ===
        if any(kw in article_lower for kw in ['vs', 'versus', '对比', '竞争', '比较']):
            needs.append('comparison')
        
        # === AGI/Agent 相关 ===
        if 'agi' in article_lower or '通用人工智能' in self.article:
            needs.append('agi-signals')
        
        if any(kw in article_lower for kw in ['agent', '智能体', 'ai agent']):
            needs.append('human-to-agent-shift')
        
        if any(kw in article_lower for kw in ['vibe coding', '低代码', '无代码', ' democratiz']):
            needs.append('vibe-coding-growth')
        
        # === 产品/工具相关 ===
        if any(kw in article_lower for kw in ['claude code', 'copilot', '编程工具', 'ide']):
            needs.append('dev-tools-landscape')
        
        if any(kw in article_lower for kw in ['openclaw', 'automation', '自动化', 'workflow']):
            needs.append('automation-flow')
        
        # === 商业/市场相关 ===
        if any(kw in article_lower for kw in ['market', '市场', '商业', 'business model']):
            needs.append('market-landscape')
        
        if any(kw in article_lower for kw in ['startup', '创业', 'founder', '创始人']):
            needs.append('startup-journey')
        
        # === 确保至少有一张配图 ===
        if not needs:
            # 根据文章内容智能选择默认配图
            if 'interview' in article_lower or '对话' in self.article or 'podcast' in article_lower:
                needs.append('interview-framework')
            elif 'future' in article_lower or '未来' in self.article:
                needs.append('future-timeline')
            else:
                needs.append('generic-insights')
        
        return needs
    
    # === 生成函数 ===
    
    def generate_scaling_laws(self):
        """Scaling Laws 演进图"""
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
        return output
    
    def generate_training_pipeline(self):
        """AI 训练流程图"""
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
        
        plt.tight_layout()
        output = self.output_dir / 'training-pipeline.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_moe_architecture(self):
        """MoE 架构图"""
        fig, ax = plt.subplots(figsize=(10, 7))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
        ax.axis('off')
        
        # 输入
        ax.text(1, 6.5, 'Input Token', fontsize=11, ha='center', fontweight='bold')
        
        # Router
        router = mpatches.FancyBboxPatch((0.3, 5), 1.4, 0.8,
                                          boxstyle="round,pad=0.05",
                                          facecolor=COLORS['accent'],
                                          edgecolor='black')
        ax.add_patch(router)
        ax.text(1, 5.4, 'Router', fontsize=10, ha='center', va='center', color='white', fontweight='bold')
        
        # 专家网络
        experts = ['Expert 1', 'Expert 2', 'Expert 3', 'Expert 4']
        colors = [COLORS['primary'], COLORS['secondary'], COLORS['neutral'], COLORS['purple']]
        
        for i, (expert, color) in enumerate(zip(experts, colors)):
            x_pos = 3 + i * 1.8
            rect = mpatches.FancyBboxPatch((x_pos-0.7, 3), 1.4, 1.5,
                                            boxstyle="round,pad=0.05",
                                            facecolor=color,
                                            edgecolor='black',
                                            alpha=0.8)
            ax.add_patch(rect)
            ax.text(x_pos, 3.75, expert, fontsize=9, ha='center', va='center', color='white', fontweight='bold')
        
        # 输出聚合
        aggregator = mpatches.FancyBboxPatch((4, 1), 2, 0.8,
                                              boxstyle="round,pad=0.05",
                                              facecolor=COLORS['cyan'],
                                              edgecolor='black')
        ax.add_patch(aggregator)
        ax.text(5, 1.4, 'Aggregator', fontsize=10, ha='center', va='center', color='white', fontweight='bold')
        
        # 输出
        ax.text(5, 0.3, 'Output', fontsize=11, ha='center', fontweight='bold')
        
        # 连接线
        ax.plot([1, 1], [5, 4.5], 'k-', lw=2)
        ax.plot([1, 3], [4.5, 4.5], 'k-', lw=2)
        for i in range(4):
            ax.plot([3.9 + i*1.8, 5], [3, 1.8], 'k--', lw=1, alpha=0.5)
        ax.plot([5, 5], [1, 0.6], 'k-', lw=2)
        
        ax.set_title('Mixture of Experts (MoE) Architecture', fontsize=16, fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'moe-architecture.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_transformer_architecture(self):
        """Transformer 架构图"""
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Encoder
        encoder_layers = ['Input\nEmbedding', 'Positional\nEncoding', 'Multi-Head\nAttention', 'Feed\nForward']
        y_start = 8.5
        for i, layer in enumerate(encoder_layers):
            y = y_start - i * 1.8
            rect = mpatches.FancyBboxPatch((1, y-0.6), 3, 1.2,
                                            boxstyle="round,pad=0.05",
                                            facecolor=COLORS['light_blue'],
                                            edgecolor=COLORS['primary'],
                                            linewidth=2)
            ax.add_patch(rect)
            ax.text(2.5, y, layer, fontsize=9, ha='center', va='center', fontweight='bold')
        
        # Decoder
        decoder_layers = ['Output\nEmbedding', 'Masked\nAttention', 'Cross\nAttention', 'Feed\nForward', 'Output']
        for i, layer in enumerate(decoder_layers):
            y = y_start - i * 1.5
            rect = mpatches.FancyBboxPatch((6, y-0.6), 3, 1.2,
                                            boxstyle="round,pad=0.05",
                                            facecolor=COLORS['light_green'],
                                            edgecolor=COLORS['secondary'],
                                            linewidth=2)
            ax.add_patch(rect)
            ax.text(7.5, y, layer, fontsize=9, ha='center', va='center', fontweight='bold')
        
        # 连接线
        ax.annotate('', xy=(6, 5.5), xytext=(4, 5.5),
                    arrowprops=dict(arrowstyle='<->', lw=2, color=COLORS['accent']))
        ax.text(5, 6, 'Cross\nAttention', fontsize=8, ha='center', color=COLORS['accent'])
        
        ax.set_title('Transformer Architecture', fontsize=16, fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'transformer-architecture.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_timeline(self):
        """时间线图"""
        fig, ax = plt.subplots(figsize=(14, 5))
        
        events = [
            ('2020', 'GPT-3', COLORS['primary']),
            ('2021', 'CLIP', COLORS['secondary']),
            ('2022', 'ChatGPT', COLORS['accent']),
            ('2023', 'GPT-4', COLORS['purple']),
            ('2024', 'Claude 3', COLORS['cyan'])
        ]
        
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
        ax.set_title('AI Development Timeline', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'timeline.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_growth_trend(self):
        """增长趋势图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        x = np.array([2020, 2021, 2022, 2023, 2024, 2025, 2026])
        y = np.array([10, 15, 25, 45, 80, 150, 280])
        
        ax.plot(x, y, 'o-', color=COLORS['primary'], linewidth=3, markersize=10)
        ax.fill_between(x, y, alpha=0.3, color=COLORS['light_blue'])
        
        ax.set_xlabel('Year', fontsize=12)
        ax.set_ylabel('Growth Metric', fontsize=12)
        ax.set_title('Exponential Growth Trend', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        output = self.output_dir / 'growth-trend.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_comparison(self):
        """对比图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        categories = ['Speed', 'Cost', 'Quality', 'Flexibility']
        values_a = [8, 6, 9, 7]
        values_b = [6, 9, 7, 8]
        
        x = np.arange(len(categories))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, values_a, width, label='Option A', color=COLORS['primary'], alpha=0.8)
        bars2 = ax.bar(x + width/2, values_b, width, label='Option B', color=COLORS['secondary'], alpha=0.8)
        
        ax.set_ylabel('Score', fontsize=12)
        ax.set_title('Comparison Analysis', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
        ax.set_ylim(0, 10)
        
        plt.tight_layout()
        output = self.output_dir / 'comparison.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_agi_signals(self):
        """AGI 信号图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
        ax.axis('off')
        
        ax.set_title('Three Signals of AGI Arrival', fontsize=16, fontweight='bold', pad=20)
        
        signals = [
            {'y': 6.5, 'title': 'Capability Leap', 'desc': 'Model capabilities cross threshold', 'status': 'Occurred'},
            {'y': 4, 'title': 'User Explosion', 'desc': 'Mass adoption by non-technical users', 'status': 'Happening'},
            {'y': 1.5, 'title': 'Behavior Change', 'desc': 'Fundamental workflow changes', 'status': 'In Progress'}
        ]
        
        for i, signal in enumerate(signals):
            y = signal['y']
            circle = plt.Circle((1.5, y), 0.5, color=COLORS['primary'], alpha=0.2)
            ax.add_patch(circle)
            ax.text(1.5, y, str(i+1), fontsize=16, ha='center', va='center', fontweight='bold', color=COLORS['primary'])
            
            ax.text(3.5, y+0.3, signal['title'], fontsize=12, fontweight='bold')
            ax.text(3.5, y-0.2, signal['desc'], fontsize=9, color='gray')
            
            rect = mpatches.FancyBboxPatch((7, y-0.3), 2.2, 0.6,
                                            boxstyle="round,pad=0.05",
                                            facecolor=COLORS['secondary'],
                                            alpha=0.3,
                                            edgecolor=COLORS['secondary'])
            ax.add_patch(rect)
            ax.text(8.1, y, signal['status'], fontsize=9, ha='center', va='center', fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'agi-signals.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_human_to_agent_shift(self):
        """人机转变图"""
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 8)
        ax.axis('off')
        
        # 左侧：传统模式
        ax.text(2.5, 7, 'Traditional Era', fontsize=14, fontweight='bold', ha='center')
        ax.text(2.5, 6.2, 'Humans choose tools', fontsize=11, ha='center', color='gray')
        
        circle = plt.Circle((2.5, 4.5), 0.8, color=COLORS['primary'], alpha=0.3)
        ax.add_patch(circle)
        ax.text(2.5, 4.5, 'H', fontsize=30, ha='center', va='center', fontweight='bold')
        ax.text(2.5, 3.2, 'Human\nDeveloper', fontsize=10, ha='center')
        
        ax.annotate('', xy=(4.5, 4.5), xytext=(3.5, 4.5),
                    arrowprops=dict(arrowstyle='->', lw=2, color=COLORS['primary']))
        
        for i, tool in enumerate(['React', 'Postgres', 'AWS']):
            y_pos = 5.5 - i*1.2
            rect = mpatches.FancyBboxPatch((4.5, y_pos-0.4), 2, 0.8,
                                            boxstyle="round,pad=0.05",
                                            facecolor=COLORS['light_blue'],
                                            edgecolor=COLORS['primary'])
            ax.add_patch(rect)
            ax.text(5.5, y_pos, tool, fontsize=10, ha='center', va='center', fontweight='bold')
        
        # 右侧：Agent时代
        ax.text(9, 7, 'Agent Era', fontsize=14, fontweight='bold', ha='center')
        ax.text(9, 6.2, 'Agents choose tools', fontsize=11, ha='center', color='gray')
        
        circle = plt.Circle((9, 4.5), 0.8, color=COLORS['secondary'], alpha=0.3)
        ax.add_patch(circle)
        ax.text(9, 4.5, 'A', fontsize=30, ha='center', va='center', fontweight='bold')
        ax.text(9, 3.2, 'AI Agent', fontsize=10, ha='center')
        
        ax.annotate('', xy=(11, 4.5), xytext=(10, 4.5),
                    arrowprops=dict(arrowstyle='->', lw=2, color=COLORS['secondary']))
        
        for i, tool in enumerate(['Superbase', 'Claude', 'OpenClaw']):
            y_pos = 5.5 - i*1.2
            rect = mpatches.FancyBboxPatch((11, y_pos-0.4), 2, 0.8,
                                            boxstyle="round,pad=0.05",
                                            facecolor=COLORS['light_green'],
                                            edgecolor=COLORS['secondary'])
            ax.add_patch(rect)
            ax.text(12, y_pos, tool, fontsize=10, ha='center', va='center', fontweight='bold')
        
        ax.annotate('', xy=(7, 4.5), xytext=(6.5, 4.5),
                    arrowprops=dict(arrowstyle='->', lw=3, color=COLORS['accent']))
        ax.text(6.75, 5.2, 'SHIFT', fontsize=12, ha='center', fontweight='bold', color=COLORS['accent'])
        
        plt.tight_layout()
        output = self.output_dir / 'human-to-agent-shift.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_vibe_coding_growth(self):
        """Vibe Coding 增长图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        years = ['2020', '2022', '2024', '2026']
        traditional = [20, 22, 25, 28]
        vibe_coding = [0, 0, 5, 150]
        
        x = np.arange(len(years))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, traditional, width, label='Traditional Developers', 
                       color=COLORS['primary'], alpha=0.8)
        bars2 = ax.bar(x + width/2, vibe_coding, width, label='Vibe Coders', 
                       color=COLORS['secondary'], alpha=0.8)
        
        ax.set_ylabel('Number of Developers (Millions)', fontsize=12)
        ax.set_title('The Rise of Vibe Coding', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(years)
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        output = self.output_dir / 'vibe-coding-growth.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_dev_tools_landscape(self):
        """开发工具生态图"""
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        ax.set_title('AI-Powered Development Tools Landscape', fontsize=16, fontweight='bold')
        
        # 分类
        categories = [
            {'name': 'Code Generation', 'y': 8, 'tools': ['Claude Code', 'GitHub Copilot', 'Cursor'], 'color': COLORS['primary']},
            {'name': 'Automation', 'y': 5.5, 'tools': ['OpenClaw', 'n8n', 'Make'], 'color': COLORS['secondary']},
            {'name': 'Infrastructure', 'y': 3, 'tools': ['Superbase', 'Vercel', 'Railway'], 'color': COLORS['purple']}
        ]
        
        for cat in categories:
            y = cat['y']
            # 分类标题
            ax.text(1, y+0.8, cat['name'], fontsize=13, fontweight='bold', color=cat['color'])
            
            # 工具
            for i, tool in enumerate(cat['tools']):
                x_pos = 4 + i * 2.5
                rect = mpatches.FancyBboxPatch((x_pos-0.9, y-0.4), 1.8, 0.8,
                                                boxstyle="round,pad=0.05",
                                                facecolor=cat['color'],
                                                alpha=0.2,
                                                edgecolor=cat['color'])
                ax.add_patch(rect)
                ax.text(x_pos, y, tool, fontsize=9, ha='center', va='center', fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'dev-tools-landscape.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_automation_flow(self):
        """自动化流程图"""
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 6)
        ax.axis('off')
        
        ax.set_title('AI Automation Workflow', fontsize=16, fontweight='bold')
        
        steps = [
            {'x': 1.5, 'name': 'Trigger', 'color': COLORS['accent']},
            {'x': 4, 'name': 'AI Process', 'color': COLORS['primary']},
            {'x': 6.5, 'name': 'Decision', 'color': COLORS['neutral']},
            {'x': 9, 'name': 'Action', 'color': COLORS['secondary']},
            {'x': 11.5, 'name': 'Output', 'color': COLORS['purple']}
        ]
        
        for i, step in enumerate(steps):
            x = step['x']
            rect = mpatches.FancyBboxPatch((x-0.8, 2.5), 1.6, 1.5,
                                            boxstyle="round,pad=0.05",
                                            facecolor=step['color'],
                                            alpha=0.8,
                                            edgecolor='black')
            ax.add_patch(rect)
            ax.text(x, 3.25, step['name'], fontsize=11, ha='center', va='center', 
                    color='white', fontweight='bold')
            
            # 箭头
            if i < len(steps) - 1:
                ax.annotate('', xy=(steps[i+1]['x']-0.9, 3.25), xytext=(x+0.9, 3.25),
                            arrowprops=dict(arrowstyle='->', lw=2.5, color='gray'))
        
        plt.tight_layout()
        output = self.output_dir / 'automation-flow.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_market_landscape(self):
        """市场格局图"""
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        ax.set_title('Market Landscape Map', fontsize=16, fontweight='bold')
        
        # 象限
        quadrants = [
            {'x': 2.5, 'y': 7.5, 'name': 'Leaders', 'color': COLORS['primary']},
            {'x': 7.5, 'y': 7.5, 'name': 'Challengers', 'color': COLORS['secondary']},
            {'x': 2.5, 'y': 2.5, 'name': 'Niche', 'color': COLORS['neutral']},
            {'x': 7.5, 'y': 2.5, 'name': 'Emerging', 'color': COLORS['accent']}
        ]
        
        for quad in quadrants:
            rect = mpatches.FancyBboxPatch((quad['x']-2, quad['y']-2), 4, 4,
                                            boxstyle="round,pad=0.05",
                                            facecolor=quad['color'],
                                            alpha=0.15,
                                            edgecolor=quad['color'],
                                            linewidth=2)
            ax.add_patch(rect)
            ax.text(quad['x'], quad['y'], quad['name'], fontsize=12, ha='center', 
                    va='center', fontweight='bold', color=quad['color'])
        
        # 轴线
        ax.plot([5, 5], [0.5, 9.5], 'k-', linewidth=1, alpha=0.3)
        ax.plot([0.5, 9.5], [5, 5], 'k-', linewidth=1, alpha=0.3)
        
        plt.tight_layout()
        output = self.output_dir / 'market-landscape.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_startup_journey(self):
        """创业旅程图"""
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 6)
        ax.axis('off')
        
        ax.set_title('Startup Journey', fontsize=16, fontweight='bold')
        
        stages = [
            {'x': 1.5, 'name': 'Idea', 'color': COLORS['accent']},
            {'x': 3.5, 'name': 'MVP', 'color': COLORS['neutral']},
            {'x': 5.5, 'name': 'PMF', 'color': COLORS['primary']},
            {'x': 7.5, 'name': 'Scale', 'color': COLORS['secondary']},
            {'x': 9.5, 'name': 'Growth', 'color': COLORS['purple']},
            {'x': 11.5, 'name': 'Exit', 'color': COLORS['cyan']}
        ]
        
        for i, stage in enumerate(stages):
            x = stage['x']
            circle = plt.Circle((x, 3), 0.6, color=stage['color'], alpha=0.8)
            ax.add_patch(circle)
            ax.text(x, 3, stage['name'], fontsize=9, ha='center', va='center', 
                    color='white', fontweight='bold')
            
            if i < len(stages) - 1:
                ax.plot([x+0.6, stages[i+1]['x']-0.6], [3, 3], 
                        color='gray', linewidth=3, alpha=0.5)
        
        plt.tight_layout()
        output = self.output_dir / 'startup-journey.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_interview_framework(self):
        """访谈框架图"""
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        ax.set_title('Interview Framework', fontsize=16, fontweight='bold')
        
        # 中心主题
        center_circle = plt.Circle((5, 5), 1.2, color=COLORS['primary'], alpha=0.8)
        ax.add_patch(center_circle)
        ax.text(5, 5, 'Core\nTopic', fontsize=11, ha='center', va='center', 
                color='white', fontweight='bold')
        
        # 分支
        branches = [
            {'angle': 90, 'name': 'Background', 'color': COLORS['secondary']},
            {'angle': 30, 'name': 'Insights', 'color': COLORS['accent']},
            {'angle': -30, 'name': 'Challenges', 'color': COLORS['purple']},
            {'angle': -90, 'name': 'Future', 'color': COLORS['cyan']},
            {'angle': -150, 'name': 'Advice', 'color': COLORS['neutral']},
            {'angle': 150, 'name': 'Lessons', 'color': COLORS['secondary']}
        ]
        
        for branch in branches:
            angle_rad = np.radians(branch['angle'])
            x_start = 5 + 1.2 * np.cos(angle_rad)
            y_start = 5 + 1.2 * np.sin(angle_rad)
            x_end = 5 + 3.5 * np.cos(angle_rad)
            y_end = 5 + 3.5 * np.sin(angle_rad)
            
            # 连线
            ax.plot([x_start, x_end], [y_start, y_end], 
                    color=branch['color'], linewidth=2, alpha=0.6)
            
            # 节点
            circle = plt.Circle((x_end, y_end), 0.7, color=branch['color'], alpha=0.8)
            ax.add_patch(circle)
            ax.text(x_end, y_end, branch['name'], fontsize=9, ha='center', va='center',
                    color='white', fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'interview-framework.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_future_timeline(self):
        """未来时间线图"""
        fig, ax = plt.subplots(figsize=(14, 5))
        
        events = [
            ('Now', '2026', COLORS['primary']),
            ('1 Year', '2027', COLORS['secondary']),
            ('3 Years', '2029', COLORS['accent']),
            ('5 Years', '2031', COLORS['purple']),
            ('10 Years', '2036', COLORS['cyan'])
        ]
        
        y_pos = 0.5
        ax.plot([0.5, 11.5], [y_pos, y_pos], '-', linewidth=3, color='lightgray')
        
        for i, (label, year, color) in enumerate(events):
            x = i * 2.7 + 1.3
            y_offset = 0.4 if i % 2 == 0 else -0.4
            
            ax.scatter(x, y_pos, s=400, c=color, zorder=3, edgecolors='white', linewidth=3)
            ax.text(x, y_pos + y_offset * 0.8, label, ha='center', 
                    fontsize=11, fontweight='bold')
            ax.text(x, y_pos + y_offset * 1.4, year, ha='center', fontsize=9, color='gray')
            ax.plot([x, x], [y_pos, y_pos + y_offset * 0.6], '-', linewidth=1.5, color=color)
        
        ax.set_xlim(0, 13)
        ax.set_ylim(-0.5, 1.5)
        ax.axis('off')
        ax.set_title('Future Outlook', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        output = self.output_dir / 'future-timeline.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_generic_insights(self):
        """通用洞察图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
        ax.axis('off')
        
        ax.set_title('Key Insights', fontsize=16, fontweight='bold')
        
        insights = [
            {'y': 6.5, 'text': 'Insight 1: Core finding from the content'},
            {'y': 4.5, 'text': 'Insight 2: Important revelation'},
            {'y': 2.5, 'text': 'Insight 3: Key takeaway for readers'}
        ]
        
        for i, insight in enumerate(insights):
            y = insight['y']
            circle = plt.Circle((1.5, y), 0.4, color=COLORS['primary'], alpha=0.8)
            ax.add_patch(circle)
            ax.text(1.5, y, str(i+1), fontsize=14, ha='center', va='center', 
                    color='white', fontweight='bold')
            
            rect = mpatches.FancyBboxPatch((2.5, y-0.5), 6.5, 1,
                                            boxstyle="round,pad=0.05",
                                            facecolor=COLORS['light_blue'],
                                            edgecolor=COLORS['primary'],
                                            linewidth=1.5)
            ax.add_patch(rect)
            ax.text(5.75, y, insight['text'], fontsize=10, ha='center', va='center')
        
        plt.tight_layout()
        output = self.output_dir / 'key-insights.png'
        plt.savefig(output, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        return output
    
    def generate_all(self):
        """生成所有检测到的配图"""
        needs = self.detect_diagrams_needed()
        generated = []
        
        # 映射检测到的需求到生成函数
        generators = {
            'scaling-laws': self.generate_scaling_laws,
            'training-pipeline': self.generate_training_pipeline,
            'moe-architecture': self.generate_moe_architecture,
            'transformer-architecture': self.generate_transformer_architecture,
            'timeline': self.generate_timeline,
            'growth-trend': self.generate_growth_trend,
            'comparison': self.generate_comparison,
            'agi-signals': self.generate_agi_signals,
            'human-to-agent-shift': self.generate_human_to_agent_shift,
            'vibe-coding-growth': self.generate_vibe_coding_growth,
            'dev-tools-landscape': self.generate_dev_tools_landscape,
            'automation-flow': self.generate_automation_flow,
            'market-landscape': self.generate_market_landscape,
            'startup-journey': self.generate_startup_journey,
            'interview-framework': self.generate_interview_framework,
            'future-timeline': self.generate_future_timeline,
            'generic-insights': self.generate_generic_insights
        }
        
        for need in needs:
            if need in generators:
                try:
                    output = generators[need]()
                    generated.append(output)
                except Exception as e:
                    print(f"Error generating {need}: {e}")
        
        print(f"\nGenerated {len(generated)} images in {self.output_dir}")
        return generated

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python 4_generate_images.py <article.md>")
        sys.exit(1)
    
    illustrator = ArticleIllustrator(sys.argv[1])
    illustrator.generate_all()
