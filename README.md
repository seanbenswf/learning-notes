# 🎓 Learning Notes & Research Lab

个人学习笔记库 + 科研项目知识库

- **通用编程技巧** - Shell、C++、Python、系统工具等
- **项目研究笔记** - 与具体科研项目相关的知识和发现
- **算法与模式** - 数据结构、常见算法、最佳实践

## 📚 快速导航

### 📖 通用笔记分类

| 分类 | 链接 | 说明 |
|------|------|------|
| 🐚 Shell & Git | [shell/](shell/) | bash、zsh、git 工作流、系统命令 |
| ⚙️ C++ | [cpp/](cpp/) | STL、现代 C++、性能优化、编译调试 |
| 🐍 Python | [python/](python/) | NumPy/Pandas、异步编程、数据处理 |
| 📊 系统 & 工具 | [system/](system/) | Linux/macOS、Docker、DevOps、性能监控 |
| 📈 算法 & 数据结构 | [algorithms/](algorithms/) | 常见模式、复杂度分析、设计思想 |
| ✍️ 学术写作 | [writing/](writing/) | 论文句式、逻辑框架、说服力工具箱 |
| 🤖 AI 开发工具 | [ai_tools/](ai_tools/) | Claude Code、Codex、Gemini 多模型协同 |
| 🔧 杂项 | [misc/](misc/) | VS Code、编辑器技巧、有用资源 |

### 🔬 科研项目笔记

| 项目 | 链接 | 状态 |
|------|------|------|
| 🧬 DFT1 Sequence Reconstruction | [projects/DFT1_generic_orbit/](projects/DFT1_generic_orbit/) | 🟢 文档整理中 |
| 📊 Legendre Pair | [projects/legendre_pair/](projects/legendre_pair/) | 🟢 进行中 |
| 📊 其他项目... | [projects/](projects/) | 待补充 |

## ⚡ 快速参考

- **常用命令速查** → [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- **任务和日志管理** → [TODO.md](TODO.md) + [DAILY_LOG.md](DAILY_LOG.md)
- **AI 开发工具** → [ai_tools/](ai_tools/) - Claude Code + Codex + Gemini 协同配置
- **新项目创建** → [.templates/project_init_guide.md](.templates/project_init_guide.md) - 项目初始化指南
- **DFT1 项目索引** → [projects/DFT1_generic_orbit/INDEX.md](projects/DFT1_generic_orbit/INDEX.md)
- **全文搜索** → 本仓库 GitHub 搜索功能

## 🎯 项目与笔记的联动

```
DFT1_generic_orbit (主项目仓库)
├── 核心代码
├── README.md
└── 链接 → learning-notes/projects/DFT1_generic_orbit/
          ├── 实现笔记
          ├── 优化日志  
          ├── 算法探讨
          └── 调试记录
```

**优势**：
- 📝 技术决策可追溯
- 🔍 便于知识检索
- 📌 项目经验复用
- 🚀 加速类似项目开发

## 📋 任务和日志管理

### 系统结构

```
learning-notes/
├── TODO.md              # 高层次任务概览
├── DAILY_LOG.md         # 日志索引
├── logs/                # 全局日志（按天）
│   └── YYYY-MM-DD.md
└── projects/
    └── [项目名]/
        ├── todo.md      # 项目详细任务
        ├── plan.md      # 研究计划
        ├── notes.md     # 研究笔记
        └── logs/        # 项目日志（按天）
```

### 使用方法

**查看任务**：
- 主 TODO → 高层次概览，链接到项目详细任务
- 项目 todo.md → 具体任务列表

**记录工作**：
- 每日结束时创建 `logs/YYYY-MM-DD.md`
- 项目特定工作记录在 `projects/[项目名]/logs/`

**链接关系**：
- 主 TODO ↔ 项目 TODO（避免重复细节）
- 日志 → TODO（记录完成的任务）
- 笔记 → 日志（技术发现）

## 📝 笔记模板

新笔记推荐结构：

```markdown
# 主题标题

## 概述
简要说明这个技巧的作用和应用场景。

## 快速示例  
最简洁的可运行代码示例。

## 详细说明
原理、细节、最佳实践。

## 常见坑
容易出现的错误和解决方案。

## 参考资源
- [链接名](url)

## 相关笔记
如果与科研项目相关，链接到项目笔记。
```

## 🏷️ 标签系统

- `#basic` - 基础知识
- `#advanced` - 进阶技巧
- `#performance` - 性能优化
- `#pitfall` - 常见坑
- `#dft1` - DFT1 项目相关
- `#research` - 科研相关
- `#experiment` - 实验性功能
- `#oneshot` - 一次性工具

## 🔄 日常工作流

### ⏰ 每日归档流程

**重要提醒**：每天工作结束前，请执行每日归档流程，确保所有工作内容都被正确记录和整理。

📋 **标准流程**：
1. 使用 `git status --short` 查看今日所有变更
2. 识别新增/修改/删除的文件，判断归属项目
3. 为每个项目创建/更新今日日志（`projects/[项目名]/logs/YYYY-MM-DD.md`）
4. 更新项目的 `todo.md`, `plan.md`, `notes.md`
5. 创建全局今日日志（`logs/YYYY-MM-DD.md`）
6. 更新 `DAILY_LOG.md` 和根目录 `TODO.md`
7. 验证所有更新后提交到 Git

📖 **详细文档**：[每日归档流程](ai_tools/daily_archiving_workflow.md)

✨ **快速命令**：
```bash
# 执行每日归档（告诉 AI "执行每日归档" 即可）
# AI 会自动按照标准流程完成所有更新
```

### 添加通用笔记
```bash
cd ~/learning-notes
echo "# 新笔记" > shell/new_tip.md
# 编辑内容
git add . && git commit -m "Add: shell/new_tip.md" && git push
```

### 添加项目笔记
```bash
cd ~/learning-notes
echo "# 项目发现" > projects/DFT1_generic_orbit/findings.md
# 编辑内容
git add . && git commit -m "DFT1: 新发现或优化日志" && git push
```

### 添加项目日志

```bash
cd ~/learning-notes

# 创建项目今日日志
echo "# $(date +%Y-%m-%d) [项目名] 研究日志" > projects/legendre_pair/logs/$(date +%Y-%m-%d).md

# 编辑内容，记录今日完成的工作
# - 完成的工作
# - 关键发现
# - 技术要点
# - 下一步计划

git add . && git commit -m "Daily: 项目日志更新" && git push
```

### 从项目引用笔记

在 `DFT1_generic_orbit/README.md` 中：
```markdown
## 相关学习笔记
- [C++ 性能优化](https://github.com/用户名/learning-notes/blob/main/cpp/performance.md)
- [DFT1 实现细节](https://github.com/用户名/learning-notes/blob/main/projects/DFT1_generic_orbit/implementation.md)
- [并行编程技巧](https://github.com/用户名/learning-notes/blob/main/cpp/parallel.md)
```

## 💻 快速命令

### 设置别名
```bash
# 加到 ~/.zshrc 或 ~/.bashrc
alias notes='cd ~/learning-notes'
alias notes-edit='code ~/learning-notes'
alias notes-push='cd ~/learning-notes && git add . && git commit -m "Daily update" && git push'
alias notes-dft1='code ~/learning-notes/projects/DFT1_generic_orbit'
```

### 快速搜索
```bash
# 搜索笔记内容
grep -r "关键词" ~/learning-notes --include="*.md"

# 搜索 DFT1 相关笔记
grep -r "DFT1\|#dft1" ~/learning-notes --include="*.md"

# 找出所有有待完成的项目
grep -r "TODO\|FIXME" ~/learning-notes --include="*.md"
```

## 📊 统计

- **总笔记数**: 30+
- **活跃项目**: 2 (DFT1, Legendre Pair)
- **项目笔记**: DFT1 (15+), Legendre Pair (10+)
- **更新频率**: 每周 3-4 次
- **最后更新**: 2026-01-15

## 🎓 使用场景

### 场景 1: 开发新功能时学习相关技巧
1. 在项目中识别需要的技术（如 C++ 并行编程）
2. 在 `cpp/parallel.md` 中查阅最佳实践
3. 实现功能后，在 `projects/DFT1_generic_orbit/` 中记录应用
4. 标记 `#dft1` 便于后续查找

### 场景 2: 性能优化时追踪决策
1. 在 `projects/DFT1_generic_orbit/optimization.md` 记录问题
2. 参考 `cpp/performance.md` 中的优化技巧
3. 实现和测试，记录性能对比
4. 更新项目笔记和主项目 README

### 场景 3: 跨项目知识复用
1. 在 `projects/` 中查找相似的已解决问题
2. 参考通用笔记中的解决方案
3. 加快新项目的开发速度

## 🚀 持续目标

- 🎯 建立完整的个人知识体系
- 📚 为每个科研项目创建详细笔记
- 🔗 形成项目和通用知识的联动
- 📈 定期审视和整理，避免信息过时
- 🤝 便于与团队成员分享和协作

## 📄 许可证

MIT License - 自由使用和分享

---

**提示**: 此仓库与 [DFT1_generic_orbit](https://github.com/用户名/DFT1_generic_orbit) 配合使用效果最佳。

**建议**: 在两个仓库的 README 中相互链接，形成完整的知识管理系统。