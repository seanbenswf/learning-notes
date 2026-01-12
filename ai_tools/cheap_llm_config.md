# 💸 Cheap LLM 配置说明

> 低成本大语言模型工具 - 用于重复性任务和批量处理

---

## 📋 目录

- [概述](#概述)
- [已配置模型](#已配置模型)
- [使用方法](#使用方法)
- [成本对比](#成本对比)
- [最佳实践](#最佳实践)
- [技术细节](#技术细节)

---

## 🎯 概述

Cheap LLM 是一个支持多个低成本模型的 MCP 工具，专门用于：

- ✅ 批量文本改写
- ✅ 文档翻译
- ✅ 代码注释生成
- ✅ 格式转换
- ✅ 简单的文本清理和标准化

**核心优势**：
- 💰 成本比 Sonnet 低 90-95%
- 🌍 自动语言检测和模型选择
- ⚡ 支持中英文任务
- 🔧 可手动指定模型

---

## 🤖 已配置模型

| 模型 | 输入成本 | 输出成本 | TPM | 适用场景 |
|------|---------|---------|-----|---------|
| **qwen-turbo** | $0.00048/1K | $0.00996/1K | 6M | 中文文本处理（默认） |
| **gpt-5-nano** | $0.0006/1K | $0.0048/1K | 2M | 英文简单任务（默认） |
| **gpt-4.1-nano** | $0.0012/1K | $0.0048/1K | 2M | 需要更高质量时 |

### 🎨 自动选择逻辑

```
检测到中文字符 → qwen-turbo
纯英文文本      → gpt-5-nano
手动指定        → 使用指定模型
```

---

## 🚀 使用方法

### 方法1：自动模式（推荐）

工具会自动检测语言并选择最合适的模型：

```javascript
// 中文任务 - 自动使用 qwen-turbo
mcp__cheap-llm__cheap_llm_query({
  prompt: "请帮我改写这段话：人工智能正在改变世界"
})

// 英文任务 - 自动使用 gpt-5-nano
mcp__cheap-llm__cheap_llm_query({
  prompt: "Rewrite this: AI is transforming the world"
})
```

### 方法2：手动指定模型

当你需要更高质量或特定模型时：

```javascript
// 使用 gpt-4.1-nano（质量更好）
mcp__cheap-llm__cheap_llm_query({
  prompt: "你好，请翻译：Hello World",
  model: "gpt-4.1-nano"
})

// 强制使用 qwen-turbo（即使是英文）
mcp__cheap-llm__cheap_llm_query({
  prompt: "Hello, how are you?",
  model: "qwen-turbo"
})
```

### 方法3：指定语言提示

```javascript
// 明确指定语言
mcp__cheap-llm__cheap_llm_query({
  prompt: "混合 text 怎么处理",
  language: "zh"  // 强制使用中文模型
})
```

---

## 💰 成本对比

### 处理 100K tokens 的成本（约 7.5万汉字）

| 模型 | 输入+输出成本 | 相对 Sonnet | 节省 |
|------|-------------|------------|------|
| Claude Sonnet 4.5 | ~$10.00 | 基准 | - |
| Gemini 2.5 Flash | ~$0.90 | 1/11 | 91% |
| **qwen-turbo** | **~$1.04** | **1/10** | **90%** |
| **gpt-5-nano** | **~$0.54** | **1/19** | **95%** |
| **gpt-4.1-nano** | **~$0.60** | **1/17** | **94%** |

### 典型任务成本示例

#### 任务1：批量改写500个产品描述（每个100字）

```
总tokens: ~50K tokens
Sonnet:      $5.00
Cheap LLM:   $0.27 (qwen-turbo)
节省:        $4.73 (95%)
```

#### 任务2：翻译10篇技术文档（每篇2000字）

```
总tokens: ~60K tokens
Sonnet:      $6.00
Cheap LLM:   $0.32 (gpt-5-nano)
节省:        $5.68 (95%)
```

#### 任务3：为100个函数生成注释

```
总tokens: ~30K tokens
Sonnet:      $3.00
Cheap LLM:   $0.18 (gpt-4.1-nano)
节省:        $2.82 (94%)
```

---

## 🎯 最佳实践

### ✅ 适合使用 Cheap LLM 的场景

1. **文本改写和润色**
   ```
   原文 → Cheap LLM → 改写版本
   ```

2. **批量翻译**
   ```
   英文文档 → Cheap LLM → 中文文档
   中文文档 → Cheap LLM → 英文文档
   ```

3. **代码注释生成**
   ```
   函数代码 → Cheap LLM → 添加注释
   ```

4. **格式转换**
   ```
   Markdown → Cheap LLM → HTML
   JSON → Cheap LLM → YAML
   ```

5. **简单的数据清理**
   ```
   杂乱文本 → Cheap LLM → 标准化文本
   ```

### ❌ 不适合使用 Cheap LLM 的场景

1. **数学证明和算法设计** ⚠️
   - 使用 Sonnet（我本人）

2. **代码调试和复杂问题** ⚠️
   - 使用 Sonnet 或 Codex

3. **需要深度推理的任务** ⚠️
   - 使用 Sonnet

4. **关键业务逻辑** ⚠️
   - 使用 Sonnet

### 💡 梯度降级策略

```
简单任务 → Cheap LLM → 失败/质量不佳 → 升级到 Haiku/Gemini
中等任务 → Haiku/Gemini → 失败 → 升级到 Sonnet
复杂任务 → 直接使用 Sonnet
```

---

## 🔧 技术细节

### 配置位置

```bash
# MCP 服务器位置
~/.claude/mcp-servers/cheap-llm/cheap-llm-mcp-server.js

# 配置文件
~/.claude.json
```

### API 配置

- **Base URL**: `https://openkey.cloud`
- **Endpoint**: `/v1/chat/completions`
- **格式**: OpenAI 兼容格式

### 特殊处理

- `gpt-5-nano` 只支持默认 temperature (1)，代码已自动处理
- 其他模型使用 temperature=0.7

### 测试

```bash
# 运行测试脚本
cd ~/.claude/mcp-servers/cheap-llm
node test-server.js
```

---

---

## 🛠️ CLI 工具

除了通过 MCP 在 Claude 对话中调用，Cheap LLM 还提供了独立的命令行工具，可以直接使用或让 Claude 帮你调用。

### 工具位置

```bash
~/learning-notes/ai_tools/scripts/cheap-llm-cli.py
```

### 核心特性

- ✅ **自定义提示词模板**：用 `{{TEXT}}` 占位符注入文件内容
- ✅ **批量处理能力**：一键处理整个目录
- ✅ **多格式支持**：TXT、Markdown、PDF
- ✅ **JSON 输出模式**：结构化数据提取
- ✅ **自动模型选择**：中文用 qwen-turbo，英文用 gpt-5-nano

### 快速使用

```bash
cd ~/learning-notes/ai_tools/scripts

# 生成文献卡片
python3 cheap-llm-cli.py process paper.pdf \
  -t templates/literature_card.txt \
  -o card.md

# 批量处理
python3 cheap-llm-cli.py batch papers/ cards/ \
  -t templates/literature_card.txt

# 查看帮助
python3 cheap-llm-cli.py --help
```

### 两种使用方式

**方式1：自己直接使用**（命令行）
- 完全控制，随时使用
- 不消耗 Claude 的上下文
- 可以写到脚本里自动化

**方式2：让 Claude 帮你调用**（对话中）
- 只需说"帮我批量处理 papers/ 目录"
- Claude 不读取文件内容（遵循防火墙规则）
- Claude 直接调用工具并报告结果

### 详细文档

- [完整使用文档](./scripts/README_CHEAP_LLM_CLI.md)
- [5 分钟快速开始](./scripts/QUICKSTART.md)
- [预置模板](./scripts/templates/)

---

## 🔗 相关文档

- [模型分工策略](./model_division.md) - 了解何时使用哪个模型
- [AI工作流配置](./ai_workflow_config.md) - 日常使用指南
- [技术配置](./AI_TOOLS_SETUP.md) - 安装和配置详情

---

**返回**: [AI工具主页](./README.md)
