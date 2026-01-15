# 🤖 AI 开发工具配置

> Claude Code + 多模型协同开发环境

---

## 📚 文档导航

### 📖 快速开始

**新用户推荐阅读顺序**：
1. [快速命令](./QUICK_COMMANDS.md) - 快速调用常用工具
2. [使用指南](./ai_workflow_config.md) - 了解如何使用AI工具
3. [配置详情](./AI_TOOLS_SETUP.md) - 了解技术实现

### 📋 文档列表

| 文档 | 说明 | 目标读者 |
|------|------|---------|
| [**ai_workflow_config.md**](./ai_workflow_config.md) | 使用指南：工作流、使用技巧、FAQ | 👥 日常使用者 |
| [**model_division.md**](./model_division.md) | 模型分工：多模型协同、成本优化 | 👥 效率优化者 |
| [**cheap_llm_config.md**](./cheap_llm_config.md) | Cheap LLM配置：低成本模型使用指南 | 💰 成本优化者 |
| [**literature_card_generator.md**](./literature_card_generator.md) | 文献卡片生成：PDF自动提取与卡片生成 | 📚 科研用户 |
| [**paper_analysis_workflow.md**](./paper_analysis_workflow.md) | 学术论文分析：深度理解定理、证明、算法 | 📚 科研用户 |
| [**paper_search_principles.md**](./paper_search_principles.md) | 论文搜索原则：防止LLM幻觉的文献检索规则 | 📚 科研用户 |
| [**paper_search_workflow.md**](./paper_search_workflow.md) | 文献搜索工作流：工程化实现方案与工具链 | 📚 科研用户 |
| [**paper_rename_workflow.md**](./paper_rename_workflow.md) | 文献批量重命名：使用Cheap LLM统一命名格式 | 📚 科研用户 |
| [**daily_archiving_workflow.md**](./daily_archiving_workflow.md) | 每日归档流程：标准化的每日更新和归档工作流 | 📋 项目管理者 |
| [**AI_TOOLS_SETUP.md**](./AI_TOOLS_SETUP.md) | 技术配置：安装、配置、故障排查 | 🔧 配置维护者 |
| [**MIGRATION_GUIDE.md**](./MIGRATION_GUIDE.md) | 迁移指南：如何将工具箱迁移到新环境 | 🚀 迁移部署者 |
| [**mcp_config_example.json**](./mcp_config_example.json) | MCP配置示例 | 🔧 配置参考 |

### 🛠️ 命令行工具

| 工具 | 说明 | 快速开始 |
|------|------|---------|
| [**cheap-llm-cli.py**](./scripts/README_CHEAP_LLM_CLI.md) | Cheap LLM CLI：基于自定义提示词的批处理工具 | 💸 [快速开始](./scripts/QUICKSTART.md) |

---

## 🎯 当前配置

### ✅ 已配置的AI工具

| 工具 | 状态 | 用途 |
|------|------|------|
| **Claude Sonnet 4.5** | 🟢 主力 | 代码编写、项目理解、综合任务 |
| **Gemini 2.5 Flash** | 🟢 就绪 | 知识查询、文献搜索、概念解释 |
| **Codex (GPT-5.2)** | 🟢 就绪 | 代码审查、优化建议、实现方案 |
| **Claude Haiku** | 🟢 可用 | 简单命令、格式转换、数据处理 |
| **Cheap LLM (多模型)** | 🟢 就绪 | 重复性任务、批量处理、低成本操作 |
| **GLM4.7 (日常秘书)** | 🟢 就绪 | 日常管理、任务协调、事务处理 |

### 🔗 配置位置

```
~/.claude/
├── AI_WORK_RULES.md             # 全局AI工作规则（适用所有项目）
├── .claude.json                 # MCP配置
└── mcp-servers/
    ├── gemini/                  # Gemini MCP服务器
    │   ├── gemini-mcp-server.js
    │   └── node_modules/
    └── cheap-llm/               # Cheap LLM MCP服务器（多模型）
        ├── cheap-llm-mcp-server.js
        ├── test-server.js
        └── node_modules/
```

---

## 🚀 快速命令

### MCP 工具调用（在 Claude 对话中）

```bash
# 查看MCP服务器状态
claude mcp list

# 测试连接
# Gemini
mcp__gemini__gemini_query({ prompt: "测试" })
# Codex
mcp__codex__codex({ prompt: "测试" })
# Cheap LLM（自动选择模型）
mcp__cheap-llm__cheap_llm_query({ prompt: "你好" })  # 自动使用qwen-turbo
mcp__cheap-llm__cheap_llm_query({ prompt: "Hello" }) # 自动使用gpt-5-nano
# Cheap LLM（手动指定模型）
mcp__cheap-llm__cheap_llm_query({ prompt: "测试", model: "gpt-4.1-nano" })
```

### CLI 工具（命令行直接使用）

```bash
# 进入脚本目录
cd ~/learning-notes/ai_tools/scripts

# 生成文献卡片（单个文件）
python3 cheap-llm-cli.py process paper.pdf \
  -t templates/literature_card.txt \
  -o card.md

# 批量处理文献
python3 cheap-llm-cli.py batch papers/ cards/ \
  -t templates/literature_card.txt

# 提取知识卡片（JSON 格式）
python3 cheap-llm-cli.py process document.txt \
  -t templates/cards_extraction.txt \
  --json \
  -o cards.json

# 翻译文档
python3 cheap-llm-cli.py process doc.txt \
  -t templates/translate_to_chinese.txt \
  -o doc_zh.txt

# 查看更多命令
python3 cheap-llm-cli.py --help
```

---

## 📊 使用统计

- **配置日期**: 2026-01-12
- **最后测试**: 2026-01-12
- **最后更新**: 2026-01-15
- **状态**: ✅ 全部正常

---

## 🔄 更新日志

### 2026-01-15
- ✅ 创建每日归档流程文档（daily_archiving_workflow.md）
  - 标准化的每日更新和归档工作流
  - 包含完整的流程步骤和模板

### 2026-01-14
- ✅ GLM4.7 (日常秘书) 入职
  - 负责日常管理和任务协调
  - 处理事务性工作

### 2026-01-12
- ✅ 完成Codex MCP服务器配置
- ✅ 完成Gemini MCP服务器配置（自定义实现）
- ✅ 完成Cheap LLM MCP服务器配置（支持多模型自动切换）
  - qwen-turbo：中文任务
  - gpt-5-nano：英文任务
  - gpt-4.1-nano：需要更高质量时
- ✅ 创建 Cheap LLM CLI 工具（cheap-llm-cli.py）
  - 基于自定义提示词模板的批处理工具
  - 支持 PDF/TXT/MD 文件处理
  - 支持 JSON 输出模式
  - 提供 4 个预置模板（卡片提取、文献卡片、翻译、总结）
  - 完整文档和快速开始指南
- ✅ 测试通过所有工具
- ✅ 文档结构化整理

---

## 💡 相关资源

- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- [Codex CLI](https://github.com/openai/codex-cli)
- [Gemini API](https://ai.google.dev/docs)

---

**返回**: [学习笔记主页](../README.md)