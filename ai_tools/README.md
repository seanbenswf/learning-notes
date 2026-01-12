# 🤖 AI 开发工具配置

> Claude Code + 多模型协同开发环境

---

## 📚 文档导航

### 📖 快速开始

**新用户推荐阅读顺序**：
1. [使用指南](./ai_workflow_config.md) - 了解如何使用AI工具
2. [配置详情](./AI_TOOLS_SETUP.md) - 了解技术实现

### 📋 文档列表

| 文档 | 说明 | 目标读者 |
|------|------|---------|
| [**ai_workflow_config.md**](./ai_workflow_config.md) | 使用指南：工作流、使用技巧、FAQ | 👥 日常使用者 |
| [**AI_TOOLS_SETUP.md**](./AI_TOOLS_SETUP.md) | 技术配置：安装、配置、故障排查 | 🔧 配置维护者 |
| [**mcp_config_example.json**](./mcp_config_example.json) | MCP配置示例 | 🔧 配置参考 |

---

## 🎯 当前配置

### ✅ 已配置的AI工具

| 工具 | 状态 | 用途 |
|------|------|------|
| **Claude Sonnet 4.5** | 🟢 主力 | 代码编写、项目理解、综合任务 |
| **Gemini 2.5 Flash** | 🟢 就绪 | 知识查询、文献搜索、概念解释 |
| **Codex (GPT-5.2)** | 🟢 就绪 | 代码审查、优化建议、实现方案 |
| **Claude Haiku** | 🟢 可用 | 简单命令、格式转换、数据处理 |

### 🔗 配置位置

```
~/.claude.json                    # MCP全局配置
~/.claude/mcp-servers/gemini/     # Gemini MCP服务器
  ├── gemini-mcp-server.js
  └── node_modules/
```

---

## 🚀 快速命令

```bash
# 查看MCP服务器状态
claude mcp list

# 测试连接
# Gemini
mcp__gemini__gemini_query({ prompt: "测试" })
# Codex
mcp__codex__codex({ prompt: "测试" })
```

---

## 📊 使用统计

- **配置日期**: 2026-01-12
- **最后测试**: 2026-01-12
- **状态**: ✅ 全部正常

---

## 🔄 更新日志

### 2026-01-12
- ✅ 完成Codex MCP服务器配置
- ✅ 完成Gemini MCP服务器配置（自定义实现）
- ✅ 测试通过所有工具
- ✅ 文档结构化整理

---

## 💡 相关资源

- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- [Codex CLI](https://github.com/openai/codex-cli)
- [Gemini API](https://ai.google.dev/docs)

---

**返回**: [学习笔记主页](../README.md)
