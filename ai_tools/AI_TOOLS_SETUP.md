# AI工具配置记录

## 概述

本文档记录了Claude Code与Codex、Gemini通过MCP（Model Context Protocol）进行集成的配置过程。

## 配置日期

2026-01-12

## 已完成的配置

### 1. Codex MCP服务器 ✅

**功能**: OpenAI Codex代码生成模型
**实现方式**: 使用官方 `codex mcp-server`
**配置位置**: `~/.claude.json`
**API**: 通过反代服务访问

**配置详情**:
```json
{
  "codex": {
    "type": "stdio",
    "command": "/Users/weifengshang/.bun/bin/codex",
    "args": ["mcp-server"],
    "env": {
      "SSS_API_KEY": "sk-sssaicode-xxx"
    }
  }
}
```

**使用方式**:
- 在Claude Code中通过 `mcp__codex__codex` 工具调用
- 支持代码生成、代码审查等功能

### 2. Gemini MCP服务器 ✅

**功能**: Google Gemini大语言模型
**实现方式**: 自定义实现，使用Node.js原生https模块直接调用API
**配置位置**: `~/.claude/mcp-servers/gemini/`
**API**: 通过反代服务访问

**支持的模型**:
- `gemini-2.5-flash` (默认，推荐)
- `gemini-3-flash-preview` (最新预览版)
- `gemini-2.5-flash-lite` (轻量级版本)

**配置详情**:
```json
{
  "gemini": {
    "type": "stdio",
    "command": "node",
    "args": ["/Users/weifengshang/.claude/mcp-servers/gemini/gemini-mcp-server.js"],
    "env": {
      "GOOGLE_GEMINI_BASE_URL": "https://gemini.sssaicode.com/api",
      "GEMINI_API_KEY": "sk-sssaicode-xxx"
    }
  }
}
```

**使用方式**:
- 在Claude Code中通过 `mcp__gemini__gemini_query` 工具调用
- 可以指定不同的模型参数

**示例**:
```javascript
// 默认使用 gemini-2.5-flash
mcp__gemini__gemini_query({ prompt: "你的问题" })

// 指定模型
mcp__gemini__gemini_query({
  prompt: "你的问题",
  model: "gemini-2.5-flash-lite"
})
```

## 技术实现要点

### 关键决策

1. **不使用Google Genai SDK**
   - 原因: SDK在MCP环境下存在fetch兼容性问题
   - 解决: 使用Node.js原生https模块直接调用API

2. **仿照Codex MCP的实现方式**
   - 直接HTTP请求，简化实现
   - 代码清晰，易于维护和调试

3. **项目隔离**
   - MCP服务器代码移至 `~/.claude/mcp-servers/`
   - 学习笔记项目保持干净，不包含node_modules等技术文件

### 文件结构

```
~/.claude/
├── mcp-servers/
│   └── gemini/
│       ├── gemini-mcp-server.js  (主程序)
│       ├── package.json
│       └── node_modules/
└── .claude.json  (MCP配置)
```

### Gemini MCP服务器核心代码

```javascript
// 使用原生https模块调用Gemini API
async function callGeminiAPI(model, prompt) {
  return new Promise((resolve, reject) => {
    const url = `${GEMINI_BASE_URL}/v1beta/models/${model}:generateContent`;

    const postData = JSON.stringify({
      contents: [{ parts: [{ text: prompt }] }]
    });

    const options = {
      hostname: urlObj.hostname,
      port: 443,
      path: urlObj.pathname,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'x-goog-api-key': GEMINI_API_KEY,
      },
    };

    // ... https.request实现
  });
}
```

## 测试结果

### Codex测试
- ✅ 连接状态: 正常
- ✅ 代码生成: 正常
- ✅ 响应速度: 快

### Gemini测试
- ✅ 连接状态: 正常
- ✅ gemini-2.5-flash: 正常
- ✅ gemini-2.5-flash-lite: 正常
- ✅ 中文支持: 正常
- ✅ 响应速度: 快

## 后续改进方向

### 1. 功能增强

- [ ] **添加更多模型支持**
  - Claude系列模型
  - 其他开源模型(如Llama)

- [ ] **流式响应支持**
  - 目前是等待完整响应，可以改为流式输出
  - 提升长文本生成的用户体验

- [ ] **上下文管理**
  - 支持多轮对话
  - 保存对话历史

- [ ] **参数可配置化**
  - temperature、top_p等参数
  - 最大token数控制

### 2. 性能优化

- [ ] **缓存机制**
  - 缓存常见查询结果
  - 减少API调用次数

- [ ] **错误重试**
  - 网络错误自动重试
  - 指数退避策略

- [ ] **并发请求管理**
  - 请求队列
  - 速率限制

### 3. 用户体验

- [ ] **命令行工具**
  - 快速测试MCP服务器
  - 查看使用统计

- [ ] **配置管理**
  - 简化API密钥配置
  - 支持多个API提供商切换

- [ ] **日志和监控**
  - 详细的调用日志
  - 使用量统计
  - 错误追踪

### 4. 文档完善

- [ ] **使用指南**
  - 更多使用示例
  - 最佳实践

- [ ] **故障排查**
  - 常见问题FAQ
  - 调试技巧

- [ ] **API文档**
  - 详细的工具参数说明
  - 响应格式说明

### 5. 安全性

- [ ] **密钥管理**
  - 使用环境变量或密钥管理工具
  - 避免在配置文件中明文存储

- [ ] **访问控制**
  - API调用频率限制
  - 成本控制

## 相关资源

### 官方文档
- [Model Context Protocol (MCP) 规范](https://modelcontextprotocol.io/)
- [Codex CLI 文档](https://github.com/openai/codex-cli)
- [Gemini API 文档](https://ai.google.dev/docs)

### 配置文件位置
- MCP全局配置: `~/.claude.json`
- MCP项目配置: `{project}/.claude.json`
- Gemini服务器: `~/.claude/mcp-servers/gemini/`

### 常用命令
```bash
# 查看MCP服务器状态
claude mcp list

# 添加MCP服务器
claude mcp add <name> <command> [args...]

# 移除MCP服务器
claude mcp remove <name>

# 测试Gemini服务器
node ~/.claude/mcp-servers/gemini/gemini-mcp-server.js
```

## 问题记录

### 已解决的问题

1. **Gemini SDK fetch兼容性问题**
   - 问题: `@google/genai` SDK在MCP环境下fetch失败
   - 解决: 改用Node.js原生https模块

2. **模型名称不支持**
   - 问题: 默认模型名称不被反代API支持
   - 解决: 确认反代API支持的模型列表，使用正确的模型名

3. **项目文件污染**
   - 问题: 学习笔记项目包含大量技术文件
   - 解决: 将MCP服务器移至独立目录

## 总结

通过MCP协议成功将Codex和Gemini集成到Claude Code中，实现了：
- ✅ 多模型协同工作
- ✅ 统一的调用接口
- ✅ 灵活的配置管理
- ✅ 清晰的项目结构

这个配置为日后的AI辅助开发和学习提供了强大的基础设施。
