# 文献卡片：THREE NEW LENGTHS FOR CYCLIC LEGENDRE PAIRS
## 1. 基本信息
*   **标题 (Title):** THREE NEW LENGTHS FOR CYCLIC LEGENDRE PAIRS
*   **作者 (Authors):** N. A. BALONIN AND D. Ž. ĐOKOVIĆ
*   **机构 (Institutions):**
    *   N. A. BALONIN: Saint-Petersburg State University of Aerospace Instrumentation, Saint-Petersburg, Russian Federation
    *   D. Ž. ĐOKOVIĆ: University of Waterloo, Department of Pure Mathematics and Institute for Quantum Computing, Waterloo, Ontario, N2L 3G1, Canada
*   **发表信息 (Publication Info):** arXiv:2010.02829v1 [math.CO], 6 Oct 2020

## 2. 研究对象
本文主要研究循环Legendre对（Cyclic Legendre Pairs）的存在性��构造。特别是针对小于200的奇数长度`v`，其中Legendre对的存在性尚未确定，作者致力于构造新长度的Legendre对，并减少未决情况的数量。

## 3. 核心概念
*   **Legendre 对 (Legendre Pair):** 在一个奇数阶`v`的有限阿贝尔群`G`上，一对映射`f, g: G → {+1, -1}`被称作Legendre对，如果其周期自相关函数满足`PAF f(s) + PAF g(s) = -2` 对于所有非零的移位`s`。
*   **Legendre 差族 (Legendre Difference Family, DF):** 与Legendre对`(f, g)`对应的在群`G`中的一对子集`(G_f, G_g)`，其参数为`(v; k1, k2; λ)`，其中`v = 2n-1`，`k1 = |G_f|`，`k2 = |G_g|`，且`λ = k1 + k2 - (v+1)/2`。本文主要关注`k1 = k2 = (v-1)/2` 或 `(v+1)/2` 的情况。
*   **循环Legendre对 (Cyclic Legendre Pair):** 当群`G`是循环群（例如`Z_v`）时，称其为循环Legendre对。
*   **类型1 Legendre DF (Type 1 Legendre DF):** 如果一个Legendre DF `(X, Y)`中的`X`和`Y`都是差集，则称其为类型1。
*   **类型2 Legendre DF (Type 2 Legendre DF):** 如果一个Legendre DF `(X, Y)`中至少一个子集不是差集，则称其为类型2。

## 4. 主要方法
*   **构造性方法 (Constructive Methods):** 作者通过定义特定的差族`(X, Y)`来构造Legendre对，这些差族通常是`Z_v^*`的某个子群`(H, H1, H2)`的轨道（orbits）的并集。
*   **群理论 (Group Theory):** 利用有限循环群`Z_v`及其单位群`Z_v^*`的子群结构来构建差族。
*   **计算搜索 (Computational Search):** 虽然具体搜索过程未详述，但论文提及了先前的详尽计算机搜索，且作者列举了大量新构造的差族，暗示了通过计算辅助进行构造或验证。

## 5. 主要结果
*   首次构造出了长度为91、93和123的循环Legendre对（以Legendre差族的形式给出）。
*   将小于200的奇数长度`v`中，Legendre对存在性未决的案例数量从20个减少到17个。
*   为`48 < v < 76`范围内的多个`v`值（例如49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 71, 73）构造了新的类型2循环Legendre差族，支持了所有`v > 8`的奇数长度都存在类型2 Legendre DF的猜想。

## 6. 应用领域
*   **组合设计理论 (Combinatorial Design Theory):** Legendre对是组合设计领域中的一类特殊结构，与差集、差族等概念紧密相关。
*   **Hadamard矩阵 (Hadamard Matrices):** Legendre对的构造对Hadamard矩阵、正交设计等相关领域的研究具有重要意义。

## 7. 关键文献引用
*   [6] R. J. Fletcher, M. Gysin, J. Seberry, Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices. Australas. J. Combin. 23 (2001), 75-86.
*   [5] Dragomir Ž. Đoković, Ilias S. Kotsireas, Computational methods for difference families in ﬁnite abelian groups, Spec. Matrices 2019; 7:127-141.
*   [11] G. Szekeres, Tournaments and Hadamard matrices, Enseignement Math. 15 (1969), 269-278.
*   [8] W. D. Schroeder. Number Theory in Science and Communication. Springer-Verlag, 1984.
*   [7] Emily H. Moore, Harriet S. Pollatsek, Difference Sets, Connecting Algebra, Combinatorics, and Geometry (Student mathematical library; volume 67) AMS (2013).
*   [1] K. T. Arasu, D. A. Bulutoglu, J. R. Hollon, Legendre G-pairs and the theoretical uniﬁcation of several G-array families, arXiv:2004.05608v1 [math.CO ] 12 Apr 2020.

## 8. 标签
*   Legendre对
*   差族
*   循环群
*   组合数学
*   数论
*   Hadamard矩阵
*   离散数学
*   计算数学
*   群论
