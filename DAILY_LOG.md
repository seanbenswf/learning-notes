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

## 2026-01-12

### 今日计划（按优先级）

#### 🔥 高优先级 - DFTN_seq C++ 迁移 #dft1 #cpp
- [ ] 编译测试并验证正确性
- [ ] 性能基准测试（vs Python，目标 20-50x 加速）
- [ ] 集成到 DFT1 流水线

#### 📚 中优先级 - 研究议题 #dft1 #research
- [ ] 学习 DCC 文章 LP77 定理 3.4 的证明，观察是否可以拓展（易） #lp #theory #dcc
- [ ] 搞清 Compression Matrix 定义的二维 DFT 索引值与原序列 DFT 索引值的具体双射（易） #compression #DFT #mapping
- [ ] 复现 65 长中产生的超大输出案例并再次运行记录：[1,1,1,-1,-1,1,-1,-1,1,1,1,-1,-1], [1,1,1,5,1,-3,-5,1,-1,-1,3,-5,3]（易） #lp #experiment
- [ ] 整理小本子中第 42 页与第 52 页相关内容（易） #documentation

#### ✍️ 中优先级 - 科研写作练习 #writing #practice
- [ ] 每日 90 分钟写作练习（仿写或改写 3 句）

#### 💻 中优先级（可选）- 开发环境优化 #productivity
- [ ] 设置 shell alias (notes-dft1, notes-cpp, notes-edit)
- [ ] 配置 VS Code 多文件夹工作区

### 完成
*(在此记录今天完成的任务)*

### 想法/备注
*(记录临时想法、遇到的问题、学到的东西)*

---

**💡 提示**：
- 每天只需在上方追加新日期的待办
- AI 会定期从这里提取任务，更新到 TODO.md
- 用 `#标签` 标记重要主题，方便后续检索

## 2026-01-12

### 完成
- [x] 创建 Cheap LLM CLI 工具 (cheap-llm-cli.py) #ai-tools #automation
  - [x] 设计基于自定义提示词模板的架构
  - [x] 实现单文件处理和批量处理功能
  - [x] 支持 PDF/TXT/MD 多格式输入
  - [x] 实现 JSON 输出模式（结构化数据提取）
  - [x] 创建 4 个预置模板（卡片提取、文献卡片、翻译、总结）
  - [x] 编写完整文档（README + QUICKSTART）
  - [x] 创建自动化测试脚本
  - [x] 安装依赖并配置环境变量
- [x] 更新学习笔记文档结构 #documentation
  - [x] 在 ai_tools/README.md 中添加 CLI 工具章节
  - [x] 更新 cheap_llm_config.md，添加 CLI 使用说明
  - [x] 更新 QUICK_COMMANDS.md，添加命令行快速参考
  - [x] 更新更新日志
- [x] 整合 TODO.md，合并 DFT 项目进度和写作周报 #task-management

### 想法/备注
- **工具设计理念**：遵循上下文防火墙规则，主程序只负责调度，不读取文件内容
- **双重用途**：
  1. 用户可以直接命令行使用（批量处理、自动化脚本）
  2. Claude 可以调用（在对话中帮用户处理，不消耗上下文）
- **成本优势**：比 Sonnet 便宜 90-95%，适合批量文本处理
- **可扩展性**：自定义提示词模板系统，用户可以创建任意任务模板

### 技术要点
- Python 虚拟环境路径失效问题 → 改用系统 Python + --user 安装
- 环境变量配置：OPENAI_API_KEY 添加到 ~/.zshrc
- 模板系统：`{{TEXT}}` 占位符自动替换文件内容
- 自动模型选择：检测中文字符 → qwen-turbo，纯英文 → gpt-5-nano

### 下一步
- [ ] 实际使用 CLI 工具处理一批文献，验证效果
- [ ] 根据使用反馈优化模板
- [ ] 考虑添加更多预置模板（如：代码注释生成、数据提取等）
