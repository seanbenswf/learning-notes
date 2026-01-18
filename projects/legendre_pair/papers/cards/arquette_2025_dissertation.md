# 文献卡片：LEVERAGING GALOIS THEORY AND COMPUTATIONAL RESULTS IN THE SEARCH FOR LEGENDRE PAIRS
## 1. 基本信息
*   **标题**: LEVERAGING GALOIS THEORY AND COMPUTATIONAL RESULTS IN THE SEARCH FOR LEGENDRE PAIRS
*   **作者**: David M. Arquette, Major, USAF
*   **机构**: Air Force Institute of Technology, Graduate School of Engineering and Management, Air University, Air Education and Training Command, Wright-Patterson Air Force Base, Ohio
*   **发表信息**: Dissertation, 2023年9月14日. 文档编号: AFIT-ENC-DS-23-S-001

## 2. 研究对象
*   **主要研究对象**: Legendre Pairs (LPs) 的存在性问题及其构造方法。
*   **相关研究对象**: Hadamard 矩阵。

## 3. 核心概念
*   **Legendre Pair (LP)**: 一对满足特定周期自相关函数条件的序列，可用于构造 Hadamard 矩阵。
*   **Hadamard 矩阵**: 元素为 $\pm 1$ 的方阵 $H$，满足 $HH^T = nI_n$。Hadamard 猜想是关于其存在性的未解问题。
*   **Galois 理论**: 用于深入理解 LPs 的功率谱密度 (PSD) 特性。
*   **离散傅里叶变换 (DFT)**: 将序列从时域转换到频域的数学工具。
*   **功率谱密度 (PSD)**: DFT 的模平方，与周期自相关函数 (PAF) 相关。
*   **周期自相关函数 (PAF)**: 衡量序列与其循环移位相似性的函数。
*   **序列压缩 (Compression)**: 将长序列转换为短序列，用于优化搜索算法。
*   **高斯和构造 (Gauss Sum Construction)**: 一种构造 $(0,1)$-LPs 的理论方法，尤其适用于素数长度。
*   **数论概念**: Legendre 符号，Euler's totient function。

## 4. 主要方法
*   **理论分析**: 利用 Galois 理论深入分析 LPs 的功率谱密度 (PSDs)。
*   **计算搜索与测试**:
    *   **DFT 实数测试 (DFT Real Test)**: 检查 DFT 是否为实数，以识别 LPs 中的特定模式。
    *   **PSD 整数约束与测试 (PSD Integer Constraint/Test)**: 探究 PSD 项为整数的情况及其约束条件，特别关注素数幂长度。
    *   **PSD 轨道测试 (PSD Orbit Test)**: 利用群作用分析 PSD 的轨道。
    *   **DFT/PSD Galois 测试 (DFT/PSD Galois Test)**: 结合 Galois 理论分析 DFT 和 PSD 的性质。
    *   **序列压缩 (Compression)**: 采用压缩技术提高搜索效率，并开发新的定理和猜想。
*   **新理论与猜想开发**: 针对 LP 压缩特性提出了新的定理和猜想。
*   **标准化**: 提出记录和报告 LPs 的新标准。

## 5. 主要结果
*   通过利用 Galois 理论，对 Legendre Pair 的功率谱密度 (PSDs) 获得了更深入的理解。
*   开发了一个关于 LP 压缩的新定理和一项新猜想（Conjecture 3.9.2，有望发现新的无限族 LPs）。
*   提出了记录和报告 LPs 的新标准，以利于未来的研究工作。
*   **DFT Real Test 结果**: 验证了 Theorem 2.4.1 (对于 $p \equiv 1 \pmod 4$ 的素数长度存在实数值 DFT 的 LPs)，并观察到在某些情况下，当有两个序列满足测试时，它们来自同一个 LP。
*   **PSD Integer Constraint 分析**: 发现当 LP 长度为素数幂时，如果 PSD 项为整数，则该约束条件可以显著限制 PSD 值的可能性。
*   **Hadamard 猜想进展**: 尽管未能证明新的无限族 LPs，但研究方向和提出的猜想为未来的突破提供了基础。
*   **已解决 LP 长度**: 总结了近期通过不同方法解决的 LP 长度 (例如 57, 77, 85, 87, 91, 93, 123, 117, 129, 133, 147)。
*   **未解决 LP 长度**: 截至论文发表，仍有 115, 145, 159, 161, 169, 175, 177, 185, 187, 195 等长度的 LP 存在性问题未解决。

## 6. 应用领域
*   **组合设计 (Combinatorial Designs)**: LPs 和 Hadamard 矩阵在组合设计中有广泛应用。
*   **密码学 (Cryptology)**: 在安全通信和数据加密中可能发挥作用。
*   **信号处理 (Signal Processing)**: 改进算法的效率和精度。
*   **图像处理 (Image Processing)**: 在图像处理算法中具有潜在应用。

## 7. 关键文献引用
*   [6]: 关于 LPs 存在性研究的开创性论文。
*   [13], [8], [2], [3], [7]: 近年来解决特定 LP 长度问题的研究。
*   [11] (Sylvester): Hadamard 矩阵的构造方法。
*   [10] (Paley): Hadamard 矩阵的存在性证明。
*   [9]: 关于 cyclotomic fields 和整数的定理。

## 8. 标签
`Legendre Pairs`, `Hadamard Matrices`, `Galois Theory`, `离散傅里叶变换 (DFT)`, `功率谱密度 (PSD)`, `组合设计`, `密码学`, `信号处理`, `博士论文`, `计算数学`, `序列压缩`
