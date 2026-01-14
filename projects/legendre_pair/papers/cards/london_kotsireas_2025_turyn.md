# 文献卡片：New Turyn-type sequences

## 1. 基本信息
*   **标题**: New Turyn-type sequences
*   **作者**: Stephen London, Ilias Kotsireas
*   **机构**:
    *   Stephen London: Mathematics, Loyola University, Chicago, Illinois 60660, USA
    *   Ilias Kotsireas: Computer Science, Wilfrid Laurier University, Waterloo, Ontario N2L 3C5, Canada
*   **期刊**: Cryptography and Communications
*   **卷期**: 17
*   **页码**: 1601–1610
*   **出版年份**: 2025
*   **DOI**: 10.1007/s12095-025-00829-z

## 2. 研究对象
本文主要研究图林型序列 (Turyn-type sequences, TT(n)) 的存在性，特别是针对先前未知的偶数 `n` 值。此外，文章还探讨���这些新发现的图林型序列如何推导出基序列 (Base Sequences)、T-序列 (T-sequences) 和 Hadamard 矩阵等相关组合对象。

## 3. 核心概念
*   **图林型序列 (TT(n))**: 由四组 {±1} 序列 `X, Y, Z, W` 构成，长度分别为 `n, n, n, n-1`。它们满足一个特定条件：其各自的非周期自相关函数之和始终为 `0` (即 `NX(s) + NY(s) + 2NZ(s) + 2NW(s) = 0` 对所有 `s = 1, ..., n` 成立)。
*   **非周期自相关函数 (`NX(s)`)**: 衡量序列与其自身平移后的相似性，是定义图林型序列及其他组合对象的重要概念。
*   **Diophantine 方程**: `x^2 + y^2 + 2z^2 + 2w^2 = 6n-2`，其中 `x, y, z, w` 是序列 `X, Y, Z, W` 的元素之和，是 TT(n) 存在的必要条件。
*   **基序列 (Base Sequences, BS)**: 一类具有特殊自相关性质的序列组。
*   **T-序列 (T-sequences)**: 一类用于构建正交设计和 Hadamard 矩阵的序列组。
*   **Hadamard 矩阵 (Hadamard matrices, HM)**: 一种特殊的方阵，其元素为 `±1`，且行向量彼此正交。
*   **正交设计 (Orthogonal designs, OD)**: 一种在组合设计理论中用于构建 Hadamard 矩阵和其他离散结构的矩阵。
*   **十六进制编码**: 用于紧凑表示和存储图林型序列的方法。

## 4. 主要方法
*   **改进的计算搜索算法**: 基于��有文献 [5, 6] 中的算法，通过额外的改进来扩展搜索范围。
*   **搜索空间限制**: 利用 `fZ(θ)`、`fW(θ)` 和 `⌊fZ(θ)⌋ + ⌊fW(θ)⌋` 的上界 (`MAXZ`, `MAXW`, `MAXZW`) 来显著减少搜索空间，其中 `θ` 取 `kπ/100` (`1 <= k <= 100`)。
*   **归一化条件**: 对序列的起始和终止元素以及序列与其逆序的比较施加严格的归一化条件，进一步优化搜索效率。例如，`x0=y0=z0=w0=1`, `xn-1=yn-1=-1`, `zn-1=1`。
*   **迭代构建和回溯**:
    1.  选择 `Z` 和 `W` 序列元素和的可能组合 `(z, w)`。
    2.  确定 `X, Y, Z, W` 序列的起始和结束元素。
    3.  生成并筛选满足条件的 `Z` 和 `W` 序列数组。
    4.  筛选满足组合条件的 `(Z, W)` 序列对。
    5.  对于每个 `(Z, W)` 对，从外向内填充 `X` 和 `Y` 序列的其余元素，并在不满足自相关条件时进行回溯。
*   **高性能计算**: 耗费了数百个 CPU 年的计算资源（包括家庭电脑、虚拟服务器和超级计算机）来完成对 TT(40)、TT(42) 和 TT(44) 的穷尽式搜索。
*   **Maple 程序**: 开发了用于图林型序列十六进制编码与序列表示之间相互转换的 Maple 过程。

## 5. 主要结果
*   **首次构建新阶数的图林型序列**:
    *   首次构建了 TT(40) 的实例，并��到了 15 个不同的 TT(40) 序列。
    *   首次构建了 TT(42) 的实例。
    *   首次构建了 TT(44) 的实例。
*   **更新图林型序列存在性定理**: 更新了《组合设计手册》第二版中的相关定理，证明了 TT(n) 存在于所有偶数 `n` 且 `2 ≤ n ≤ 44`。
*   **推导出新的组合对象**:
    *   TT(40) 导致了 BS(79,40)、T(119) 和 HM(476) 的存在。
    *   TT(42) 导致了 BS(83,42)、T(125) 和 HM(500) 的存在。
    *   TT(44) 导致了 BS(87,44)、T(131) 和 HM(524) 的存在。
*   **T(131) 的重要性**: 首次发现的 T(131) 具有特殊意义，因为 131 是一个素数，这意味着它无法通过 Yang 乘法方法构建，凸显了本研究方法的独特性和价值。
*   **构建无限类的组合设计**: 结合 Yang 数 (`y`) 和 Williamson 型矩阵 (`w`)，新发现的图林型序列可进一步推导出无限类的 T-序列、正交设计和 Hadamard 矩阵，例如 `T(119y)`, `T(125y)`, `T(131y)` 以及对应的 `OD` 和 `HM`。

## 6. 应用领域
*   **组合设计理论**: 直接扩展了关于序列、矩阵和设计结构的理论知识。
*   **密码学**: 具有良好自相关性质的序列在密码学中（如扩频通信、伪随机序列生成）有潜在应用。
*   **编码理论**: Hadamard 矩阵和正交设计在纠错码和相关领���有应用。
*   **离散数学**: 为离散数学领域提供了新的存在性证明和构造方法。
*   **高性能计算**: 展示了利用大规模计算资源解决复杂组合问题的能力。

## 7. 关键文献引用
*   Best, D., Djokovi´c, D.Z., Kharaghani, H., et al.: Turyn-type sequences: classiﬁcation, enumeration, and construction. J. Combin. Des. 21(1), 24–35 (2013).
*   Kharaghani, H., Tayfeh-Rezaie, B.: A Hadamard matrix of order 428. J. Combin. Des. 13(6), 435–440 (2005).
*   London, S.: Constructing New Turyn Type Sequences, T-Sequences and Hadamard Matrices. ProQuest LLC, Ann Arbor, MI, thesis (Ph.D.)–University of Illinois at Chicago (2013).
*   Colbourn, C.J., Dinitz, J.H.: Handbook of Combinatorial Designs, Second Edition (Discrete Mathematics and Its Applications). Chapman & Hall/CRC (2006).
*   Turyn, R.J.: Hadamard matrices, Baumert-Hall units, four-symbol sequences, pulse compression, and surface wave encodings. J. Combinatorial. Theory Ser. A. 16, 313–333 (1974).

## 8. 标签
Turyn-type sequences, Hadamard matrices, Base sequences, T-sequences, Combinatorial designs, Autocorrelation, {±1}-sequences, Computational search, Existence theorems, Discrete mathematics, High-performance computing
