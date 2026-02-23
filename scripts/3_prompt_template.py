#!/usr/bin/env python3
"""Step 3: AI 生成文章提示模板"""

template = """
你是一位专业的技术文章编辑。请将以下视频转录文本转换为结构化的 Markdown 文章。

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

## 核心洞见
- [关键洞察1]
- [关键洞察2]
- [关键洞察3]
```

### 正文结构
1. **章节划分** - 按主题分节（不是按时间）
2. **技术术语旁注** - 使用 [^term] 格式解释术语
3. **信息框** - 复杂概念使用 ::: info 框
4. **配图占位符** - 标注需要配图的位置: ![[image-name.png]]

### 旁注格式示例
```markdown
RLHF[^rlhf] 是一种对齐技术。

[^rlhf]: {
  # RLHF (Reinforcement Learning from Human Feedback)
  从人类反馈中进行强化学习
  三步骤：1)监督微调 2)奖励模型训练 3)RL优化
  [Ouyang et al. 2022](https://arxiv.org/abs/2203.02155)
}
```

### 超链接规则
- 链接：技术术语、论文、人物
- 纯文本：公司名（如 OpenAI, Google）

请转换以下转录文本：

---
{{transcript}}
---
"""

if __name__ == "__main__":
    print(template)
