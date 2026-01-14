# 文献卡片：Legendre pairs of lengths ℓ≡0(mod 3)

## 1. 基本信息
*   **标题**：Legendre pairs of lengths ℓ≡0(mod 3)
*   **作者**：Ilias Kotsireas, Christoph Koutschan
*   **机构**：未在摘要及引言片段中明确说明。
*   **发表信息**：
    *   Journal of Combinatorial Designs, 29:870–887.
    *   DOI: 10.1002/jcd.21806
    *   arXiv:2101.03116v3 [math.CO], 16 Oct 2021 (preprint)
    *   日期：October 19, 2021

## 2. 研究对象
本文主要研究长度 ℓ 为 3 的倍数（即 ℓ≡0(mod 3)）的 Legendre 对。Legendre 对定义为两个长度为 ℓ 的 {−1,+1}-序列 A 和 B，满足 `PAF(A,s) + PAF(B,s) = -2` 对于所有 `s=1,...,ℓ-1/2`。研究重点是确定这些特殊长度下 Legendre 对的存在性，并明确计算其离散傅里叶变换（DFT）的 (ℓ/3)-rd 值频谱。

## 3. 核心概念
*   **Legendre 对 (Legendre Pairs)**：由两个 {−1,+1}-序列 (A, B) 组成，其周期自相关函数 (PAF) 满足特定条件。
*   **周期自相关函数 (Periodic Autocorrelation Function, PAF)**：序列与其循环移位之间相似性的度量。
*   **离散傅里叶变换 (Discrete Fourier Transform, DFT)**：将序列从时域转换到频域。
*   **功率谱密度 (Power Spectral Density, PSD)**：DFT 值的模平方，用于评估序列的频谱特性。
*   **PSD 准则 (PSD Criterion)**：一种用于搜索 Legendre 对的过滤机制，基于 `PSD(A,s) + PSD(B,s) = 2ℓ+2` 的性质。
*   **乘子 (Multiplier)**：群 `Z*ℓ` 中的元素，用于约束序列结构，加速搜索过程（union-of-orbits 方法）。
*   **常数 PAF 序列 (Constant-PAF sequences)**：所有 PAF 值都相等的序列。
*   **Hadamard 矩阵 (Hadamard matrix)**：Legendre 对可用于构造 Hadamard 矩阵。

## 4. 主要方法
*   **理论推导**：证明了一个命题，连接了常数 PAF 序列与对应的 Legendre 对的整数 PSD 值。
*   **数论论证**：基于数论论证提出了两种新算法。
*   **算法 1：PSD 值频谱确定 (Determination of the spectrum S)**：
    *   针对 ℓ≡0(mod 3) 的 Legendre 对，确定 (ℓ/3)-rd PSD 值 `[PSD(A,m), PSD(B,m)]` 的完整谱。
    *   利用 `PSD(A,m) ≡ 4 (mod 12)` 和 `PSD(B,m) ≡ 4 (mod 12)` 等性质大幅限制候选对。
    *   通过求解涉及 `A_i` 和 `B_i` 的三平方和丢番图方程，并结合线性约束 `A1+A2+A3=1` 和 `B1+B2+B3=1` 来筛选可能的 `(A1,A2,A3)` 和 `(B1,B2,B3)` 组。
*   **算法 2：兼容 H 轨道的 PSD 值确定 (Determination of PSD values hat{A}m compatible with the H orbits)**：
    *   通过利用乘子群 H 及其轨道结构，进一步限制 `PSD(A,m)` 的可能值，以优化搜索空间。
*   **计算方法**：
    *   使用 C 语言实现系统性搜索，相比 Maple 和 Mathematica 速度显著提升。
    *   结合精确算术的早期过滤（基于 `ℓ/3`-rd PSD 值）和浮点算术的完整 PSD 测试。
    *   利用 PSD 值的哈希（modulo 16）和并行化处理（split search space）来高效管理计算资源和存储。

## 5. 主要结果
*   **Legendre 对存在性证明**：
    *   首次证明了开放长度 117, 129, 133 和 147 的 Legendre 对的存在性，通过找到具有至少 3 阶乘子群的 Legendre 对。
*   **未解问题范围缩小**：
    *   将小于 200 的整数中 Legendre 对存在性仍未解���的数量从 19 个减少到 12 个。这些未解决的长度包括：85, 87, 115, 145, 159, 161, 169, 175, 177, 185, 187, 195。
*   **具体计算结果**：
    *   对于 ℓ=117，使用乘子群 H1={1,16,22} 进行了详尽搜索，找到了 192 对（Case I）和 768 对（Case II）Legendre 对。其中，Algorithm 2 排除了 `[112,124]` 这种 PSD 组合。
    *   对于 ℓ=117，使用乘子群 H4={1,61,94} 找到了 240 对（块大小 59）和 960 对（块大小 58）Legendre 对。
    *   对于 ℓ=117，使用乘子群 H3={1,55,100} 未找到 Legendre 对。
    *   对于 ℓ=129，确定了 5 组可能的 `[PSD(A,43), PSD(B,43)]` 谱值。
    *   首次给出了长度 ℓ=133（非 3 的倍数）的 Legendre 对实例，暗示了方法的通用性。

## 6. 应用领域
*   **组合设计 (Combinatorial Design)**：特别是 Hadamard 矩阵的构造。
*   **数论 (Number Theory)**：涉及丢番图方程和模运算。
*   **计算数学 (Computational Mathematics)**：优化搜索算法和利用并行计算解决组合问题。
*   **序列设计 (Sequence Design)**：在信号处理、编码理论和密码学中寻找具有特定自相关特性的序列。

## 7. 关键文献引用
*   [2]：关于 Legendre 对的压缩、m-压缩下 PSD 的不变性及 PSD 在轨道上的常数性。
*   [3]：Legendre 对研究的基础文献，引入了 PSD 准则，并用于 Hadamard 矩阵的构造。
*   [4]：证明了 Lemma 1。
*   [5]：关于 k-元素子集排名和解排名算法。
*   [7]：关于 Jacobi-Trudi 恒等式。
*   [9]：关于乘子的详细信息。
*   [10]：关于压缩 Legendre 对中常数 PAF 序列的实验观察。

## 8. 标签
Legendre Pairs, Discrete Fourier Transform, Power Spectral Density, Hadamard Matrices, Combinatorial Design, Computational Number Theory, Sequence Design, Autocorrelation, Multipliers, Diophantine Equations, Spectrum Determination, Existence Proof.
