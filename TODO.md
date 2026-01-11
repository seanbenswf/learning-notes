# 📋 待办事项总览

> **自动生成提示**：本文件由 AI 从 DAILY_LOG.md 提取并组织，每次请求时会自动更新

**最后更新**: 2026-01-11  
**数据来源**: [DAILY_LOG.md](DAILY_LOG.md)

---

## 🎯 当前活跃任务

### 高优先级

#### DFTN_seq C++ 迁移 #dft1 #cpp
- **状态**: 进行中 (80%)
- **截止日期**: 2026-01-15
- **子任务**:
  - [x] 完成代码编写（450 行，FFTW3 + JSON）
  - [x] 修复编译警告（std::move）
  - [ ] 编译测试并验证正确性
  - [ ] 性能基准测试（vs Python）
  - [ ] 集成到 DFT1 流水线
- **相关笔记**: [projects/DFT1_generic_orbit/dftn_seq_cpp.md]
- **备注**: 预计 20-50x 加速

### 中优先级

#### 填充学习笔记示例 #learning-notes #documentation
- **状态**: 计划中
- **子任务**:
  - [ ] cpp/performance.md - C++ 性能优化技巧
  - [ ] cpp/numerical_computing.md - FFT、FFTW 使用
  - [ ] shell/git_workflow.md - Git 日常工作流
  - [ ] projects/DFT1_generic_orbit/optimization.md - 项目优化记录
- **预计时间**: 每个文件 30-60 分钟

#### 开发环境配置 #productivity
- **状态**: 计划中
- **子任务**:
  - [ ] 设置 shell alias (notes-dft1, notes-cpp, notes-edit)
  - [ ] 配置 VS Code 多文件夹工作区
  - [ ] 添加每日备份脚本（git auto-commit）

### 低优先级

#### GitHub Pages 配置 #optional
- **状态**: 想法阶段
- **描述**: 为 learning-notes 配置静态网站
- **优势**: 更好的阅读体验、可搜索

---

## ✅ 最近完成

### 2026-01-11
- ✅ 初始化 learning-notes 仓库
- ✅ 创建 GitHub 远程仓库 (seanbenswf/learning-notes)
- ✅ 编写核心文档（README, QUICK_REFERENCE, INDEX）
- ✅ 创建目录结构（7 大类 + DFT1 项目）
- ✅ DFT1 项目添加学习笔记交叉链接

---

## 📦 待归档

*(长期任务、已完成的大项目将在此归档)*

### 2026-01 - Learning Notes 系统搭建
- **状态**: ✅ 完成
- **成果**:
  - GitHub 仓库创建并推送
  - 与 DFT1 项目无缝集成
  - 建立日志 + AI 总结的工作流
- **学到的经验**:
  - 项目特定笔记 vs 通用笔记的组织方式
  - 使用标签系统实现跨类别检索
  - GitHub 交叉链接比子模块更灵活

---

## 🏷️ 标签索引

| 标签 | 任务数 | 相关任务 |
|------|--------|----------|
| #dft1 | 1 | DFTN_seq C++ 迁移 |
| #cpp | 2 | DFTN_seq 迁移, 性能笔记 |
| #learning-notes | 1 | 填充示例笔记 |
| #documentation | 1 | 填充示例笔记 |
| #productivity | 1 | 开发环境配置 |

---

## 📊 统计

- **总任务数**: 3
- **进行中**: 1
- **计划中**: 2
- **本周完成**: 5
- **平均完成时间**: N/A (刚开始统计)

---

## 💡 AI 使用指南

### 如何让 AI 更新此文件

当你完成任务或添加新任务到 DAILY_LOG.md 后，简单说：

```
"帮我更新 TODO.md"
```

AI 会：
1. 解析 DAILY_LOG.md 的最新内容
2. 识别新任务、更新状态
3. 重组任务优先级
4. 生成标签索引和统计
5. 提取关键经验到"待归档"

### 查询任务

```
"我有哪些 #cpp 相关的任务？"
"DFT1 项目还有什么要做的？"
"这周完成了什么？"
```

AI 会直接从此文件和 DAILY_LOG 中检索回答。

---

**下次更新时机**：
- 每天结束时（追加 DAILY_LOG 后）
- 每周日（周总结）
- 完成重要任务时
