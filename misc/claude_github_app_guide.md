# Claude Code GitHub App 使用指南

> 理解 Claude 如何在 GitHub 上自动帮助你

**最后更新**: 2026-01-13

---

## 🤖 Claude Code GitHub App 是什么？

简单来说，它是一个**AI 助手机器人**，可以在 GitHub 上自动帮你：
- 审查代码
- 回答问题
- 执行任务
- 提供建议

**类比**：
- 就像微信群里的 @机器人
- 或者 Siri/小爱同学，但专门为代码工作设计

---

## 📋 已安装的两个工作流

### 1. Claude PR 助手 (`claude.yml`)

**触发条件**：当你在 Issue 或 PR 中 @claude 时

**使用方法**：
```
# 在 PR 评论中
@claude 帮我审查这个 PR

# 在 Issue 中
@claude 这个 bug 怎么修复？

# 在 PR 评论中
@claude 帮我写一个测试用例
```

**它会做什么**：
1. 读取你的问题或请求
2. 分析相关代码
3. 在评论中回复你
4. 如果需要，还可以直接修改代码

**实际例子**：
```
你：@claude 这个函数有什么问题吗？
Claude：这个函数有以下问题：
1. 缺少错误处理
2. 变量命名不清晰
3. 建议改为...
```

### 2. Claude 代码审查 (`claude-code-review.yml`)

**触发条件**：当你创建或更新 PR 时**自动触发**

**它会做什么**：
1. 自动审查你的代码
2. 检查常见问题：
   - 代码质量
   - 潜在 bug
   - 性能问题
   - 安全漏洞
3. 在 PR 中添加审查评论

**实际例子**：
```
你创建 PR → Claude 自动审查 → 在 PR 中评论：

✅ 代码质量良好
⚠️ 建议：
- 第 42 行可以优化性能
- 第 58 行缺少错误处理
💡 提示：
- 考虑添加单元测试
```

---

## 🎯 在今天的工作中的作用

### 今天发生了什么

1. **你运行了** `/install-github-app`
   - 安装了 Claude Code GitHub App
   - 自动创建了两个工作流文件

2. **GitHub 自动创建了 PR**
   - PR #1: 添加 Claude 工作流
   - 包含两个文件：
     - `.github/workflows/claude.yml`
     - `.github/workflows/claude-code-review.yml`

3. **PR 被自动合并到 main**
   - 这就是为什么你的本地落后 3 个提交

4. **我帮你同步并提交了今天的工作**
   - 先 pull 下载了这 3 个提交
   - 然后 push 了你今天的 26 个文件修改

### 如果我们用了 PR 方式

假设今天我们创建了一个 PR，流程会是：

```
1. 你：创建 PR "Add: 项目管理系统重构"

2. Claude 自动审查（claude-code-review.yml 触发）：
   ✅ 文档结构清晰
   ✅ 日志系统设计合理
   💡 建议：README.md 可以添加更多示例

3. 你可以 @claude 提问：
   你：@claude 这个日志系统设计有什么可以改进的？
   Claude：建议添加日志归档功能...

4. 审查通过后合并
```

---

## 💡 实际使用场景

### 场景 1: 代码审查

**不用 Claude**：
```
你写代码 → 提交 PR → 等别人审查 → 修改 → 再等审查
```

**用 Claude**：
```
你写代码 → 提交 PR → Claude 立即审查 → 你根据建议修改 → 完成
```

**优势**：
- ⚡ 即时反馈（不用等人）
- 🎓 学习机会（从建议中学习）
- 🔍 发现隐藏问题

### 场景 2: 问答助手

**例子 1 - 询问代码**：
```
你在 PR 中：@claude 这个算法的时间复杂度是多少？
Claude：这个算法的时间复杂度是 O(n²)，因为...
```

**例子 2 - 请求帮助**：
```
你在 Issue 中：@claude 帮我写一个 Python 脚本，批量重命名文件
Claude：这是一个示例脚本：
[提供完整代码]
```

**例子 3 - 代码优化**：
```
你在 PR 中：@claude 这段代码可以优化吗？
Claude：可以优化为：
[提供优化后的代码]
性能提升约 30%
```

### 场景 3: 自动化任务

**例子 1 - 更新文档**：
```
你：@claude 根据这次 PR 的修改，更新 README.md
Claude：已更新 README.md，添加了以下内容...
```

**例子 2 - 生成测试**：
```
你：@claude 为这个函数生成单元测试
Claude：这是测试代码：
[提供完整测试]
```

---

## 🔄 完整工作流示例

### 使用 PR + Claude 的完整流程

#### 步骤 1: 创建分支并修改
```bash
git checkout -b feature/add-notes
# 修改文件...
git add .
git commit -m "Add: 新增研究笔记"
git push -u origin feature/add-notes
```

#### 步骤 2: 在 GitHub 创建 PR
- 访问 GitHub 仓库
- 点击 "Compare & pull request"
- 填写标题和描述
- 创建 PR

#### 步骤 3: Claude 自动审查
- Claude 自动触发（`claude-code-review.yml`）
- 几分钟后，在 PR 中看到 Claude 的评论
- 评论包含：
  - ✅ 通过的检查
  - ⚠️ 需要注意的问题
  - 💡 改进建议

#### 步骤 4: 与 Claude 互动
```
你：@claude 第 42 行的警告是什么意思？
Claude：这个警告是因为...建议修改为...

你：@claude 帮我修复这个问题
Claude：已创建修复建议，请查看...
```

#### 步骤 5: 修改并更新
```bash
# 根据建议修改代码
git add .
git commit -m "Fix: 根据 Claude 建议修复问题"
git push
```

#### 步骤 6: Claude 再次审查
- PR 更新后，Claude 自动重新审查
- 确认问题已修复

#### 步骤 7: 合并 PR
- 所有检查通过
- 点击 "Merge pull request"
- 完成！

---

## ⚙️ 工作流配置详解

### `claude.yml` - 手动触发

```yaml
on:
  issue_comment:        # Issue 评论
  pull_request_review_comment:  # PR 评论
  issues:               # Issue 创建
  pull_request_review:  # PR 审查
```

**触发方式**：在评论中包含 `@claude`

**权限**：
- 读取代码
- 读取 PR 和 Issue
- 读取 CI 结果

### `claude-code-review.yml` - 自动触发

```yaml
on:
  pull_request:
    types: [opened, synchronize, ready_for_review, reopened]
```

**触发时机**：
- `opened`: PR 创建时
- `synchronize`: PR 更新时
- `ready_for_review`: 标记为准备审查时
- `reopened`: PR 重新打开时

**执行任务**：
- 运行代码审查插件
- 分析代码质量
- 提供改进建议

---

## 🎓 最佳实践

### 1. 何时使用 @claude

**适合**：
- ✅ 询问代码问题
- ✅ 请求代码审查
- ✅ 寻求优化建议
- ✅ 生成测试或文档

**不适合**：
- ❌ 闲聊（浪费 API 调用）
- ❌ 已经很明显的问题
- ❌ 需要人类判断的决策

### 2. 如何写好请求

**❌ 不好的请求**：
```
@claude 看看这个
```

**✅ 好的请求**：
```
@claude 请审查这个函数的性能，特别关注循环部分
```

**✅ 更好的请求**：
```
@claude 这个函数处理大数据集时很慢，请帮我：
1. 分析性能瓶颈
2. 提供优化建议
3. 估算优化后的性能提升
```

### 3. 充分利用自动审查

**技巧**：
- 每次 PR 都会自动审查，不需要手动触发
- 认真阅读 Claude 的建议
- 不理解的地方可以 @claude 追问
- 把建议当作学习机会

---

## 💰 成本考虑

### API 调用

每次触发 Claude 都会消耗 API 调用：
- 自动代码审查：每个 PR 一次
- @claude 互动：每次提问一次

### 优化建议

1. **合理使用自动审查**
   - 可以配置只审查特定文件（如 `src/**/*.py`）
   - 可以配置只审查特定作者的 PR

2. **减少不必要的 @claude**
   - 先自己思考
   - 查阅文档
   - 确实需要时再问

3. **批量处理**
   - 一次性问多个问题
   - 而不是分开多次问

---

## 🔒 安全和隐私

### Claude 能看到什么？

- ✅ 你的代码
- ✅ PR 和 Issue 的内容
- ✅ 提交历史
- ❌ 你的 API keys（如果正确配置了 secrets）
- ❌ 私密文件（如果在 .gitignore 中）

### 如何保护隐私？

1. **使用 GitHub Secrets**
   - API keys 存储在 Secrets 中
   - Claude 看不到实际的 key

2. **配置 .gitignore**
   - 敏感文件不提交到 Git
   - Claude 就看不到

3. **审查权限**
   - 定期检查 GitHub App 的权限
   - 只给必要的权限

---

## 📊 对比：有 Claude vs 没有 Claude

### 没有 Claude

```
写代码 → 提交 PR → 等人审查（可能要等几小时或几天）
       → 收到反馈 → 修改 → 再等审查 → 合并
```

**问题**：
- ⏰ 等待时间长
- 👥 需要别人有空
- 📚 学习机会少

### 有 Claude

```
写代码 → 提交 PR → Claude 立即审查（几分钟）
       → 收到详细反馈 → 修改 → Claude 再次审查 → 合并

       期间可以随时 @claude 提问
```

**优势**：
- ⚡ 即时反馈
- 🤖 24/7 可用
- 🎓 持续学习
- 💡 发现隐藏问题

---

## 🎯 下一步建议

### 1. 尝试创建一个测试 PR

```bash
# 创建测试分支
git checkout -b test/claude-review

# 修改一个文件（故意留一些可以改进的地方）
echo "# Test" >> test.md

# 提交并推送
git add test.md
git commit -m "Test: 测试 Claude 审查"
git push -u origin test/claude-review
```

### 2. 在 GitHub 上创建 PR

- 观察 Claude 的自动审查
- 尝试 @claude 提问
- 体验完整流程

### 3. 学习从反馈中改进

- 认真阅读 Claude 的建议
- 理解为什么这样建议
- 应用到以后的代码中

---

## ❓ 常见问题

### Q1: Claude 会自动修改我的代码吗？

**答**：不会自动修改。Claude 只会：
- 提供建议
- 在评论中展示修改示例
- 你需要手动应用修改

### Q2: 如果 Claude 的建议不对怎么办？

**答**：
- Claude 不是完美的
- 你可以忽略不合理的建议
- 可以 @claude 说明为什么不采纳
- 最终决策权在你

### Q3: 每次 PR 都要等 Claude 审查吗？

**答**：
- Claude 审查通常很快（几分钟）
- 可以配置为可选（不阻塞合并）
- 紧急情况可以直接合并

### Q4: 可以关闭自动审查吗？

**答**：可以，有几种方式：
1. 删除 `.github/workflows/claude-code-review.yml`
2. 在文件中添加条件，只审查特定 PR
3. 临时禁用工作流

---

## 🔗 相关文档

- [Git/GitHub 工作流指南](./git_github_guide.md)
- [GitHub Actions 文档](https://docs.github.com/actions)
- [Claude Code 官方文档](https://code.claude.com/docs)

---

**总结**：Claude Code GitHub App 就像一个 24/7 在线的 AI 代码审查员和助手，可以即时帮你审查代码、回答问题、提供建议。它不会自动修改你的代码，但会让你的开发流程更高效、更有学习价值！
