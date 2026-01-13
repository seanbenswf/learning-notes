# 🚀 AI 工具箱迁移指南

> 如何将整套 AI 开发工具迁移到新环境

**适用场景**：
- 🖥️ 迁移到新电脑
- 👤 切换到不同用户账户
- 📁 在新项目中使用相同工具

---

## 📦 需要迁移的组件

### 1. MCP 服务器（核心）

**位置**: `~/.claude/`

```
~/.claude/
├── .claude.json              # MCP 配置文件（包含 API keys）
└── mcp-servers/
    ├── gemini/               # Gemini MCP 服务器
    │   ├── gemini-mcp-server.js
    │   ├── package.json
    │   └── node_modules/
    ├── cheap-llm/            # Cheap LLM MCP 服务器
    │   ├── cheap-llm-mcp-server.js
    │   ├── package.json
    │   └── node_modules/
    └── codex/                # Codex（如果使用 bun 安装则不在此处）
```

**重要性**: ⭐⭐⭐⭐⭐ 必须迁移

### 2. 全局规则文件

**位置**: `~/.claude/AI_WORK_RULES.md`

**内容**: 上下文防火墙、模型分工、质量保证等规则

**重要性**: ⭐⭐⭐⭐⭐ 必须迁移

### 3. 环境变量

**位置**: `~/.zshrc` 或 `~/.bashrc`

**包含**:
- API Keys (OPENAI_API_KEY 等)
- Homebrew 镜像配置
- 其他环境变量

**重要性**: ⭐⭐⭐⭐⭐ 必须迁移

### 4. 项目文档（可选）

**位置**: `learning-notes/ai_tools/`

**内容**: 工作流文档、使用指南、脚本等

**重要性**: ⭐⭐⭐ 建议迁移（如果是新项目可以只迁移需要的部分）

### 5. 系统工具

- `pdftotext` (poppler)
- Python 3 及相关包
- Node.js (用于 MCP 服务器)
- Bun (如果使用 Codex)

**重要性**: ⭐⭐⭐⭐ 必须安装

---

## 🎯 迁移步骤

### 场景 A: 迁移到新电脑

#### Step 1: 导出配置（在旧电脑上）

```bash
# 创建迁移包目录
mkdir ~/ai-tools-migration
cd ~/ai-tools-migration

# 1. 复制 MCP 配置和服务器
cp -r ~/.claude .

# 2. 导出环境变量（手动编辑，移除敏感信息）
grep -E "OPENAI_API_KEY|HOMEBREW|SSS_API_KEY" ~/.zshrc > env_vars.txt

# 3. 复制项目文档（如果需要）
# cp -r ~/learning-notes/ai_tools ./

# 4. 创建依赖清单
cat > dependencies.txt << 'EOF'
# 系统工具
brew install poppler  # pdftotext
brew install node     # Node.js

# Python 包
pip3 install --user PyPDF2 openai

# Bun（如果使用 Codex）
curl -fsSL https://bun.sh/install | bash
EOF

# 5. 打包
cd ~
tar -czf ai-tools-migration.tar.gz ai-tools-migration/
```

#### Step 2: 传输到新电脑

```bash
# 方式 1: 使用 scp
scp ai-tools-migration.tar.gz user@new-computer:~/

# 方式 2: 使用云存储
# 上传到 Dropbox/Google Drive/iCloud 等

# 方式 3: 使用 USB 驱动器
```

#### Step 3: 在新电脑上安装（详见下一节）

---

### 场景 B: 在新电脑上安装

#### Step 1: 解压迁移包

```bash
cd ~
tar -xzf ai-tools-migration.tar.gz
cd ai-tools-migration
```

#### Step 2: 安装系统依赖

```bash
# 安装 Homebrew（如果没有）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 配置 Homebrew 镜像（可选，国内用户推荐）
# 参考 QUICK_REFERENCE.md 中的 Homebrew 配置

# 安装工具
brew install poppler node

# 安装 Python 包
pip3 install --user PyPDF2 openai

# 安装 Bun（如果使用 Codex）
curl -fsSL https://bun.sh/install | bash
```

#### Step 3: 恢复 MCP 配置

```bash
# 复制 MCP 配置和服务器
cp -r .claude ~/.claude

# 重新安装 Node.js 依赖
cd ~/.claude/mcp-servers/gemini
npm install

cd ~/.claude/mcp-servers/cheap-llm
npm install
```

#### Step 4: 配置环境变量

```bash
# 编辑 ~/.zshrc（或 ~/.bashrc）
nano ~/.zshrc

# 添加以下内容（从 env_vars.txt 复制，填入实际 API keys）
export OPENAI_API_KEY="sk-xxx"
export SSS_API_KEY="sk-sssaicode-xxx"

# Homebrew 镜像配置（可选）
export HOMEBREW_BREW_GIT_REMOTE="https://mirrors.tuna.tsinghua.edu.cn/git/homebrew/brew.git"
export HOMEBREW_CORE_GIT_REMOTE="https://mirrors.tuna.tsinghua.edu.cn/git/homebrew/homebrew-core.git"
export HOMEBREW_BOTTLE_DOMAIN="https://mirrors.tuna.tsinghua.edu.cn/homebrew-bottles"
export HOMEBREW_API_DOMAIN="https://mirrors.tuna.tsinghua.edu.cn/homebrew-bottles/api"
export HOMEBREW_NO_AUTO_UPDATE=1
export HOMEBREW_NO_INSTALL_FROM_API=1

# 保存并生效
source ~/.zshrc
```

#### Step 5: 验证安装

```bash
# 验证工具
pdftotext -v
node --version
python3 --version

# 验证 MCP 服务器
ls ~/.claude/mcp-servers/

# 启动 Claude Code 并测试
# 在 Claude 对话中运行：
# mcp__gemini__gemini_query({ prompt: "测试" })
# mcp__cheap-llm__cheap_llm_query({ prompt: "你好" })
```

---

### 场景 C: 在同一台电脑的新项目中使用

**好消息**: MCP 服务器是全局的，不需要重新配置！

只需要：

1. **复制项目配置文件**（可选）：
```bash
# 复制到新项目
cp ~/learning-notes/CLAUDE.md ~/new-project/
cp -r ~/learning-notes/ai_tools ~/new-project/
```

2. **修改项目配置**：
   - 编辑 `CLAUDE.md` 适配新项目
   - 保留或删除不需要的工作流文档

3. **开始使用**：
   - MCP 工具自动可用
   - 全局规则自动生效

---

## ✅ 验证清单

迁移完成后，逐项检查：

- [ ] `pdftotext -v` 显示版本号
- [ ] `node --version` 显示版本号
- [ ] `~/.claude/.claude.json` 存在且包含正确配置
- [ ] `~/.claude/AI_WORK_RULES.md` 存在
- [ ] 环境变量已设置（`echo $OPENAI_API_KEY`）
- [ ] Gemini MCP 测试成功
- [ ] Cheap LLM MCP 测试成功
- [ ] Codex MCP 测试成功（如果使用）

---

## 🔒 安全注意事项

### API Keys 管理

⚠️ **重要**: 不要将 API keys 提交到 Git 仓库！

**推荐做法**：

1. **使用环境变量**（已采用）：
   - API keys 存储在 `~/.zshrc`
   - 不包含在项目文件中

2. **创建模板文件**：
```bash
# 在项目中创建 .env.example
cat > .env.example << 'EOF'
OPENAI_API_KEY=your_key_here
SSS_API_KEY=your_key_here
EOF

# 实际的 .env 文件添加到 .gitignore
echo ".env" >> .gitignore
```

3. **迁移时**：
   - 手动复制 API keys
   - 不要通过不安全的渠道传输

---

## 🆘 常见问题

### Q1: MCP 服务器无法启动

**检查**：
- Node.js 是否安装？`node --version`
- 依赖是否安装？`ls ~/.claude/mcp-servers/gemini/node_modules`
- 配置文件是否正确？`cat ~/.claude/.claude.json`

**解决**：
```bash
cd ~/.claude/mcp-servers/gemini
npm install
```

### Q2: API 调用失败

**检查**：
- 环境变量是否设置？`echo $OPENAI_API_KEY`
- API key 是否有效？
- 网络是否正常？

**解决**：
```bash
# 重新设置环境变量
export OPENAI_API_KEY="sk-xxx"
source ~/.zshrc
```

### Q3: pdftotext 命令不存在

**解决**：
```bash
brew install poppler
```

### Q4: 不同操作系统的差异

**macOS → Linux**：
- Homebrew → apt/yum
- `~/.zshrc` → `~/.bashrc`
- 路径可能不同

**Windows**：
- 需要使用 WSL 或 Git Bash
- 路径格式不同

---

## 📚 相关文档

- [AI 工具配置](./AI_TOOLS_SETUP.md) - 详细配置说明
- [快速命令](./QUICK_COMMANDS.md) - 常用命令参考
- [模型分工](./model_division.md) - 了解各模型用途

---

## 🔄 更新日志

### 2026-01-13
- ✅ 创建迁移指南
- ✅ 覆盖三种迁移场景
- ✅ 添加验证清单和故障排查

---

**返回**: [AI 工具主页](./README.md)
