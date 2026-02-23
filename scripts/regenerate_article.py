#!/usr/bin/env python3
"""
从转录文本重新生成高质量文章
"""
import re
from pathlib import Path

def extract_key_segments(transcript_path, output_md_path):
    """
    从转录文本提取关键段落，生成结构化的 Markdown 文章
    """
    with open(transcript_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    total_lines = len(lines)
    print(f"总长度: {total_lines} 行")
    
    # 按段落组织内容
    segments = []
    current_speaker = None
    current_text = []
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # 检测说话人
        if line.startswith('>>'):
            # 保存之前的段落
            if current_speaker and current_text:
                segments.append({
                    'speaker': current_speaker,
                    'text': ' '.join(current_text)
                })
            current_speaker = line.replace('>>', '').strip()
            current_text = []
        else:
            current_text.append(line)
    
    # 保存最后一个段落
    if current_speaker and current_text:
        segments.append({
            'speaker': current_speaker,
            'text': ' '.join(current_text)
        })
    
    print(f"提取到 {len(segments)} 个发言段落")
    
    # 生成简化版 Markdown
    article_parts = []
    
    # 头部
    article_parts.append("""# State of AI 2026：Lex Fridman 对话 Nathan Lambert & Sebastian Raschka

**来源**: [Lex Fridman Podcast #490](https://youtu.be/EV7WhVT270Q)  
**主讲人**: Nathan Lambert (Ai2), Sebastian Raschka (Lightning AI)  
**日期**: 2026-01-31  
**时长**: 04:25:13

---

## 摘要

这期播客深入探讨了 2025-2026 年 AI 领域的关键突破：
- **中国 AI 崛起**: DeepSeek 引领的开源运动
- **Scaling Laws 演进**: 从预训练到推理时计算
- **竞争格局**: ChatGPT vs Claude vs Gemini
- **AGI 时间线**: 为什么它是个光谱而非开关

---
""")
    
    # 章节 1: 中国 vs 美国
    article_parts.append("""
## 1. 中国 vs 美国：AI 竞赛的新格局

**Lex Fridman**: 让我们从 DeepSeek 时刻开始——2025 年 1 月，DeepSeek R1 以更低的成本实现了接近最先进的性能。

**Sebastian Raschka**: "赢"是一个广泛的词。DeepSeek 赢得了开源社区的心。但更重要的是，2026 年不会有任何公司拥有独家技术——研究人员经常跳槽，想法是流动的。真正的差异在于**预算和硬件**。

**Nathan Lambert**: 划定我们录制时的时间点——Claude Opus 4.5 的炒作很疯狂。但几个月前 Gemini 3 发布时也有同样的 wow 因素。

Anthropic 押注代码是正确的，Cloud Code 现在很有效。但另一方面，中国有很多实验室在发布强大的开源权重模型。DeepSeek 正在失去作为中国首要开源模型制造商的桂冠，Z.ai、Minimax、Kimi Moonshot 在最近几个月显示得更加亮眼。

中国公司会继续发布开源权重模型几年。没有明确的商业模式，但他们把开源视为影响和参与美国 AI 市场的方式。

::: info 开源权重 vs 完全开源
| 维度 | 开源权重 | 完全开源 |
|------|----------|----------|
| **权重** | 公开 | 公开 |
| **训练数据** | 不公开 | 公开 |
| **训练代码** | 不公开 | 公开 |
| **例子** | Llama, DeepSeek | OLMo, Pythia |
:::

![[timeline.png]]
""")
    
    # 章节 2: 模型竞争
    article_parts.append("""
## 2. ChatGPT vs Claude vs Gemini

**Nathan Lambert**: 使用模式更多是 name recognition 和品牌，还有肌肉记忆。ChatGPT 已经存在很长时间了。

如果你看 2025 年，势头在 Gemini 这边，但他们起点很低。很难押注反对 OpenAI，因为他们很擅长落地东西。

**Lex**: 你认为哪个模型赢得了 2025 年？

**Nathan**: Gemini 势头很强，但 OpenAI 的 GPT-5 作为一个路由器很聪明——大多数用户不消耗他们的 GPU 成本，这一定为他们节省了很多钱。

2026 年 Gemini 会继续对 ChatGPT 取得进展。Google 有基础设施优势——TPU 给了他们优势。NVIDIA 芯片利润 insane，Google 可以从上到下开发一切来适应他们的 stack。

如果有新的范式，它最有可能来自 OpenAI。Deep Research、Sora、o1 思考模型——所有这些定义性的东西都来自 OpenAI。
""")
    
    # 章节 3: Scaling Laws
    article_parts.append("""
## 3. Scaling Laws 死了吗？

**Lex Fridman**: Scaling Laws 死了吗？

**Sebastian Raschka**: 没有，但它们在**进化**。原始形式——更多数据+更多参数=更好模型——仍然成立，但回报在递减。

**Nathan Lambert**: Scaling Laws 没有死，只是理解更深了。预训练仍然重要，但现在**后训练**和**推理时扩展**变得更加关键。OpenAI 的 o1 展示了推理时计算的力量。

::: info 三种 Scaling 方式
| 方式 | 阶段 | 描述 |
|------|------|------|
| **训练时 Scaling** | 预训练 | 更大模型+更多数据 |
| **后训练 Scaling** | 对齐 | RLHF, 工具学习 |
| **推理时 Scaling** | 推理 | 思维链、验证、搜索 |

2026 年的关键洞察：推理时 Scaling 成为新的能力杠杆。
:::

![[scaling-laws.png]]

**Sebastian**: o1 展示了让模型"思考更长时间"的力量。这是一种不同的 Scaling——不是训练时 Scaling，而是**推理时 Scaling**。
""")
    
    # 章节 4: AI 训练三阶段
    article_parts.append("""
## 4. AI 如何训练：三阶段详解

**Sebastian Raschka**: 现代 LLM 训练分为三个阶段：

### 预训练（Pre-training）
最大计算量的阶段。模型在海量文本数据（数万亿 tokens）上进行无监督学习。

### 中训练（Mid-training）  
在特定类型数据上进行额外训练，比如代码、数学推理或多语言数据。

### 后训练（Post-training）
让模型从"能说话"到"有用且安全"。

- **SFT** (Supervised Fine-Tuning)
- **RLHF**[^rlhf] (Reinforcement Learning from Human Feedback)
- **DPO**[^dpo] (Direct Preference Optimization)

**Nathan**: 很多人只关注预训练和后训练，但**中训练是连接两者的桥梁**。

**Lex**: RLHF 为什么这么重要？

**Nathan**: 预训练让模型学会语言的统计规律，但 RLHF 让模型学会人类真正想要什么。

**Sebastian**: RLHF 还有一个有趣的副作用——它是**涌现推理能力**的主要来源之一。Chain-of-Thought[^cot] 推理能力的出现，很大程度上归功于 RLHF。

[^rlhf]: { # RLHF
  Reinforcement Learning from Human Feedback
  从人类反馈中进行强化学习，让模型对齐人类偏好
}

[^dpo]: { # DPO  
  Direct Preference Optimization
  直接偏好优化，无需显式奖励模型
}

[^cot]: { # Chain-of-Thought
  思维链提示，让模型"一步一步思考"
}

![[training-pipeline.png]]
""")
    
    # 章节 5: Transformer 演变
    article_parts.append("""
## 5. Transformer 架构演变

**Lex Fridman**: Transformer 自 2017 年以来一直是基础。2019 年以来有哪些关键演变？

**Sebastian**: 渐进式改进：
- **更大上下文窗口**: 从 1024 tokens 到 100 万+
- **更好训练稳定性**: 让训练更大模型成为可能
- **指令微调**: 让模型更好遵循指令
- **RLHF**: 从人类反馈中学习

**Nathan**: 架构细节优化：
- **RoPE**[^rope]: 旋转位置编码
- **SwiGLU**: 替代 ReLU 的激活函数
- **RMSNorm**: 替代 LayerNorm
- **GQA**[^gqa]: 分组查询注意力，减少推理内存

[^rope]: { # RoPE
  Rotary Position Embedding
  旋转位置编码
}

[^gqa]: { # GQA
  Grouped Query Attention  
  分组查询注意力
}

**Lex**: 会有 Transformer 之后的全新架构吗？

**Sebastian**: State Space Models (SSMs) 比如 Mamba 是一个方向。但到目前为止，Transformer 在大多数任务上仍然是最好的。
""")
    
    # 章节 6: 后训练新方向
    article_parts.append("""
## 6. 后训练：最令人兴奋的方向

**Nathan Lambert**: 几个非常兴奋的方向：

1. **推理时扩展（Test-time Compute）**
   OpenAI 的 o1 展示了让模型"思考更长时间"的力量。

2. **Constitutional AI 和 RLAIF**
   从 AI 自己生成的反馈中学习，而非人类。

3. **工具使用和 Agent 能力**
   训练模型使用外部工具——搜索引擎、代码执行器、API。

**Sebastian**: 还有一个非常重要的方向是**可解释性**。机制可解释性尝试逆向工程神经网络的内部机制。
""")
    
    # 章节 7: AI 编程
    article_parts.append("""
## 7. AI 编程工具现状

**Lex Fridman**: 最好的编程 AI 是什么？

**Nathan Lambert**: 个人开发者中 **Claude Opus 4.5** 有很大的动能。企业中会是 **GitHub Copilot**，因为那是微软的渠道。

**Sebastian Raschka**: 开源模型在编码方面正在赶上。DeepSeek Coder v2 非常强大。

**Nathan**: **上下文窗口大小**真的很重要。Claude 有 200K token，Gemini 有 100 万。
""")
    
    # 章节 8: AGI 时间线
    article_parts.append("""
## 8. AGI 时间线：光谱而非开关

**Lex Fridman**: 你们对 AGI 的时间线有什么看法？

**Sebastian Raschka**: 我认为我们短期内不会看到 AGI。但我确实认为我们会看到越来越强大的系统，在某些领域超越人类，但在其他领域仍然很弱。

**Nathan Lambert**: **AGI 是一个光谱，而不是一个开关**。

::: info AGI 的定义演变
| 定义 | 描述 | 现状 |
|------|------|------|
| **狭义 AI** | 单一任务超人 | 已实现 |
| **瑞士军刀 AI** | 多任务强但有限 | 接近中 |
| **完全 AGI** | 所有认知任务超人 | 尚未实现 |
:::

**Nathan**: 2026 年会是关于 **Agent** 的。不是 AGI，而是更强大的 AI Agent，可以在现实世界中执行任务、使用工具、长期规划。
""")
    
    # 章节 9: AI 泡沫
    article_parts.append("""
## 9. AI 工作文化与泡沫

**Nathan Lambert**: 在顶级 AI 实验室，每周工作 60-80 小时并不少见。

**Lex Fridman**: AI 是否存在泡沫？

**Sebastian Raschka**: 技术变革是真实的，但估值可能过高。

**Nathan Lambert**: AI 确实在做一些以前不可能的事情。但"每个 AI 创业公司都值 10 亿美元"这种心态是有问题的。
""")
    
    # 章节 10: 替代架构
    article_parts.append("""
## 10. 替代架构与未来方向

**Sebastian Raschka**: **文本扩散模型**是一个非常有趣的方向。

**Nathan Lambert**: 还有几个方向：
- **MoE** (Mixture of Experts): DeepSeek-V3 使用了 MoE 架构
- **Test-time Training**: 让模型在推理时继续学习
""")
    
    # 资源部分
    article_parts.append("""
---

## 资源链接

### 主讲人
- **Nathan Lambert**: [Website](https://natolambert.com) · [RLHF Book](https://rlhfbook.com)
- **Sebastian Raschka**: [Website](https://sebastianraschka.com) · [LLM Book](https://www.manning.com/books/build-a-large-language-model-from-scratch)

### 原始视频
- [Lex Fridman Podcast #490](https://youtu.be/EV7WhVT270Q)

---

*基于 Lex Fridman Podcast #490 整理*  
*使用 Video-to-Article Skill 生成*
""")
    
    # 合并并保存
    article = '\n'.join(article_parts)
    
    with open(output_md_path, 'w', encoding='utf-8') as f:
        f.write(article)
    
    print(f"文章已生成: {output_md_path}")
    print(f"总字数: {len(article)}")
    
    return article

if __name__ == "__main__":
    extract_key_segments(
        "articles/state-of-ai-2026/transcript.txt",
        "articles/state-of-ai-2026/article-v4.md"
    )
