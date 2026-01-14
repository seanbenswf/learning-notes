# 文献卡片：Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices

## 1. 基本信息
*   **标题:** Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices
*   **作者:** Roderick J. Fletcher, Marc Gysin, Jennifer Seberry
*   **机构:**
    *   Roderick J. Fletcher: 8460 Greystone Ln. Apt. 2F, Columbia, Maryland 21045, USA
    *   Marc Gysin: Bullant Technology, 181 Miller Street, North Sydney, NSW 2060, Australia
    *   Jennifer Seberry: Centre for Computer Security Research, School of Information Technology and Computer Science, The University of Wollongong, Wollongong NSW 2522, Australia
*   **发表信息:** Australasian Journal of Combinatorics 23(2001), pp.75-86. (Received 18/1/2000)

## 2. 研究对象
本文主要研究**广义Legendre对 (Generalised Legendre pairs, GL-pairs)** 和**Hadamard矩阵**，特别是通过离散傅里叶变换（DFT）和功率谱密度（PSD）进行计算搜索和分析它们的存在性与构造方法。研究还涉及序列的周期自相关函数和兼容性。

## 3. 核心概念
*   **Legendre序列 (Legendre Sequences):** 长度为奇素数 `p` 的 -1,0,1 序列 `U`，其中 `Ui = (i|p)`（Legendre或Jacobi符号）。
*   **广义Legendre对 (GL-pairs):** 两个长度相同的 ±1 序列 `U` 和 `V`，若它们的周期自相关函数之和 `Pu(j) + Pv(j) = a` 对 `j ≠ 0` 是常数 `a`，且 `a = -2`，则称其为GL-pair。
*   **Hadamard矩阵 (Hadamard Matrices):** 一个 `n x n` 矩阵 `H`，其元素为 ±1，且所有行和列正交 (`HHT = nIn`)。
*   **周期自相关函数 (Periodic Autocorrelation Function):** 序列 `U` 的 `Pu(j) = ΣUiUi+j mod l`。
*   **兼容序列 (Compatible Sequences):** 两个序列 `U` 和 `V` 若其周期自相关函数之和为除第0项外为常数，则称其兼容。
*   **离散傅里叶变换 (Discrete Fourier Transform, DFT):** 序列 `U` 的 `DFTu(k) = ΣUiWik`，其中 `w` 是 `l` 次单位根。
*   **功率谱密度 (Power Spectral Density, PSD):** DFT 的每个项的平方幅度，即 `|DFTu(k)|^2`。
*   **Wiener-Khinchin定理:** 序列的PSD等于其周期自相关函数的DFT。
*   **序列抽稀 (Decimation):** 通过循环地取序列的每 `d` 个元素来变换序列。

## 4. 主要方法
*   **理论构造回顾:** 总结了已知GL-pair的构造方法，例如基于Legendre序列、Szekeres差集、Galois序列以及特定形式的素数长度（如 `p(p+2)`）。
*   **离散傅里叶变换 (DFT) 和功率谱密度 (PSD) 分析:** 利用Wiener-Khinchin定理，将序列的周期自相关性质与其DFT的PSD联系起来，作为主要分析工具。
*   **PSD测试 (PSD Test):** 基于理论“两个序列兼容当且仅当其PSD之和为常数 `c`”的推论。如果任何序列的PSD项超过常数 `c`，则该序列不能是兼容对的成员，从而可以从搜索空间中排除。这个测试被证明能大幅减少候选序列的数量。
*   **穷举计算机搜索 (Exhaustive Computer Search):** 针对长度 `l <= 47` 的GL-pair进行了全面搜索。搜索过程分为三步：
    1.  生成所有指定长度和权重的抽稀类，并进行PSD测试过滤。
    2.  根据PSD偏移量对通过测试的类进行排序。
    3.  查找具有相等且相反偏移量的类对，并计算其自相关���数以确认兼容性。
*   **部分计算机搜索 (Partial Computer Search):** 针对长度 `49 <= l <= 55` 进行了部分搜索，采用了与穷举搜索相同的技术。

## 5. 主要结果
*   **Hadamard矩阵构造:** 证明了可以从长度为 `l` 的GL-pair构造阶为 `2l + 2` 的Hadamard矩阵。
*   **兼容性条件泛化:** 提出了一个泛化结果，即两个序列兼容当且仅当它们的PSD之和为常数。
*   **PSD测试效率评估:** 通过实证数据表明，PSD测试能显著减少候选序列的数量（例如，对不同参数的二进制序列，通过测试的序列比例从2.72%到16.75%不等），且随着长度 `l` 的增加，其效率也随之提高。
*   **GL-pair的存在性:**
    *   通过穷举搜索，确认了长度 `l <= 47` 的GL-pair的存在。
    *   通过部分搜索，找到了 `l = 49, 51, 53, 55` 的GL-pair。
    *   列举了已知的GL-pair存在条件，包括 `l` 是素数、`2l+1` 是素数幂、`l = 2^k - 1`、`l = p(p+2)` 等。
    *   提供了 `l <= 55` 的示例GL-pair列表。
*   **GL-pair的非存在性:** 确认了GL-pair不存在于偶数长度。
*   **未解决的长度:** 列出了 `l <= 200` 中GL-pair存在性尚未解决的长度，例如 77, 85, 87, 91 等。

## 6. 应用领域
*   **组合设计理论 (Combinatorial Design Theory):** 特别是Hadamard矩阵和差集的设计与构造。
*   **数字信号处理 (Digital Signal Processing):** DFT和PSD作为序列分析工具的实际应用。
*   **计算数学 (Computational Mathematics):** 高效算法设计与在组合搜索问题中的应用。
*   **密码学与编码理论 (Cryptography and Coding Theory):** 广义Legendre序列和相关结构在设计具有良好相关特性的序列中具有潜在应用。

## 7. 关键文献引用
*   [GerSeb79] A.V. Geramita and J. Seberry, Orthogonal Designs: Quadratic Forms and Hadamard Matrices, Marcel Dekker, New York -Basel, 1979.
*   [PFTV89] W.H. Press, B.P. Flannery, S.A. Teukolsky and W.T. Vettering, Numerical Recipes in Pascal: The Art of Scientific Computing, Cambridge Univ Press, New York, 1989.
*   [WSW72] W.D. Wallis, Anne Penfold Street and Jennifer Seberry Wallis, Combinatorics : Room Squares, Sum-free Sets, Hadamard Matrices, 292, Lecture Notes in Mathematics, Springer Verlag, Berlin-Heidelberg-New York, 1972.
*   [Tretter76] S.A. Tretter, Introduction to Discrete-time Signal Processing, John Wiley & Sons, New York, 1976.
*   [Damgard90] I. Damgard, On the randomness of Legendre and Jacobi sequences, CRYPTO'88, Springer-Verlag, LNCS 403, 163-172, 1990.

## 8. 标签
广义Legendre对, Hadamard矩阵, 离散傅里叶变换 (DFT), 功率���密度 (PSD), 组合设计, 序列分析, 计算搜索, 自相关函数, 二进制序列, ±1序列
