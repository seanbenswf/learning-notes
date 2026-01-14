# 文献卡片：Introduction to Hadamard Matrices
## 1. 基本信息
*   **标题**：Introduction to Hadamard Matrices
*   **作者**：Ilias S. Kotsireas
*   **机构**：Wilfrid Laurier University, Waterloo, Ontario, Canada
*   **发表信息**：Sino-Brazilian Workshop on Mathematical Advances, H3I, Hangzhou, P. R. China

## 2. 研究对象
本文主要研究Hadamard矩阵，包括其定义、基本性质、存在性、构造方法、等价性分类及其与Legendre Pairs（Legendre对）等组合对象的关联。

## 3. 核心概念
*   **Hadamard矩阵**：一种$n \times n$方阵，其元素为$\pm 1$，满足$H \cdot H^t = nI_n$。
*   **Hadamard猜想**：关于Hadamard���阵存在性的著名未解猜想，即对于所有$n \equiv 0 \pmod 4$的阶数$n$，是否存在Hadamard矩阵。
*   **Hadamard等价性**：通过行/列的取反和置换操作，判断两个Hadamard矩阵是否等价。
*   **周期自相关函数 (PAF)**：有限序列的周期自相关函数，用于分析序列的结构。
*   **功率谱密度 (PSD)**：序列的功率谱密度，通过离散傅里叶变换的幅值平方定义。
*   **Legendre对 (Legendre Pair, LP)**：由两个$\{\pm 1\}$序列组成的对，其PAF之和在非零位上为常数$-2$。
*   **Kronecker积**：一种矩阵乘法，可用于构造Hadamard矩阵。
*   **Legendre符号**：数论中的概念，用于构造Legendre对。

## 4. 主要方法
*   **经典构造法**：利用Sylvester的Kronecker积、Scarpis、Paley、Seberry Wallis、Gruner、Williamson、Miyamoto等多种方法构造Hadamard矩阵。
*   **计算搜索**：通过计算方法寻找特定阶数的Hadamard矩阵或其等价类。
*   **Legendre符号构造**：利用Legendre符号构造特定长度（奇素数）的Legendre对。
*   **Legendre对到Hadamard矩阵的构造**：通过“Two Circulant Cores (2cc)”方法，从Legendre对构造Hadamard矩阵。例如，从LP(p)构造HM(2p+2)，或从LP(p(p+2))构造HM(2p(p+2)+2)。
*   **渐近存在性研究**：探索Hadamard矩阵在阶数趋于无穷大时的存在性。

## 5. 主要结果
*   重申Hadamard矩阵的定义、正交性及Hadamard行列式界限。
*   Hadamard猜想自1893年以来仍未解决，且其必要条件为$n \equiv 0 \pmod 4$。
*   列举了截至2014年最小的几个未解决阶数（HM(668), HM(716), HM(892)）及已解决的计算记录（HM(268), HM(428), HM(764), HM(1004)）。
*   已知Hadamard等价矩阵的数量仅限于$n \le 32$。
*   介绍了Hadamard矩阵的存在性界限及渐近存在性结果。
*   总结了多种Hadamard矩阵的构造方法，并指出其局限性（产生稀疏的阶数集或对特定参数失效）。
*   证明了Legendre符号可以为任何奇素数$p$构造Legendre对LP(p)。
*   揭示了Legendre对的PAF和PSD值在$p \pmod 4$下的二分特性。
*   提出了利用孪生素数构造Legendre对的方法，并强调这有望带来无限类别的LP和HM，但受制于孪生素数猜想和共同原根的存在性。
*   详细阐述了如何利用Legendre对通过2cc构造法生成Hadamard矩阵，为Hadamard猜想提供了一种“结构化”的解决途径。

## 6. 应用领域
*   **组合设计理论**：Hadamard矩阵是平衡不完全区组设计（BIBD）和Hadamard设计的基础。
*   **编码理论**：Hadamard矩阵作为正交矩阵，在纠错码和信���处理中具有潜在应用。
*   **数论**：Legendre符号、孪生素数猜想与Hadamard矩阵和Legendre对的构造密切相关。
*   **计算数学**：Hadamard矩阵的计算搜索和分类是重要的计算挑战。
*   **序列设计**：周期自相关函数（PAF）和功率谱密度（PSD）是序列设计和密码学中的关键概念。

## 7. 关键文献引用
*   **Hadamard Conjecture** (1893)
*   **Sylvester, J. J.** (Kronecker product construction for $n=2^k$)
*   **Sawade** (1985). HM(268). *Graphs Combin.*
*   **Kharaghani/BTR** (2005). HM(428). *JCD.*
*   **Djokovic** (2008). HM(764). *Combinatorica.*
*   **Djokovic/Golubitsky/Kotsireas** (2014). HM(1004). *JCD.*
*   **Orrick, W. P.** (2008). Switching Operations for Hadamard Matrices. *SIAM J. Discrete Math.*
*   **Lam, C., Lam, S., Tonchev, V. D.** (2000, 2001). Bounds on the number of Hadamard matrices. *JCTA, JCD.*
*   **Merchant, E.** (2006). Exponentially many Hadamard designs. *DCC.*
*   **Goldberger, A., Dula, G.** (2024). Cohomological approach. *JACO.*
*   **Seberry-Wallis, J.** (1976). On the existence of Hadamard matrices. *JCTA.*
*   **Craigen, R.** (1995). Signed groups, sequences, and the asymptotic existence of Hadamard matrices. *JCTA.*
*   **de Launey, W.** (2009). Note On the asymptotic existence of Hadamard matrices. *JCTA.*
*   **Paley, R.E.A.C.** (1933). Construction of Hadamard matrices.
*   **Seberry, J.** (2001). Definition of Legendre Pairs.

## 8. 标签
Hadamard矩阵, 组合设计, 数论, Legendre对, 序列, 正交矩阵, Hadamard猜想, 矩阵构造, 自相关函数, 功率谱密度, 数学研讨会
