# 文献卡片：Quaternary Legendre Pairs

## 1. 基本信息
*   **标题**：Quaternary Legendre Pairs
*   **作者**：Ilias S. Kotsireas, Arne Winterhof
*   **机构**：CARGO Lab, Wilfrid Laurier University, Canada; RICAM, Austrian Academy of Sciences, Austria
*   **发表信息**：arXiv:2212.10953v1 [math.CO], 2022年12月21日

## 2. 研究对象
本文引入了长度为ℓ的四元Legendre对。与二进制Legendre对不同，四元Legendre对可以在偶数ℓ的情况下存在。研究首先展示了它们在构造阶为2ℓ+2的四元Hadamard矩阵中的应用，从而构造出阶为4ℓ+4的二进制Hadamard矩阵。然后，对于素数p > 2，提出了一个长度为p的序列对的构造方法，从中可以推导出长度为ℓ=2p的四元Legendre对，其中p=3,5,7,13,19,31,41。此外，还给出了所有剩余偶数ℓ≤24的Legendre对构造。

## 3. 核心概念
*   **四元Legendre对**：由两个四元序列组成的对，满足特定的自相关函数条件。
*   **四元Hadamard矩阵**：元素为{-1, 1, -i, i}的n×n矩阵，满足HH^T = nI_n。
*   **离散傅里叶变换（DFT）**：用于分析序列的频域特性。
*   **功率谱密度（PSD）**：描述信号在频域上的能量分布。
*   **压缩与解压缩**：通过特定方法将长序列压缩为短序列，并进行逆过程。

## 4. 主要方法
1.  **构造四元Hadamard矩阵**：利用四元Legendre对构造四元Hadamard矩阵。
2.  **压缩与解压缩技术**：通过特定的压缩方法生成四元Legendre对。
3.  **离散傅里叶变换和功率谱密度分析**：用于验证构造的四元Legendre对是否满足条件。
4.  **搜索空间优化**：通过修改的PSD准则减少搜索空间。

## 5. 主要结果
*   **结果1**：对于素数p > 2，构造了一个长度为p的“种子”序列对，从中可以得到长度为ℓ=2p的四元Legendre对，其中p=3,5,7,13,19,31,41。
*   **结果2**：对于所有剩余偶数ℓ≤24，给出了Legendre对的构造方法，验证了这些对的存在性。

## 6. 应用领域
*   **密码学**：用于设计具有优良相关性的序列。
*   **通信系统**：用于提高信号传输的效率和安全性。

## 7. 关键文献引用
*   **[1] Arasu, K. T.; Bulutoglu, D. A.; Hollon, J. R.**：Legendre G-array pairs and the theoretical unification of several G-array families.
*   **[10] Fletcher, R. J.; Gysin, M.; Seberry, J.**：Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices.
*   **[18] Seberry, J.**：Orthogonal designs. Hadamard matrices, quadratic forms and algebras.

## 8. 标签
quaternary legendre pairs, discrete fourier transform, compression, autocorrelation, quaternary hadamard matrices