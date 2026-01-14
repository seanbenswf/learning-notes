# 文献卡片：Two Constructions of Quaternary Legendre Pairs of Even Length
## 1. 基本信息
*   **标题：** Two Constructions of Quaternary Legendre Pairs of Even Length
*   **作者：** Jonathan Jedwab and Thomas Pender
*   **机构：** Department of Mathematics, Simon Fraser University, Burnaby BC V5A 1S6, Canada
*   **发表信息：** arXiv:2408.08472v2, 15 August 2024 (revised 9 February 2025)

## 2. 研究对象
*   偶数长度的四元Legendre对（Quaternary Legendre Pairs of Even Length）。
*   作为二元Legendre对的推广，用于构造四元Hadamard矩阵和二元Hadamard矩阵。

## 3. 核心概念
*   **Legendre对：** 一对特定自相关和互相关���质的序列。
*   **二元Legendre对：** 序列元素为{+1, -1}的Legendre对。
*   **四元Legendre对：** 序列元素为{+1, i, -1, j}的Legendre对。
*   **Goethals–Seidel序列：** 一种具有特定自相关性质的序列，常用于Hadamard矩阵构造。
*   **Hadamard矩阵：** 元素为{+1, -1}或{+1, i, -1, j}且满足HH\*=NI的方阵。
*   **周期自相关与互相关：** 衡量序列与其移位版本或另一序列移位版本之间相似性的度量。
*   **Gray映射：** 将四元序列映射到一对二元序列的方法。
*   **二次特征（Quadratic Character）：** 有限域GF(q)上的乘法函数，用于区分非零平方元和非平方元。
*   **友爱集（Amicable Set）：** 满足特定关联和为零的二元序列对。

## 4. 主要方法
*   **第一种构造（定理2）：**
    *   基于有限域GF(q)的扩展二次特征`χ`，其中`q`为奇素数幂。
    *   利用`q ≡ 1 (mod 4)`的条件，将Goethals和Seidel提出的三元序列构造（最初用于`q ≡ -1 (mod 4)`的二元Legendre对）推广，通过将单一零元素替换为`i`来构建四元Legendre对。
    *   提供了一个直接的、自包含的证明，不依赖几何论证或Paley的结果。
*   **第二种构造（定理3）：**
    *   核心思想是应用Gray映射，将四元序列问题���换为二元序列问题。
    *   构造满足特定自相关性质的二元对称序列`w, x`（基于Goethals-Seidel构造），以及二元序列`y`（基于二次特征`χ(k)`）。
    *   证明`(w,x)`和`(y,y)`构成友爱集，且其自相关和满足特定条件，然后通过Gray映射`G(w,x)`和`G(y,y)`（即`y`）组合成所需的四元Legendre对。
    *   为Goethals-Seidel序列和Whiteman序列的性质提供了详细、直接的证明。

## 5. 主要结果
*   **定理2：** 首次给出了偶数长度四元Legendre对的通用构造。
    *   对于每个满足`q ≡ 1 (mod 4)`的奇素数幂`q`，存在长度为`(q-1)/2`的四元Legendre对。
    *   该构造中，一个序列只包含一个虚部元素，另一个为二元序列。
    *   同时，当`q ≡ -1 (mod 4)`时，该构造也重新得到了Szekeres关于二元Legendre对的结果。
*   **定理3：** 对于每个满足`2p-1`为素数幂的奇素数`p`，存在长度为`2p`的四元Legendre对。
    *   该构造中，一个序列为四元序列，另一个为二元序列。
*   **解决了Kotsireas和Winterhof猜想（Conjecture 1）中的许多未解决情况，** 该猜想认为对于所有`N >= 1`，存在偶数长度`2N`的四元Legendre对。例如，最小的未解决长度36现在被解决。
*   更新了长度不超过100的未解决情况列表，仅剩 `42, 46, 52, 58, 64, 66, 70, 72, 76, 80, 88, 92, 94, 100`。

## 6. 应用领域
*   **组合设计理论：** 构造Hadamard矩阵。
*   **编码理论与信号处理：** 具有良好相关性质的序列在通信和雷达系统中有应用。
*   **纯数学：** 有限域上的二次特征理论、序列设计与分析。
*   **密码学：** 生成伪随机序列。

## 7. 关键文献引用
*   [11,13,24] Binary Legendre pairs recent advances.
*   [22,23] Szekeres (Binary Legendre pairs).
*   [27] Whiteman (Binary Legendre pairs).
*   [12] Kotsireas and Winterhof (Introduced Quaternary Legendre pairs, Conjecture 1).
*   [14] Kotsireas, Koutschan, and Winterhof (Further studied Quaternary Legendre pairs).
*   [7] Goethals and Seidel (Ternary sequences construction, basis for Proposition 9).
*   [18] Paley (Hadamard matrices, early results).
*   [2] Cohn (Hadamard matrices and generalizations, link to binary Hadamard matrices).
*   [25] Turyn (Conjecture on Quaternary Hadamard matrices).
*   [28,29] Whiteman (Binary sequences construction for Proposition 9 and 10).

## 8. 标签
Quaternary Legendre Pairs, Even Length, Hadamard Matrices, Goethals-Seidel Sequences, Complementary Sequences, Autocorrelation, Cross-correlation, Gray Map, Finite Fields, Number Theory, Combinatorics, Design Theory, Conjecture Proof.
