# 📅 每日待办日志

**使用方法**：每天在此文件末尾追加你的待办事项，AI 会定期帮你整理到 TODO.md

## 格式示例

```markdown
## 2026-01-11

### 完成
- [x] 创建 learning-notes GitHub 仓库
- [x] 添加 DFT1 项目交叉链接

### 进行中
- [ ] DFTN_seq C++ 版本开发
  - [x] 完成基础框架
  - [ ] 性能测试

### 计划
- [ ] 学习 FFTW3 高级优化
- [ ] 编写 DFT1 性能优化笔记

### 想法/备注
- 考虑用 OpenMP 并行化 DFTN_seq
- 需要对比 Python vs C++ 性能数据
```

---

## 日志开始

## 2026-01-11

### 完成
- [x] 初始化 learning-notes 本地仓库
- [x] 创建 GitHub 仓库 (https://github.com/seanbenswf/learning-notes)
- [x] 编写 README.md 和 QUICK_REFERENCE.md
- [x] 创建项目目录结构 (7 大类 + DFT1 项目)
- [x] 在 DFT1_generic_orbit README 中添加学习笔记链接

### 进行中
- [ ] DFTN_seq.cpp C++ 迁移
  - [x] 完成代码编写（450 行）
  - [x] 修复 std::move 警告
  - [ ] 编译测试
  - [ ] 性能基准测试（vs Python）
  - [ ] 集成到 pipeline

### 计划
- [ ] 填充各类别的示例笔记
  - [ ] cpp/performance.md - C++ 性能优化
  - [ ] cpp/numerical_computing.md - FFT & FFTW
  - [ ] shell/git_workflow.md - Git 工作流
  - [ ] projects/DFT1_generic_orbit/optimization.md
- [ ] 设置 shell alias (notes-dft1, notes-cpp, etc.)
- [ ] 配置 VS Code 工作区联动

### 想法/备注
- 考虑每周日总结一次，整理本周学到的技术点
- DFTN_seq C++ 版本预计有 20-50x 加速，值得投入
- 后续可以考虑给 learning-notes 配置 GitHub Pages

---

**💡 提示**：
- 每天只需在上方追加新日期的待办
- AI 会定期从这里提取任务，更新到 TODO.md
- 用 `#标签` 标记重要主题，方便后续检索
