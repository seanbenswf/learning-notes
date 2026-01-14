# 文献卡片：A COMPLETE DESCRIPTION OF GOLAY PAIRS FOR LENGTHS UP TO 100

## 1. 基本信息
*   **标题**：A COMPLETE DESCRIPTION OF GOLAY PAIRS FOR LENGTHS UP TO 100
*   **作者**：P. B. BORWEIN AND R. A. FERGUSON
*   **机构**：未在提供摘要中明确说明，但研究受加拿大NSERC和MITACS符号分析项目资助。
*   **发表信息**：
    *   **期刊**：MATHEMATICS OF COMPUTATION
    *   **卷**：Volume 73
    *   **期**：Number 246
    *   **页码**：Pages 967-985
    *   **发表日期**：July 1, 2003 (电子版)
    *   **收稿日期**：December 10, 2001
    *   **修订日期**：November 28, 2002

## 2. 研究对象
本研究主要对象��**Golay对 (Golay pairs)**，即具有互补自相关性的二元序列对。具体而言，研究的目标是完全描述长度不超过100的所有Golay对，包括其存在性、非存在性以及派生关系。

## 3. 核心概念
*   **Golay对 (Golay pair)**：由两个长度为 `n` 的二元序列 (±1) 组成，其非中心 (k>0) 自相关系数之和为零。
*   **自相关 (Autocorrelation)**：序列与其自身移位拷贝的内积，用于衡量序列的相似性。
*   **序列合成 (Composition of Sequences)**：从短的Golay对构造出长的Golay对的方法，包括Golay和Turyn的构造。
*   **原始Golay对 (Primitive Golay pair)**：不能通过合成方法从更短的Golay对派生而来的Golay对。
*   **等价类 (Equivalence classes)**：通过一系列操作 (如交换序列、反转、改变符号等) 相互转换的Golay对集合。
*   **模2和模4约简 (Reduction modulo 2 and 4)**：将Golay对的二次自相关条件转换为线性方程，以缩小搜索空间并提高算法效率。
*   **四元组 (Quads)**：表示Golay对中序列元素的2x2矩阵形式，用于简化分析和算法实现。

## 4. 主要方法
1.  **改进搜索算法**：在Andres (1977) 算法的基础上进行优化，将Golay对的搜索复杂度从 `2^(n/2 - 1)` 降低到 `2^(n/2 - 5)` (例如，长度82的搜��时间缩短至两周)。
2.  **模2和模4约简**：利用Golay对在模2和模4下的性质，将自相关条件转化为线性系统，从而显著减少需要探索的自由变量数量。
3.  **等价性处理**：利用Golay对的六种等价操作生成的群 (64阶)，通过选择“规范代表”来减少冗余搜索，确保每个等价类只被发现一次。
4.  **序列合成理论的扩展**：发展了一套扩展的合成理论，包括利用矩阵表示的归纳过程，能够系统地从原始对生成更长的Golay对，并推导了合成对数量的闭式公式。

## 5. 主要结果
1.  **完成100以内长度的Golay对描述**：对长度小于100的所有“允许”长度进行了详尽搜索和分类，确认了所有现有的Golay对。
2.  **非存在性证明**：通过详尽搜索，首次证明了长度74和82不存在Golay对。
3.  **识别五个原始Golay对**：发现并列出了长度不超过100的所有Golay对均可从以下五个原始Golay对派生而来：
    *   长度1: `([−1], [1])`
    *   长度10: 两个不同的对
    *   长度20: 一个对
    *   长度26: 一个对
4.  **合成对数量的闭式公式**：提出了一个定理 (Theorem 1.1)，给出了从一个长度为 `n` 且有64个共轭对的原始Golay对，可以生成长度 `2^k * n` 的精确数量的Golay对：`2^(k+6) * (k+1) * (k+1)!`。

## 6. 应用领域
*   **编码理论**：Golay对在纠错码和序列设计中具有重要应用。
*   **信号处理**：用于雷达、声纳、扩频通信等领域，因其优异的自相关特性而用于脉冲压缩和同步。
*   **组合数学**：对二元序列的结构、性质及生成机制的深入理解。
*   **离散数学和数论**：Golay对的长度限制和存在性与整数平方和等数论概念相关。

## 7. 关键文献引用
*   Golay, M. J. E. (1961). Complementary series. *IRE Transactions on Information Theory*, 7(2), 82-87.
*   Andres, G. L. (1977). *Golay pairs*. Master's thesis, Simon Fraser University.
*   Turyn, R. J. (1974). Hadamard matrices, Golay sequences, and the T-matrices of Goethals and Seidel. *Journal of Combinatorial Theory, Series A*, 16(3), 361-381.
*   Eliahou, S., Kervaire, M., & Saffari, B. (1990). A new restriction on the lengths of Golay pairs. *Journal of Combinatorial Theory, Series A*, 55(1), 31-37.
*   Djokovic, D. Z. (1998). Golay pairs for lengths up to 40. *Journal of Combinatorial Theory, Series A*, 82(2), 173-191.

## 8. 标签
Golay对, 二元序列, 自相关, 序列合成, 搜索算法, 组合数学, 离散数学, 编码理论, 信号处理, 原始对
