### 文献卡片：A Big Data problem arising in Design Theory: Cyclic (v; k1, k2, k3; λ) Difference Families with Three Base Blocks

#### 基本信息

*   **标题:** A Big Data problem arising in Design Theory: Cyclic (v; k1, k2, k3; λ) Difference Families with Three Base Blocks
*   **作者:** Ilias S. Kotsireas (CARGO Lab, Wilfrid Laurier University, Canada)
*   **时间:** March 09, 2022
*   **类型:** Slides / 演讲概要

#### 研究对象

*   **核心:** 设计理论 (Design Theory) 中的特定组合结构，尤其关注 **具有三个基块的循环差分族 (Cyclic Difference Families with Three Base Blocks)**，即 Cyclic (v; k1, k2, k3; λ) Supplementary Difference Sets (SDS)。
*   **背景:** 对这些结构进行分类、构造及其性质分析，其中涉及大量的计算搜索，体现了"大数据问题"的挑战。

#### 核心概念

*   **设计理论 (Design Theory):** 数学的一个分支，研究具有特定对称性和组合性质的集合系统。与编码理论、图论等领域有紧密联系。
*   **Supplementary Difference Sets (SDS):** 在环 Zv 中，存在 t 个子集 B1, ..., Bt，其所有非零差分的总和多重集（考虑重复）恰好是 {1, ..., v-1} 的 λ 倍。形式化定义为：λ(v-1) = Σki(ki-1)，其中 ki = |Bi|。
*   **Cyclic (v; k1, k2, k3; λ) Difference Families:** 特指 t=3 的 Supplementary Difference Sets。
*   **Hadamard Matrices:** 一种特殊的方阵，其元素为 +1 或 -1，行和列相互正交。在设计理论、编码理论和信号处理中有重要应用。

#### 关键不变量

用于分析和构造 SDS 的特定函数和性质：

*   **PAF (Partial Autocorrelation Function) 不变量:**
    `PAF(A,i) + PAF(B,i) + PAF(C,i) = 3v - 4n = 1`
*   **PSD (Power Spectral Density) 不变量:**
    `PSD(A,i) + PSD(B,i) + PSD(C,i) = 4n`
*   **其中:** `n = k1 + k2 + k3 - λ`

#### 主要结果

*   **构造:** 成功构造了阶为 956 和 1324 的 skew Hadamard 矩阵。
*   **分类与发现:** 找到了所有 v ≤ 131 且 v ≡ 3(mod 4) 的 Cyclic (v; k1, k2, k3; λ) Supplementary Difference Sets (SDS)。
*   **示例:**
    *   v=7: SDS(7;2,2,2;1)
    *   v=19: SDS(19;9,7,6;8)
    *   v=23 的一个玩具问题归约为丢番图方程 a²+b²+c²=91。

#### 开放问题

*   是否存在参数为 (167;83,76,73;107) 的 Supplementary Difference Set？
*   是否存在参数为 (167;79,76,74;104) 的 Supplementary Difference Set？

#### 应用领域

*   **密码学 (Cryptography):** 用于设计安全的编码和加密方案。
*   **量子计算 (Quantum Computing):** 在量子信息处理和量子纠错码中可能找到应用。
*   **通信 (Communications):** 用于构建高效、抗干扰的通信协议。
*   **雷达 (Radar):** 在信号设计和模式识别方面有潜在应用。
*   **Hadamard 矩阵理论:** 与 Hadmard 矩阵的构造和存在性问题紧密相关。

#### 关键文献 (提及的背景工作)

*   **Baumert (1971):** 关于 t=1 的 cyclic difference sets 的早期研究。
*   **Djokovic (2011):** 关于 t=2 的两基块差分族的研究。
*   **Djokovic, Kotsireas (2016):** 关于 t=3 的三基块差分族，特别是在 v 为素数且 v≡3(mod 4) 条件下的研究。

#### 标签

`Design Theory`, `Difference Families`, `Supplementary Difference Sets`, `Cyclic Designs`, `Combinatorics`, `Number Theory`, `Hadamard Matrices`, `Big Data`, `Computational Mathematics`, `Cryptography`, `Quantum Computing`
