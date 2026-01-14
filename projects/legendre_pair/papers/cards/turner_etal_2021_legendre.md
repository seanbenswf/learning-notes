# 文献卡片：Legendre pair of length 77 using complementary binary matrices with fixed marginals

## 1. 基本信息
*   **标题**：Legendre pair of length 77 using complementary binary matrices with fixed marginals
*   **作者**：Jonathan S. Turner, Ilias S. Kotsireas, Dursun A. Bulutoglu, Andrew J. Geyer
*   **机构**：Air Force Institute of Technology, Wilfrid Laurier University
*   **发表信息**：Designs, Codes and Cryptography, 2021

## 2. 研究对象
本文研究了基于互补二进制矩阵的Legendre对的构造方法，特别是针对长度为77和55的Legendre对。通过使用固定行和列和的二进制矩阵，提出了一个新的搜索方法，用于生成复合长度的Legendre对。该方法首次成功构造了长度为77的Legendre对，并首次全面生成了长度为55的Legendre对。

## 3. 核心概念
*   **Legendre对**：长度为`的二进制向量对(u, v)，满足特定的互相关条件，且密度为(`+1)/2。
*   **固定边际**：二进制矩阵的行和列的和是固定的，这种结构在组合设计中具有重要意义。
*   **互补序列**：两个向量u和v满足特定的互相关关系，使得它们的自相关函数在非零位上为常数。
*   **离散傅里叶变换（DFT）**：用于分析向量的频谱特性，特别是在Legendre对的构造中。
*   **功率谱密度（PSD）**：描述向量的频域特性，用于验证互补序列的性质。

## 4. 主要方法
1.  **固定边际压缩**：将长向量压缩为较短的向量，保持行和列的和不变，从而减少搜索空间。
2.  **同时解压缩**：在多个因子下同时进行解压缩，以生成满足约束条件的互补序列。

## 5. 主要结果
*   **结果1**：首次构造了长度为77的Legendre对，证明了其存在性。
*   **结果2**：首次全面生成了长度为55的Legendre对，共识别出17个不等价的5压缩对和2051个不等价的11压缩对。

## 6. 应用领域
*   **密码学**：Legendre对可用于构建安全的密码系统。
*   **信号处理**：互补序列在通信和雷达系统中具有重要应用。

## 7. 关键文献引用
*   [1] K.T. Arasu, D.Z Jungnickel, and A. Pott: The Mann test for divisible difference sets.
*   [2] N.A. Balonin and D. Djoković: Three new lengths for cyclic Legendre pairs.
*   [3] R.A. Brualdi: Matrices of zeros and ones with fixed row and column sum vectors.
*   [4] M. Chiarandini, I.S. Kotsireas, C. Koukouvinos, and L. Paquete: Heuristic algorithms for Hadamard matrices with two circulant cores.
*   [5] D. Doković and I.S. Kotsireas: Compression of periodic complementary sequences and applications.

## 8. 标签
legendre pair, fixed marginal, complementary binary matrix, discrete fourier transform, power spectral density