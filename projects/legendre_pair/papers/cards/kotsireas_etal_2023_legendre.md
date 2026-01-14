# 文献卡片：Legendre pairs of lengths ℓ≡0 (mod 5)
## 1. 基本信息
*   **标题**: Legendre pairs of lengths ℓ≡0 (mod 5)
*   **作者**: Ilias S. Kotsireas, Christoph Koutschan, Dursun A. Bulutoglu, David M. Arquette, Jonathan S. Turner, and Kenneth J. Ryan
*   **机构**:
    *   Ilias S. Kotsireas: CARGO Lab, Wilfrid Laurier University, Waterloo, Ontario N2L 3C5, Canada
    *   Christoph Koutschan: Johann Radon Institute for Computational and Applied Mathematics (RICAM), Austrian Academy of Sciences, Linz A-4040, Austria
    *   Dursun A. Bulutoglu (通讯作者): Air Force Institute of Technology, Wright-Patterson Air Force Base, Ohio 45433, USA
    *   David M. Arquette, Jonathan S. Turner: Air Force Institute of Technology, Wright-Patterson Air Force Base, Ohio 45433, USA
    *   Kenneth J. Ryan: West Virginia University, Morgantown, West Virginia 26506, USA
*   **发表信息**:
    *   **期刊**: Special Matrices
    *   **年份**: 2023
    *   **卷**: 11
    *   **文章ID**: 20230105
    *   **DOI**: 10.1515/spma-2023-0105
    *   **接收日期**: May 01, 2023
    *   **接受日期**: September 07, 2023

## 2. 研究对象
本文主要研究**Legendre pairs (LPs)**，特别关注长度 ℓ≡0 (mod 5) 的LPs，并成功找到了长度为 ℓ=85 和 ℓ=87 的LPs实例。

## 3. 核心概念
*   **Legendre pair (LP)**: 由两个 {-1, 1} 或 {-i, i, -1, 1} 行向量 (a, b) 组成的对，满足特定的周期自相关函数 (PAF) 和交叉相关函数条件。
*   **周期自相关函数 (PAF)**: 定义了向量与其循环移位之间的相关性。
*   **功率谱密度 (PSD)**: 离散傅里叶变换 (DFT) 模平方，与PAF通过Wiener-Khinchin定理相关联。
*   **Hadamard matrix**: 一种元素为 ±1 且列正交的方阵，LPs可用于构建Hadamard矩阵。
*   **Multiplier group**: 描述向量固有对称性的群，用于减少搜索空间。
*   **m-压缩 (m-compression)**: 将长向量压缩为短向量，用于加速LP的搜索。
*   **DFT (Discrete Fourier Transform)**: 信号处理中的基本工具，用于分析向量的频率成分。
*   **平衡 (Balance)**: 在LP的PSD值或m-压缩向量之间的一种特定分布模式。

## 4. 主要方法
1.  **利用乘子群 (Multiplier Group)**: 针对长度 ℓ=85 的LPs，通过假设乘子群存在非平凡子群来限制搜索空间。
2.  **研究m-压缩向量的PSD值**: 分析长度 ℓ=m5 的LPs的m-压缩向量的PSD值，特别是使用第五个单位根计算的PSD。
3.  **提出并利用猜想 (Conjecture 1)**: 针对 ℓ≡0 (mod 5) 的LPs，提出了一个关于PSD值平衡分布的猜想，并展示了如何利用该猜想来减少LP的搜索空间和存储需求。
4.  **压缩-解压缩搜索算法**: 采用两步过程：首先计算候选压缩向量，然后解压缩这些向量以寻找LP。
5.  **探索不同类型的平衡**: 应用到复合阶LPs的不同平衡概念，如寻找长度 ℓ=87 的LPs。
6.  **数值和计算验证**: 对长度 ℓ=5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115 的LPs进行了计算验证，以支持猜想。

## 5. 主要结果
1.  **新LP的发现**: 首次找到了长度为 ℓ=85 和 ℓ=87 的Legendre pairs实例，解决了这两个长度案例的长期开放问题。
2.  **减少未解问题数量**: 将200以内整数中LP存在性问题未解决的数量从12个减少到10个。
3.  **提出并验证猜想**: 提出了关于 ℓ≡0 (mod 5) 长度LP的PSD值“平衡”分布的猜想 (Conjecture 1)，并通过计算证据（对 ℓ≤85 且 ℓ≡0 (mod 5) 的所有情况，除了 ℓ=75）支持了该猜想。
4.  **优化搜索策略**: 证明了所提出的猜想和方法能显著减少寻找特定长度LP的搜索空间和存储需求，为解决更大的LP存在性问题提供了新途径。
5.  **理论限制与边界**: 导出了Proposition 1中参数n1, n2, x的理论限制（例如它们必须是偶数，且满足特定模同余）以及上下限，为LPs的存在性提供了更深入的理解。

## 6. 应用领域
*   **组合设计 (Combinatorial Design Theory)**: 特别是Hadamard矩阵的构造。
*   **编码理论 (Coding Theory)**: 用于设计具有良好相关特性的序列和编码。
*   **信号处理 (Signal Processing)**: 涉及周期自相关函数和功率谱密度的分析。
*   **纯数学 (Pure Mathematics)**: 涉及数论 (丢番图方程)、群论和离散数学等领域。

## 7. 关键文献引用
*   **[4] Fletcher, T., et al.** (描述了Legendre pair的PAF定义，LP与PSD的关系，以及LP的分类方法)。
*   **[9] Turner, J. S., et al.** (定义了decimation class，并提供了相关定理)。
*   **[10] Turner, J. S., et al.** (开发了基于压缩的搜索方法，并首次发现了长度为77的LP)。
*   **[5] Kotsireas, I. S., and Koutschan, C.** (使用利用乘子群和PSD值限制的方法，发现了其他长度的LPs)。
*   **[1], [6], [8]**: 提供了关于LP基本定义、Hadamard矩阵、半直积等概念的背景信息。

## 8. 标签
Legendre Pair, Hadamard Matrix, Power Spectral Density, Discrete Fourier Transform, Periodic Autocorrelation Function, Multiplier Group, Vector Compression, Combinatorial Design, Number Theory, Computational Search, 05B10, 05B20, 15B34.
