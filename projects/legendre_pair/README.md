# Legendre Pair 研究项目

> 数学研究：Legendre对的搜索与构造问题

最后更新：2026-01-15

---

## 项目概述

本项目专注于Legendre pair（Legendre对）的研究，这是组合数学和编码理论中的重要问题，与Hadamard矩阵的构造密切相关。

### 什么是Legendre Pair？

Legendre对是一对序列，满足特定的自相关和互相关性质：
- **二元Legendre对**：序列元素来自 {+1, -1}，仅对奇数长度存在
- **四元Legendre对**：序列元素来自 {1, i, -1, -i}，可能对所有偶数长度存在

---

## 项目结构

```
legendre_pair/
├── README.md           # 项目主索引（本文件）
├── todo.md             # 任务管理
├── plan.md             # 研究计划和方向
├── notes.md            # 研究笔记和技术发现
├── notes/              # 详细研究笔记
│   ├── ComMat_DFT_discussion/    # Compression Matrix 与 DFT 索引映射理论
│   │   ├── ComMat_DFT_discussion.md
│   │   ├── ComMat_DFT_discussion.tex
│   │   └── ComMat_DFT_discussion.pdf
│   └── turner_2021_theorem3.4/   # Turner et al. (2021) Theorem 3.4 深度分析
│       ├── turner_2021_theorem3.4_correct.md
│       ├── turner_2021_theorem3.4_correct.tex
│       └── turner_2021_theorem3.4_correct.pdf
├── logs/               # 每日研究日志
│   ├── 2026-01-13.md
│   ├── 2026-01-14.md
│   └── 2026-01-15.md
├── papers/             # 相关论文
│   ├── README.md       # 论文索引与详细研究现状 ⭐
│   ├── cards/          # 文献卡片（AI生成的结构化摘要）
│   ├── notes/          # 论文笔记
│   │   └── turner_2021_theorem3.4_correct.md
│   ├── articles/      # PDF论文文件
│   ├── books/          # 参考书籍
│   └── slides/         # 会议幻灯片
├── code/               # 搜索算法实现（待建）
├── data/               # 计算结果和数据（待建）
└── Lps.Orbits.project.summary.md  # LPS Orbit Search 项目总结（新组件化搜索工具）
```

---

## 研究现状（2024-2025）

### 四元Legendre对（QLP）
- ✅ **已解决：** 所有长度 ℓ ≤ 40（除 ℓ = 42）
- 🔍 **最小未解决：** ℓ = 42
- 💡 **猜想：** 所有偶数长度都存在QLP

### 二元Legendre对（LP）
- 🔍 **最小未解决：** ℓ = 115（经典难题）
- ✅ **最新发现：** ℓ = 117, 129, 147
- 🎯 **目标：** 与Hadamard猜想相关

---

## 关键论文

### 最新突破（2024）

1. **Jedwab & Pender (2024)**
   - 首次给出偶数长度QLP的通用构造
   - 两种构造方法：扩展二次特征、Gray映射
   - 📄 [论文详情](papers/README.md#1-two-constructions-of-quaternary-legendre-pairs-of-even-length)

2. **Kotsireas, Koutschan & Winterhof (2024)**
   - 解决 ℓ = 28（之前最小未知情况）
   - 关键算法：索引分离 + 增强PSD测试
   - 📄 [论文详情](papers/README.md#2-quaternary-legendre-pairs-ii)

---

## 研究方法

### 算法技术

#### 1. LPS Orbit Search（新组件化工具）
- **项目总结：** 📄 [Lps.Orbits.project.summary.md](./Lps.Orbits.project.summary.md)
- **核心功能：** 
  - Step0：结构分析（计算compress/comp_out/classes）
  - Step1：枚举 + PSD上界过滤 + pair check + charm去重
  - Step2：解压缩/orbit枚举（codegen版）
- **特性：**
  - 配置驱动、可复用、可调试的组件
  - 支持一键运行和分步调试
  - 支持并行化处理
  - 完备化扩张（避免等价类遗漏）
- **使用示例：**
  ```bash
  # 一键运行
  python3 Lps.Orbit.Search/scripts/orbit-search run \
    --spec Lps.Orbit.Search/spec/ell55.json \
    --out-dir Lps.Orbit.Search/out/ell55 \
    --keep-intermediate
  ```

#### 2. Compression Matrix 方法
- **原理：** 将一维序列重排为二维矩阵，利用 2D DFT 进行搜索
- **核心发现：** ComMat-CRT 对偶关系
  - 空间域使用 ComMat 映射排列元素
  - 频域使用 CRT 映射对应索引
- **优势：** 相位因子自然分解，计算效率提升
- **详细理论：** 📄 [notes/ComMat_DFT_discussion/ComMat_DFT_discussion.md](notes/ComMat_DFT_discussion/ComMat_DFT_discussion.md)

#### 2. 索引分离搜索（Index Separation）
- **原理：** 分离偶数/奇数索引的子序列
- **优势：** 大幅降低搜索空间复杂度
- **来源：** Kotsireas et al. 2024

#### 3. 增强PSD测试
- **原理：** 利用分圆域的Galois理论
- **功能：** 过滤无效候选对
- **效果：** 提前剪枝，加速搜索

#### 4. 分布式计算
- **目标：** ℓ = 115（二元）和 ℓ = 42（四元）
- **网络：** Distributive等分布式项目

---

## 应用领域

1. **Hadamard矩阵**
   - Goethals-Seidel阵列构造
   - 与Hadamard猜想相关

2. **编码理论**
   - 纠错码设计
   - 通信系统优化

3. **信号处理**
   - 理想自相关序列
   - 雷达和声纳系统

4. **密码学**
   - 布尔函数设计
   - 密码原语构造

---

## 下一步计划

### 短期目标
- [ ] 实现索引分离搜索算法
- [ ] 测试 ℓ = 42 的四元情况
- [ ] 优化现有搜索代码

### 中期目标
- [ ] 针对 ℓ = 115 的二元情况
- [ ] 参与分布式计算项目
- [ ] 发表研究成果

### 长期目标
- [ ] 探索新的构造方法
- [ ] 推广到更大长度
- [ ] 理论分析与证明

---

## 相关资源

### 学术资源
- [arXiv 数论分类](https://arxiv.org/list/math.NT/recent)
- [组合数学会议论文集](https://www.combinatorics.org/)

### 工具和代码
- SageMath - 数学计算
- PARI/GP - 数论计算
- 分布式计算平台

### 社区
- MathOverflow - 数学问答
- Combinatorics邮件列表

---

## 联系方式

如有问题或合作意向，欢迎联系。

---

**注：** 本项目使用AI辅助（Claude Code + Gemini MCP）进行文献检索和算法开发。