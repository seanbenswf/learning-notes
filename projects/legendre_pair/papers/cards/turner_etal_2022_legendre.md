# 文献卡片：Counting the decimation classes of binary vectors with relatively prime length and density
## 1. 基本信息
*   **标题**：Counting the decimation classes of binary vectors with relatively prime length and density
*   **作者**：
    *   Jonathan S. Turner^1
    *   Dursun A. Bulutoglu^1 (dursun.bulutoglu@gmail.com)
    *   Daniel Baczkowski^2
    *   Andrew J. Geyer^1
*   **机构**：
    *   ^1 Department of Mathematics and Statistics, Air Force Institute of Technology, Wright-Patterson Air Force Base, OH 45433, USA
    *   ^2 Department of Mathematics, University of Findlay, Findlay, OH 4840, USA
*   **发表信息**：
    *   **期刊**：Journal of Algebraic Combinatorics
    *   **卷期页码**：Vol. 55, pp. 61–87
    *   **年份**：2022 (Published online: 24 November 2020)
    *   **DOI**：https://doi.org/10.1007/s10801-020-00990-z

## 2. 研究对象
本文旨在确定具有固定密度 $\delta$ 的二进制向量的“抽取类”(decimation classes) 的数量。这些向量由一个有限阿贝尔群 $G$ 索引，群的阶为 $|G|$，指数为 $\mathcal{L}^*$，且 $\delta$ 与 $\mathcal{L}^*$ 互素。研究对象还包括与 Hadamard 矩阵构造相关的 Legendre 对 (Legendre Pair, LP)。

## 3. 核心概念
*   **二进制向量 (Binary Vectors)**：元素为 0 或 1 的向量。
*   **有限阿贝尔群 (Finite Abelian Group G)**：用于索引二进制向量的代数结构。
*   **密度 (Density $\delta$)**：二进制向量中 1 的数量（或 $G$ 子集的大小）。
*   **抽取类 (Decimation Classes)**：向量在循环移位 (circulant shifts) 和抽取 (decimations) 作用下的轨道，也被称为“魅力手链” (charm bracelet)。
*   **乘子 (Multiplier)**：一个整数 $t \in Z_{\mathcal{L}^*}^\times$，使得对于 $G$ 的一个子集 $I$，有 $tI = I+g$ 对于某个 $g \in G$ 成立。
*   **乘子群 (Multiplier Group H)**：一个子集 $I$ 的乘子的集合，构成 $Z_{\mathcal{L}^*}^\times$ 的子群。
*   **固定平移 (Translate-Fixing)**：如果存在一个 $z \in G$ 使得 $t(I+z)=I+z$，则乘子 $t$ 具有固定平移性质。
*   **子集和问题 (Subset Sum Problem, SSP)**：将计数抽取类的问题归结为一个潜在高度对称的子集和问题。
*   **Legendre 对 (Legendre Pair, LP)**：一对特殊的二进制向量，可用于构造 Hadamard 矩阵。
*   **手链 (Bracelet)**：向量在循环移位和抽取 $-1$ (reversals) 作用下的轨道。
*   **项链 (Necklace)**：向量在循环移位作用下的轨道。

## 4. 主要方法
*   **发展乘子理论 (Theory of Multipliers)**：提出了有限阿贝尔群任意子集的乘子的新理论，并研究其性质。
*   **H-轨道分析 (H-orbits Analysis)**：研究了乘子群 $H$ 作用下的轨道。
*   **问题归约 (Problem Reduction)**：将计数抽取类的问题归约为寻找一个潜在高度对称的子集和问题 (SSP) 的解的数量。
*   **递归算法 (Recursion Algorithm)**：开发并使用递归算法来计数对称 SSP 的所有可能解。
*   **子群格的利用 (Exploitation of Subgroup Lattice)**：方法不基于穷举生成向量，而是利用 $Z_{\mathcal{L}^*}^\times$ 的子群格。

## 5. 主要结果
*   提出了一种确定具有固定密度 $\delta$（且 $\text{gcd}(\delta, \mathcal{L}^*)=1$）的二进制向量的抽取��数量的方法。这是首个不基于穷举生成向量的方法。
*   开发了针对有限阿贝尔群任意子集的乘子新理论，并提供了关于乘子群作用下轨道的结果。
*   提供了关于乘子群每个成员所固定平移的数量信息，以及每个乘子群成员固定平移的充分条件。
*   显著增加了对于 $G=Z_{\mathcal{L}}$ 且 $\mathcal{L}$ 为奇数、密度为 $(\mathcal{L}+1)/2$ 的情况下，已知抽取类数量的 $\mathcal{L}$ 值。

## 6. 应用领域
*   **代数组合学 (Algebraic Combinatorics)**：在组合计数和结构分析方面有直接应用。
*   **编码理论 (Coding Theory)**：二进制向量和其变换的性质在设计和分析纠错码方面具有基础性。
*   **序列设计 (Sequence Design)**：与周期序列、Golay 对等概念相关，在通信和雷达信号设计中有应用。
*   **设计理论 (Design Theory)**：Legendre 对与 Hadamard 矩阵的构造相关，是组合设计的重要组成部分。
*   **算法与计算 (Algorithms and Computation)**：开发了避免穷举搜索的高效计数方法。

## 7. 关键文献引用
*   Fletcher, G. A., et al. (2012). Legendre pairs of orders $2n+2$. Designs, Codes and Cryptography, 64(1-2), 1-15.
*   McFarland, R. L., & Mann, H. B. (1975). Multipliers of difference sets. Journal of Combinatorial Theory, Series A, 19(2), 249-262.
*   Pott, A. (1995). Finite Geometry and Character Theory. Lecture Notes in Mathematics, vol. 1601. Springer, Berlin.
*   Djokovic, D. Ž., et al. (2007). On periodic Golay pairs. Designs, Codes and Cryptography, 43(1), 1-16.

## 8. 标签
二进制向量, 抽取类, 有限阿贝尔群, 乘子, 乘子群, 组合计数, 递归算法, 子集和问题, Hadamard矩阵, Legendre对, 项链, 手链, 子群格, 代数组合学
