# 🔬 DFT1 Sequence Reconstruction - Project Knowledge Hub

这里记录 DFT1_generic_orbit 项目的所有技术决策、优化探索、算法细节和调试经验。

## 📑 快速索引

| 文档 | 描述 | 状态 |
|------|------|------|
| [COMLPS Pipeline](comlps_pipeline.md) | COMLPS Pipeline 文档 | 🟢 已完成 |
| [实现细节](implementation.md) | C++ 代码实现、架构、关键算法 | 📝 编写中 |
| [性能优化](optimization.md) | 并行化、缓存优化、性能对比 | 📝 编写中 |
| [DFTN_seq 迁移](dftn_seq_cpp.md) | Python → C++ 版本开发日志 | 🟢 进行中 |
| [调试记录](debugging.md) | 遇到的问题、调试技巧、解决方案 | 📝 编写中 |
| [性能基准](benchmarks.md) | 各模块的性能数据和对比 | 📝 编写中 |
| [算法探讨](algorithms.md) | DFT 计算、序列还原、组合枚举原理 | 📝 编写中 |

## 🎯 项目概览

**项目名**: DFT1 Sequence Reconstruction Pipeline  
**主仓库**: [DFT1_generic_orbit](https://github.com/用户名/DFT1_generic_orbit)  
**关键技术**: C++、FFTW3、Python、Shell 脚本  
**核心功能**:
1. PSD 多组合生成 (parseval.py)
2. 精确 DFT 过滤 (DFTN_seq.py → C++)
3. DFT1 序列还原 (DFT1_stream_pipeline.sh)
4. 序列重建和 PSD 计算 (reconstruct_sequences_pipeline.py)

## 💡 关键学习点

### #dft1 标签笔记

在学习笔记中搜索 `#dft1` 找到相关通用技巧：

```bash
grep -r "#dft1" ~/learning-notes --include="*.md"
```

关键笔记：
- [C++ FFT 计算与 PSD](../../../cpp/fft_psd_computing.md#dft1)
- [Python 列表推导式和生成器](../../../python/advanced_iteration.md#dft1)
- [并行化策略](../../../cpp/parallelization.md#dft1)
- [性能监控工具](../../../system/profiling_tools.md#dft1)

## ✍️ 写作参考

- 结果章节模板 → [../../writing/result_section_template.md](../../writing/result_section_template.md)
- 说服力句式工具箱 → [../../writing/academic_persuasion_toolkit.md](../../writing/academic_persuasion_toolkit.md)

## 🔄 工作流程

### 1. 发现新技巧
在项目开发中发现一个有用的技巧（如 FFTW 优化）
↓
在对应的通用笔记中详细记录（`cpp/fftw_optimization.md`）
↓
在本文件中引用该笔记

### 2. 遇到性能问题
1. 在 `optimization.md` 记录问题现象
2. 查阅 `cpp/performance.md` 了解优化策略
3. 实施优化，在 `benchmarks.md` 记录性能数据
4. 将方案总结到通用笔记

### 3. 实现新功能
1. 在 `implementation.md` 记录设计
2. 参考通用笔记（C++、算法等）
3. 完成实现后更新文档
4. 评估性能，添加到 `benchmarks.md`

## 📊 项目时间线

- **2026-01-14**: 项目结构标准化，统一项目管理结构（创建 todo.md, plan.md, notes.md, logs/）
- **2026-01-11**: 初始化项目知识库，开始 DFTN_seq C++ 迁移

## 🏆 已完成的优化

- **2026-01-14**: 项目结构标准化，建立统一的项目管理流程
- **COMLPS Pipeline**: 完整的 COMLPS Pipeline 实现和文档
- **六项优化经验**: 已归档，待整理到学习笔记

## 🚧 当前任务

### 进行中
- [ ] 完成 DFTN_seq.cpp 实现
- [ ] 性能基准测试（Python vs C++）
- [ ] 编写 C++ 版本文档

### 计划中
- [ ] 添加 OpenMP 并行化
- [ ] 内存优化
- [ ] 流水线性能调优

## 🔗 与主项目的联系

本文件夹中的所有笔记都应在相应的位置链接回主项目：

**在 DFT1_generic_orbit/README.md 中添加**:
```markdown
## 相关学习笔记

查看详细的技术笔记和优化日志：
- [DFT1 项目知识库](https://github.com/用户名/learning-notes/tree/main/projects/DFT1_generic_orbit)
- [C++ 性能优化技巧](https://github.com/用户名/learning-notes/blob/main/cpp/performance.md)
- [FFT & PSD 计算](https://github.com/用户名/learning-notes/blob/main/cpp/numerical_computing.md)
- [并行编程实战](https://github.com/用户名/learning-notes/blob/main/cpp/parallel_programming.md)
```

## 📝 笔记维护

### 添加新笔记
```bash
cd ~/learning-notes/projects/DFT1_generic_orbit

# 创建新笔记
echo "# 新主题" > feature_exploration.md

# 编辑并提交
git add .
git commit -m "DFT1: 添加 feature 探索日志"
git push
```

### 更新项目进度
```bash
# 每周更新 INDEX.md
# - 更新进度
# - 添加新发现
# - 整理待办事项

git add .
git commit -m "DFT1: 周进度更新"
git push
```

## 💻 快速命令

### 查看 DFT1 相关的所有笔记
```bash
grep -r "DFT1\|#dft1" ~/learning-notes --include="*.md"
```

### 编辑 DFT1 项目笔记
```bash
code ~/learning-notes/projects/DFT1_generic_orbit
```

### 从项目仓库跳到学习笔记
```bash
# 在 ~/.zshrc 中添加
alias notes-dft1='cd ~/learning-notes/projects/DFT1_generic_orbit && code .'
# 使用
notes-dft1
```

## 🎓 知识复用

当开始新项目时，可以：
1. 查看本 DFT1 项目笔记的结构
2. 在 `projects/` 中创建新项目文件夹
3. 参考已有的通用笔记（C++、算法、系统）
4. 加速新项目的开发

例如: 新项目需要 FFT?
1. 查看 DFT1 的实现细节
2. 参考 `cpp/numerical_computing.md`
3. 快速复用成熟方案

---

**更新频率**: 每周一次  
**最后更新**: 2026-01-15  
**相关仓库**: [DFT1_generic_orbit](https://github.com/用户名/DFT1_generic_orbit)