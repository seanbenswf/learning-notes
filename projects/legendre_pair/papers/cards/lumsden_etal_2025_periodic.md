# 文献卡片：New Results on Periodic Golay Pairs
## 1. 基本信息
*   **标题：** New Results on Periodic Golay Pairs
*   **作者：** Tyler Lumsden, Ilias Kotsireas, Curtis Bright
*   **机构：**
    *   Tyler Lumsden: School of Computer Science, University of Windsor, Canada
    *   Ilias Kotsireas: CARGO Lab, Wilfrid Laurier University, Canada
    *   Curtis Bright: School of Computer Science, University of Windsor, Canada
*   **发表信息：** arXiv:2408.15611v3 [cs.DM] 16 Mar 2025

## 2. 研究对象
本文主要研究**周期Golay对 (Periodic Golay Pairs, PGPs)**。周期Golay对由两个长度为 *v* 的 {−1,+1}-序列 (A, B) 组成，其各自的周期自相关���数在所有非平凡移位下的和为零。此外，文章还探讨了与周期互补序列和循环群中的补充差集（Supplementary Difference Sets）的关系。

## 3. 核心概念
*   **周期Golay对 (PGPs)：** 两个 {−1,+1}-序列，其周期自相关函数之和为零。
*   **周期自相关函数 (PAF)：** 衡量序列与其移位版本相似度的函数。
*   **功率谱密度 (PSD)：** 序列离散傅里叶变换的平方幅度，与PAF通过定理2关联。
*   **序列压缩 (Sequence Compression)：** 将长序列压缩成较短但字母表更大的序列，以减少搜索空间。
*   **多级压缩 (Multi-level Compression)：** 本文提出的一种新方法，通过将高压缩因子分解为多个较小的因子进行分步解压缩，显著提高效率。
*   **有序生成 (Orderly Generation)：** 一种同构拒绝算法，通过仅生成词典序最小的规范代表来减少搜索空间。
*   **互补序列 (Complementary Sequences)：** 一组序列，其自相关函数之和为常数。
*   **补充差集 (Supplementary Difference Sets)：** 与周期Golay对存在等价关系的一种组合设计。

## 4. 主要方法
本文提出了一套用于周期Golay对穷举搜索的算法方法，主要包括三个顺序步骤：
1.  **候选序列生成 (Candidate Generation)：**
    *   **整���分区法：** 利用Golay对元素和必须满足的丢番图方程 `a^2 + b^2 = 2v` 来限制序列中+1和-1的数量。
    *   **有序生成法：** 采用回溯和同构拒绝技术，递归地过滤掉不能成为词典序最小代表的子序列，以减少搜索空间。
    *   **混合生成法 (Hybrid Generation)：** 结合有序生成（用于序列前半部分）和整数分区（用于序列后半部分），以优化生成效率。
    *   **序列压缩与多级压缩：** 将长序列压缩为短序列，并引入多级压缩方法，通过多步解压缩处理高压缩因子，显著减小搜索空间。
2.  **候选匹配 (Candidate Matching)：**
    *   利用PAF与PSD之间的关系（PAF之和为0当且仅当PSD之和为2v）。
    *   将A序列按PSD值进行词典序排序，将B序列按 `2v - PSD(B)` 值进行词典序排序。
    *   通过一次线性扫描高效地匹配满足 `PSD(A) = 2v - PSD(B)` 条件的序列对。
    *   **PSD过滤：** 应用 `PSD(A, s) ≤ 2v` 和 `PSD(A, v/2)` 为完美整数平方等性质，预先过滤大量不符合条件的序列。
3.  **等价过滤 (Equivalence Filtering)：**
    *   识别并删除在交换、移位、反转、抽取和交替取反等操作下等价的周期Golay对，以获得规范列表。

## 5. 主要结果
*   **搜索范围扩展：** 成功对所有长度 `v ≤ 72` 的周期Golay对进行了穷举搜索，远超此前已知的 `v ≤ 34`。
*   **计算效率提升：** 通过引入多级压缩方法，将 `v ≤ 72` 的穷举搜索时间缩短至不到10 CPU年。
*   **发现新实例：** 首次提供了长度 `v = 90` 的周期Golay对实例。
*   **未定长度更新：** 将此前最小未定周期Golay数的长度从90更新为106。
*   **结构性猜想：** 提出了关于周期Golay对结构的一个猜想，并证明其在所有 `v < 100` 的长度上成立（除 `v = 50` 外，该情况也通过实验验证）。该猜想暗示了 (v/2)-压缩周期Golay对的公式。
*   **方法普适性：** 提出的算法和技术普遍适用于周期互补序列的搜索。

## 6. 应用领域
*   **通信应用：** Golay对在多缝光谱仪等通信领域具有重要作用。
*   **组合设计：** 周期Golay对可用于构造 `2v` 阶的Hadamard矩阵。
*   **算法与计算：** 本文提出的序列压缩、多级压缩、有序生成、PSD过滤和高效匹配算法等方法，对于一般的组合搜索和序列生成问题具有借鉴意义，尤其是在大规模离散结构搜索中。
*   **差集理论：** 周期Golay对与补充差集之间存在紧密联系，本文的工作也间接贡献于差集理论研究。

## 7. 关键文献引用
*   Golay, M. J. E. (1949). Complementary series. *IRE Transactions on Information Theory, IT-7(2), 82–87.* (Golay对的奠基性工作)
*   Ðoković, D. Z., & Kotsireas, I. S. (2013). Complementary sequences by compression. *Applied Mathematics and Computation, 223, 219–229.* (引入互补序列的压缩方法)
*   Crnković, D., Danilović, V., Egan, S., & Švob, M. (2022). New periodic Golay pairs and related objects. *Discrete Applied Mathematics, 312, 10–21.* (此前的最新穷举搜索成果)
*   Kotsireas, I. S., Koukouvinos, C., & Seberry, J. (2000). A new algorithm for the search of Williamson matrices. *Journal of Combinatorial Mathematics and Combinatorial Computing, 34, 189–204.* (本文匹配算法的灵感来源)
*   Fletcher, P., Gysin, G., & Seberry, J. (2000). On the construction of sequences with zero or almost zero autocorrelation. *Discrete Applied Mathematics, 102(3), 209–220.* (PSD与PAF关系的基础定理)

## 8. 标签
Periodic Golay pairs, Compression, Multi-level compression, Orderly generation, Complementary sequences, Algorithms, Computer Science, Exhaustive search, PSD filtering, Hadamard matrices, Difference sets.
