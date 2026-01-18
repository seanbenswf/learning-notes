# 文献卡片：A 64-modular Hadamard matrix of order 668

## 1. 基本信息
*   **标题**：A 64-modular Hadamard matrix of order 668
*   **作者**：Shalom Eliahou
*   **机构**：
    *   Univ. Littoral Côte d'Opale, UR 2597 - LMPA - Laboratoire de Mathématiques Pures et Appliquées Joseph Liouville, F-62100 Calais, France
    *   CNRS, FR 2037, France
*   **发表信息**：Australasian Journal of Combinatorics, Volume 93(2), 2025, Pages 422–427

## 2. 研究对象
本文主要研究Hadamard猜想的开放案例n=668，特别是针对该阶数的m-模Hadamard矩阵。具体目标是为n=668构建一个64-模Hadamard矩阵。

## 3. 核心概念
*   **Hadamard矩阵**：一个阶数为n，仅由±1构成且满足HHᵀ = nIₙ的方阵。Hadamard猜想认为Hadamard矩阵存在当且仅当n=1, 2或n是4的倍数。
*   **m-模Hadamard矩阵**：一个阶数为n，仅由±1构成且满足HHᵀ ≡ nIₙ (mod m)的方阵。这是Hadamard矩阵的弱化形式。
*   **Golay对和Golay四元组**：由±1序列组成，其非周期自相关系数之和为0的序列对或四元组。
*   **m-模Golay四元组**：满足非周期自相关系数之和模m同余于0的Golay四元组。
*   **Goethals-Seidel阵列**：一种通过Golay四元组构造Hadamard矩阵（或m-模Hadamard矩阵）的方法。

## 4. 主要方法
1.  **构造策略**：通过寻找特殊形式的m-模Golay四元组来构建m-模Hadamard矩阵。
2.  **Golay四元组的特殊形式**：搜索形如 (s, s', (sq), (sq)') 的四元组，其中s和q是二元序列，s'是对s的后半部分符号进行翻转的序列。
3.  **计算机辅助搜索**：结合理论、计算机实验和对短序列模式的猜测，发现满足条件的序列q和s。
4.  **Goethals-Seidel变换**：利用Theorem 2.3，将找到的64-模Golay四元组 (A, B, C, D) 转换为64-模Hadamard矩阵H = GS(A, B, C, D)。
5.  **序列编码**：使用游程编码（run-length encoding）来紧凑表示二元序列。

## 5. 主要结果
1.  **突���性构造**：成功构造了一个阶数为n=668的64-模Hadamard矩阵。这是目前为止对Hadamard猜想中n=668案例的最佳近似。
2.  **模数改进**：将n=668的模Hadamard矩阵的模数从2001年以来保持的32改进到了64，创造了新的记录。
3.  **具体序列**：给出了用于构造64-模Golay四元组的二元序列q和s的游程编码，这些序列的长度为`=167。
4.  **矩阵特性**：验证了通过Goethals-Seidel阵列生成的矩阵H，其Gram矩阵G=HHᵀ的每行包含641个真正的零，以及26个非零的非对角线项（如±64, ±128等）。
5.  **未来工作**：作者预告将在后续论文中构建所有满足特定条件的n=4`阶数的64-模Hadamard矩阵。

## 6. 应用领域
*   **组合设计理论**：Hadamard矩阵及其模变体的构造和性质是组合学中的核心问题。
*   **离散数学**：涉及序列、矩阵和同余理论的研究。
*   **编码理论**：Hadamard矩阵在纠错码、信号处理等方面有潜在应用。
*   **计算数学**：通过算法和计算机实验辅助寻找数学结构。

## 7. 关键文献引用
*   [2] Eliahou, S., & Kervaire, M. (2001). Modular sequences and modular Hadamard matrices. *Journal of Combinatorial Designs, 9*(3), 187–214. (32-模Hadamard矩阵的记录)
*   [5] Goethals, J. M., & Seidel, J. J. (1970). A skew Hadamard matrix of order 36. *Journal of the Australian Mathematical Society A, 11*(3), 343–344. (Goethals-Seidel阵列的引入)
*   [6] Golay, M. J. E. (1949). Multi-Slit Spectrometry. *Journal of the Optical Society of America, 39*(6), 437–444. (Golay序列的早期工作)
*   [12] Marrero, O., & Butson, A. T. (1972). Modular Hadamard matrices and related designs II. *Canadian Journal of Mathematics, 24*(6), 1100–1109. (m-模Hadamard矩阵概念的引入)

## 8. 标签
Hadamard Matrix, Modular Hadamard Matrix, Golay Quadruple, Goethals-Seidel Array, Combinatorics, Design Theory, Matrix Theory, Hadamard's Conjecture, n=668, Computational Mathematics.
