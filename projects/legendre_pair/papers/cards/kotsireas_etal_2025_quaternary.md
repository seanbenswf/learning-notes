# 文献卡片：Quaternary Legendre pairs II

## 1. 基本信息
*   **标题**：Quaternary Legendre pairs II
*   **作者**：Ilias S. Kotsireas, Christoph Koutschan, Arne Winterhof
*   **机构**：
    *   CARGO Lab, Wilfrid Laurier University, Waterloo, ON N2L 3C5, Canada
    *   RICAM, Austrian Academy of Sciences, Altenberger Straße 69, 40 40 Linz, Austria
*   **发表信息**：arXiv:2408.16318v2 [math.CO], 27 March 2025

## 2. 研究对象
本文主要研究**四元Legendre对 (Quaternary Legendre pairs, qLPs)** 的存在性和构造方法。四元Legendre对是构建四元Hadamard矩阵（Quaternary Hadamard matrices）的关键，并且在编码理论和通信等领域有���泛应用。与传统二元Legendre对不同，四元Legendre对可以存在于偶数长度 $\ell$，本文致力于解决特定偶数长度下的构造问题。

## 3. 核心概念
*   **Legendre对 (Legendre pair)**：由两个长度为 $\ell$ 的序列 $A$ 和 $B$ 组成，其周期自相关函数 (Periodic Autocorrelation Function, PAF) 之和满足特定条件。
*   **四元序列 (Quaternary sequence)**：序列的元素来自集合 $\{−1, +1, −i, +i\}$。
*   **Hadamard矩阵 (Hadamard matrix)**：一种特殊的方阵，其元素为 $+1$ 或 $-1$，行或列正交，与Legendre对的构造密切相关。
*   **离散傅里叶变换 (Discrete Fourier Transform, DFT)**：将序列从时域转换到频域的数学工具。
*   **功率谱密度 (Power Spectral Density, PSD)**：DFT的绝对值平方， $|DFT(A,s)|^2$，在本文中作为验证Legendre对性质的重要工具。
*   **分圆域 (Cyclotomic field)**：数论中的一个概念，是向有理数域添加单位根而得到的代数数域。
*   **伽罗瓦理论 (Galois theory)**：研究域扩张和多项式根的理论，在本文中用于推导分圆域中PSD值的额外条件。

## 4. 主要方法
1.  **分离搜索策略 (Separation of Search)**：提出一种新方法，将四元Legendre对中序列 $A$ 和 $B$ 的搜索分解为对其偶数索引和���数索引子序列的独立搜索，显著降低了算法复杂性。
2.  **改进PSD测试 (Improved PSD Test)**：
    *   利用PSD的非负性和Legendre对的性质，建立基础PSD测试以过滤无效序列。
    *   对于长度 $\ell$ 可被4整除的情况，额外推导并证明了 PSD($\cdot, \ell/4$) 必须满足 $0 \pmod 8$ 的条件，修正了之前论文中的不完整证明。
3.  **基于伽罗瓦理论的条件 (Conditions from Galois Theory)**：结合分圆域的伽罗瓦理论，推导出关于PSD乘积的平方自由部分的模条件，为筛选候选序列提供了更强的代数约束。
4.  **计算搜索 (Computational Search)**：综合运用上述理论结果，在实施高效筛选测试的基础上，通过计算机程序对特定长度的四元Legendre对进行穷尽性搜索（例如 $\ell=28$）或早期停止搜索（例如 $\ell=30, 32, 34$），以找到具体的构造。

## 5. 主要结果
*   **解决了多个开放长度的构造问题**：本文成功构造了长度 $\ell = 28, 30, 32, 34$ 的四元Legendre对，这些曾是最小的未解决案例。
*   **更新最小未解决长度**：通过本文的贡献，目前已知最小的未解决偶数长度的四元Legendre对是 $\ell = 42$。
*   **缩小未解决案例范围**：在 $\ell \le 100$ 的偶数长度中，仅剩下 14 个长度（$42, 46, 52, 58, 64, 66, 70, 72, 76, 80, 88, 92, 94, 100$）仍未解决。
*   **验证方法有效性**：通过具体的计算搜索结果，证明了所提出的分离搜索和伽罗瓦理论衍生的筛选测试在提高搜索效率和解决复杂组合问题方面的显著效果。

## 6. 应用领域
*   **编码理论 (Coding theory)**：设计具有良好自相关性质的序列，用于纠错码和序列设计。
*   **通信 (Communications)**：在扩频通信、雷达和声纳系统中构建高性能信号。
*   **Hadamard矩阵的构造 (Construction of Hadamard matrices)**：为构建各种Hadamard矩阵提供理论基础和实际构造。

## 7. 关键文献引用
*   **[6] Kotsireas, I.S., Winterhof, A.: Quaternary Legendre pairs. In: New Advances in Designs, Codes and Cryptography. Fields Inst. Commun. 86, 279–294, Springer, Cham, 2024.** (该系列的首篇论文，奠定了四元Legendre对的研究基础)
*   **[4] Jedwab, J., Pender, T.: Two constructions of quaternary Legendre pairs of even length. arXiv:2408.08472.** (与本文平行且独立的工作，提供了其他构造方法，部分覆盖了相同长度)
*   **[2] Fletcher, R.J., Gysin, M., Seberry, J.: Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices. Australas. J. Combin. 23 (2001), 75–86.** (早期利用DFT进行Legendre对和Hadamard矩阵搜索的代表性工作，启发了PSD测试)
*   **[1] Brock, B.W.: Hermitian congruence and the existence and completion of generalized Hadamard matrices. J. Combin. Theory Ser. A 49 (1988), no.2, 233–261.** (以及 **[9] Turyn, R.J. Character sums and diﬀerence sets. Paciﬁc J. Math. 15 (1965), 319–346.** 提供了分圆域中代数整数模平方值的相关条件)
*   **[10] Washington, L.C.: Introduction to cyclotomic fields. Grad. Texts in Math. 83, Springer-Verlag, New York, 1997.** (分圆域和伽罗瓦理论的经典教材，为本文的理论分析提供了背景知识)

## 8. 标签
Quaternary Legendre pairs, Hadamard matrix, Discrete Fourier Transform (DFT), Power Spectral Density (PSD), Autocorrelation, Cyclotomic field, Galois theory, Combinatorial design, Sequence design, Coding theory, Communications, Computational mathematics.
