# Git 和 GitHub 工作流详解

> 给非程序员的 Git/GitHub 使用指南

**最后更新**: 2026-01-13

---

## 🎯 核心概念

### Git 是什么？

Git 是一个**版本控制系统**，就像：
- 📝 Word 的"修订历史"功能
- 💾 游戏的"存档点"
- 📸 照片的"时光机"

**作用**：记录文件的每次修改，可以随时回到过去的任何版本。

### GitHub 是什么？

GitHub 是一个**在线代码托管平台**，就像：
- ☁️ iCloud/Google Drive（但专门为代码设计）
- 📚 图书馆（存放和分享代码）
- 👥 社交网络（程序员的朋友圈）

---

## 📚 基本术语

### Repository (仓库)
- **是什么**：一个项目的文件夹
- **类比**：一个 Word 文档的所有版本历史
- **例子**：你的 `learning-notes` 就是一个仓库

### Commit (提交)
- **是什么**：保存一次修改的快照
- **类比**：游戏的存档点
- **例子**：今天我们创建了一个 commit，包含 26 个文件的修改

### Branch (分支)
- **是什么**：代码的平行宇宙
- **类比**：Word 文档的"副本"，可以独立修改
- **例子**：
  ```
  main 分支（主线）:  A---B---C---D
                              \
  feature 分支（实验）:         E---F
  ```

### Pull Request (PR)
- **是什么**：请求合并代码的申请
- **类比**：向老师提交作业，等待批改
- **流程**：
  1. 你在分支上完成工作
  2. 创建 PR："老师，我写完了，请检查"
  3. 别人审查你的代码
  4. 通过后合并到主分支

### Push (推送)
- **是什么**：把本地修改上传到 GitHub
- **类比**：把 Word 文档上传到 iCloud
- **命令**：`git push`

### Pull (拉取)
- **是什么**：从 GitHub 下载最新修改
- **类比**：从 iCloud 下载最新版本
- **命令**：`git pull`

---

## 🔄 今天我做了什么

### 步骤 1: 查看状态
```bash
git status
```
**作用**：看看哪些文件被修改了
**结果**：发现 26 个文件有修改

### 步骤 2: 暂存修改
```bash
git stash
```
**作用**：临时保存修改（像"剪切"）
**原因**：需要先同步远程更新

### 步骤 3: 同步远程
```bash
git pull --rebase
```
**作用**：下载 GitHub 上的最新修改
**结果**：发现有 3 个新提交（GitHub Actions 工作流）

### 步骤 4: 恢复修改
```bash
git stash pop
```
**作用**：把之前暂存的修改拿回来（像"粘贴"）

### 步骤 5: 添加文件
```bash
git add .
```
**作用**：标记所有修改，准备提交
**类比**：把要上传的文件放进"购物车"

### 步骤 6: 创建提交
```bash
git commit -m "提交信息"
```
**作用**：创建一个存档点
**内容**：
- 26 个文件的修改
- 详细的提交说明
- 今天完成的所有工作

### 步骤 7: 推送到 GitHub
```bash
git push
```
**作用**：上传到 GitHub
**结果**：你的修改现在在云端了

---

## 🌳 两种工作流程

### 方式 1: 直接推送到 main（今天用的）

```
本地修改 → commit → push → GitHub main 分支
```

**优点**：
- ✅ 简单快速
- ✅ 适合个人项目

**缺点**：
- ❌ 没有代码审查
- ❌ 容易出错

**适用场景**：
- 个人学习笔记
- 小型项目
- 你是唯一的贡献者

### 方式 2: 通过 PR 提交（推荐）

```
本地修改 → 创建分支 → commit → push 分支 → 创建 PR → 审查 → 合并到 main
```

**优点**：
- ✅ 有代码审查
- ✅ 可以讨论修改
- ✅ 更安全

**缺点**：
- ❌ 步骤较多

**适用场景**：
- 团队协作
- 重要项目
- 需要审查的修改

---

## 📖 PR 工作流详解

### 完整流程示例

#### 1. 创建新分支
```bash
git checkout -b feature/add-theorem-analysis
```
**作用**：创建并切换到新分支
**分支名**：`feature/add-theorem-analysis`（功能/添加定理分析）

#### 2. 在分支上工作
```bash
# 修改文件
# ...

git add .
git commit -m "Add: Theorem 3.4 分析"
```

#### 3. 推送分支到 GitHub
```bash
git push -u origin feature/add-theorem-analysis
```
**作用**：把分支上传到 GitHub

#### 4. 创建 PR
在 GitHub 网页上：
1. 点击 "Compare & pull request"
2. 填写 PR 标题和描述
3. 点击 "Create pull request"

#### 5. 代码审查
- 别人（或 AI）审查你的代码
- 提出修改建议
- 你根据建议修改

#### 6. 合并 PR
- 审查通过后，点击 "Merge pull request"
- 你的修改合并到 main 分支
- 删除 feature 分支

---

## 🤖 GitHub Actions 是什么

### 定义
GitHub Actions 是**自动化工具**，就像：
- 🤖 扫地机器人（自动打扫）
- ⏰ 闹钟（定时执行任务）
- 🔍 自动检查器（检查代码质量）

### 今天同步的两个工作流

#### 1. `claude.yml` - Claude PR 助手
**作用**：
- 当你创建 PR 时自动触发
- Claude 自动审查代码
- 提供改进建议

**流程**：
```
创建 PR → 触发 Action → Claude 审查 → 在 PR 中评论
```

#### 2. `claude-code-review.yml` - Claude 代码审查
**作用**：
- 自动检查代码质量
- 发现潜在问题
- 提供优化建议

### 为什么有用？

1. **自动化**：不需要手动检查
2. **一致性**：每次都用相同标准
3. **学习**：从 AI 的建议中学习

---

## 💡 实用技巧

### 查看历史
```bash
# 查看提交历史
git log --oneline -10

# 查看某个文件的修改历史
git log --oneline -- README.md
```

### 撤销修改
```bash
# 撤销工作区的修改（还没 add）
git checkout -- file.txt

# 撤销暂存（已经 add，但没 commit）
git reset HEAD file.txt

# 撤销提交（已经 commit，但没 push）
git reset HEAD~1
```

### 查看差异
```bash
# 查看工作区 vs 暂存区
git diff

# 查看暂存区 vs 最后一次提交
git diff --cached

# 查看两次提交的差异
git diff HEAD~1 HEAD
```

---

## 🎓 学习路径

### 新手阶段（你现在在这里）
- ✅ 理解基本概念
- ✅ 会用 `git add`, `git commit`, `git push`
- ⏳ 学习分支和 PR

### 进阶阶段
- 熟练使用分支
- 理解 merge 和 rebase
- 解决冲突

### 高级阶段
- 使用 GitHub Actions
- 配置 CI/CD
- 团队协作最佳实践

---

## 🔗 推荐资源

### 交互式教程
- [Learn Git Branching](https://learngitbranching.js.org/) - 可视化学习 Git
- [GitHub Skills](https://skills.github.com/) - GitHub 官方教程

### 文档
- [Git 简明指南](https://rogerdudler.github.io/git-guide/index.zh.html)
- [GitHub 文档](https://docs.github.com/zh)

### 速查表
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)

---

## ❓ 常见问题

### Q1: 什么时候用 PR，什么时候直接 push？

**直接 push**：
- 个人项目
- 小修改（修正错别字）
- 紧急修复

**用 PR**：
- 团队项目
- 重要功能
- 需要讨论的修改

### Q2: 如果 push 错了怎么办？

```bash
# 撤销最后一次提交（保留修改）
git reset HEAD~1

# 强制推送（危险！）
git push --force
```

**注意**：如果别人已经基于你的提交工作，不要用 `--force`！

### Q3: 什么是 merge conflict（合并冲突）？

**场景**：
- 你修改了 file.txt 的第 10 行
- 别人也修改了 file.txt 的第 10 行
- Git 不知道该保留谁的修改

**解决**：
1. Git 会标记冲突的地方
2. 手动编辑文件，选择保留哪个版本
3. `git add` + `git commit`

### Q4: 为什么要写详细的 commit 信息？

**好处**：
- 📝 记录修改原因
- 🔍 方便查找历史
- 👥 帮助团队理解
- 🤖 AI 可以更好地理解你的工作

**格式建议**：
```
类型: 简短描述（50 字以内）

详细说明：
- 为什么做这个修改
- 修改了什么
- 有什么影响

相关 Issue: #123
```

---

## 🎯 下一步

### 建议你尝试

1. **创建一个测试分支**
   ```bash
   git checkout -b test-branch
   # 修改一些文件
   git add .
   git commit -m "Test: 测试分支功能"
   git push -u origin test-branch
   ```

2. **在 GitHub 上创建 PR**
   - 访问你的仓库
   - 点击 "Compare & pull request"
   - 填写描述
   - 创建 PR

3. **合并 PR**
   - 审查修改
   - 点击 "Merge pull request"
   - 删除分支

---

## 📊 今天的提交总结

### 统计
- **26 个文件修改**
- **+3121 行新增**
- **-284 行删除**

### 主要内容
1. 日志系统重构
2. TODO 系统优化
3. Legendre Pair 项目结构化
4. AI 工作流文档化
5. 开发环境配置

### 提交信息
```
Add: 项目管理系统重构与工作流文档化 (2026-01-13)

包含 6 大类更新，详细记录了今天的所有工作
```

---

**提示**：这个文档会随着你的学习不断更新。有问题随时问！
