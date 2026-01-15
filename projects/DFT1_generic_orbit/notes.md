# DFT1 Generic Orbit 技术笔记

> 技术发现、算法细节和问题记录

**最后更新**: 2026-01-15

---

## 核心概念

### DFT1 序列重构

**定义**: DFT1 是一种基于离散傅里叶变换的序列重构方法

**核心思想**:
- 利用 DFT 的频率域特性
- 通过泛型轨道理论指导搜索
- 结合压缩矩阵优化

### 泛型轨道（Generic Orbit）

**定义**: 在 DFT 变换下保持不变的序列集合

**特性**:
- 对称性和不变性
- 搜索空间的有效划分
- 算法优化的理论基础

---

## COMLPS Pipeline

### 流程概述

**核心步骤**:
1. 数据输入和验证
2. DFT 变换
3. 泛型轨道识别
4. 序列重构
5. 结果输出和验证

**技术要点**:
- 自动化数据处理
- 错误检测和恢复
- 性能监控

### 关键优化

**六项核心优化** (2026-01-12完成):

1. **Pipeline: DFTN步骤由Python切换为C++可执行文件**
   - 文件: `DFTN_new.sh`
   - 改动: 新增`src/DFTN_seq`检查和自动编译，替换Python调用
   - 参数: `--comlps-file/--data-dir/--input-file/--output-file/--psd-cutoff/--psd-transform`
   - 验证: Python与C++版本输出条数一致，集合完全一致（行顺序可能不同）

2. **DFT1: FFTW计划与缓冲复用（稳定提速）**
   - 文件: `src/DFT1.cpp`
   - 改动: 新增按长度n缓存的`FFTWCache`，复用fftw_complex in/out和fftw_plan
   - 优化: PSD计算改为`compute_psd_inplace()`，直接写入out_psd并在同一遍循环返回max_psd
   - 效果: 减少高频路径中的malloc/plan/destroy/free与多次扫描

3. **DFT1: 减少叶子节点与递归中的临时对象与分支**
   - 文件: `src/DFT1.cpp`
   - 改动: 预计算`comseq`的访问模式`ComseqIndexPattern`，避免叶子节点反复if/else分类
   - 优化: 复用`dft1_values_buf`、`psd_buf`、`current_perms`，避免重复分配
   - 效果: 显著减少临时对象创建和内存分配

4. **DFT1: DFT映射结构由字符串查表改为按类下标直访（稳定提速）**
   - 文件: `src/DFT1.cpp`
   - 改动: `dft_map`由`map<string, vector<complex<double>>>`改为`array<vector<complex<double>>, 6>`
   - 优化: 叶子节点直接访问`dft_map[cls_idx][idx]`
   - 效果: 去掉字符串key+红黑树查找开销

5. **DFT1: 输入行索引解析加速（稳定提速）**
   - 文件: `src/DFT1.cpp`
   - 改动: `read_indices()`从find/substr/stringstream/stoi改为指针扫描解析
   - 优化: 降低临时字符串与iostream解析开销
   - 效果: 提升输入解析性能

6. **DFT1: unique permutations改为流式生成（降低内存与常数开销）**
   - 文件: `src/DFT1.cpp`
   - 改动: 移除"先生成全量unique permutations再做6层笛卡尔积"的实现
   - 优化: 为每个类构建多重集数据`PermData`，在递归中流式DFS生成排列
   - 效果: 不再构建巨大的`vector<vector<vector<int>>>`，显著减少内存峰值与分配次数

**备注**: 以上优化均为"结果不变"的实现层面提速（不涉及改算法为直接DFT等分支策略）。

详细文档 → [OPTIMIZATION_REPORT.md](./OPTIMIZATION_REPORT.md)

---

## 性能分析

### 时间复杂度

**初始实现**: O(n²)
**优化后**: O(n log n)
**并行化**: 理论加速比 p（处理器数）

### 空间复杂度

**内存使用**: 取决于序列长度和数据结构
**优化方向**: 减少临时存储，优化数据布局

---

## 问题记录

### 已解决的问题

**问题1**: [待补充]
- 描述
- 解决方案
- 经验教训

### 待解决的问题

**问题1**: [待补充]
- 描述
- 初步想法
- 跟踪状态

---

## 参考资源

### 文献

- [待补充] DFT1 相关论文
- [待补充] 泛型轨道理论文献
- [待补充] 性能优化技术

### 工具和库

- NumPy - 数值计算
- SciPy - 科学计算
- （根据实际情况补充）

---

## 开发记录

### 2026-01-14

- 创建 notes.md
- 规划技术笔记结构
- 待补充详细内容

### 历史记录

参见 [logs/](./logs/) 目录

---

**提示**: 本文件持续更新，记录技术细节和发现。