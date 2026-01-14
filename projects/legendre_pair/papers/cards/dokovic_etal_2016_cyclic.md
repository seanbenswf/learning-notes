# 文献卡片：A class of cyclic (v;k1,k2,k3;λ)difference families with v ≡ 3 (mod 4) a prime
## 1. 基本信息
*   **标题**：A class of cyclic (v;k1,k2,k3;λ)difference families with v ≡ 3 (mod 4) a prime
*   **作者**：Dragomir Ž. Ðoković, Ilias S. Kotsireas
*   **机构**：
    *   Dragomir Ž. Ðoković: University of Waterloo, Department of Pure Mathematics, Waterloo, Ontario, N2L 3G1, Canada
    *   Ilias S. Kotsireas: Wilfrid Laurier University, Department of Physics & Computer Science, Waterloo, Ontario, N2L 3C5, Canada
*   **发表信息**：
    *   **期刊**：Spec. Matrices
    *   **年份**：2016
    *   **卷**：4
    *   **页码**：317–325
    *   **DOI**：10.1515/spma-2016-0029
*   **出版商**：De Gruyter Open
*   **许可证**：Creative Commons Attribution-NonCommercial-NoDerivs 3.0 License

## 2. 研究对象
本文主要研究一类特殊的循环差分族（Supplementary Difference Sets, SDS），即参数为 (v;k1,k2,k3;λ) 且 v ≡ 3 (mod 4) 为素数的差分族。这些差分族与著名的Paley-Todd差分集结合，可用于构造阶数为 4v 的斜Hadamard矩阵。特别地，本文旨在构造已知缺失阶数的斜Hadamard矩阵。

## 3. 核心概念
*   **循环差分族 (Cyclic Difference Families)**：一种特殊的Supplementary Difference Sets (SDS)，具有参数 (v;k1,...,kt;λ)，其中基块 Xi 是 Zv 的子集，且对于 Zv\{0} 中的每个非零元素 c，恰有 λ 对 (a,b,i) 使得 a,b ∈ Xi 且 a-b ≡ c (mod v)。
*   **Supplementary Difference Sets (SDS)**：补充差分集，包含多个基块，其差分覆盖性质的广义形式。
*   **Hadamard 矩阵 (Hadamard Matrices)**：一种方阵，其所有元素为 +1 或 -1，且任意两行（或两列）正交。
*   **斜 Hadamard 矩阵 (Skew-Hadamard Matrices)**：一种特殊的Hadamard矩阵 H，满足 H = I + S，其中 S 是斜对称矩阵（S^T = -S）。
*   **Goethals-Seidel 阵列 (Goethals-Seidel Array)**：一种构造 Hadamard 矩阵的常用方法，通过适当的循���矩阵组合而成。
*   **Paley-Todd 差分集 (Paley-Todd Difference Set)**：一种经典的差分集，通常由有限域中的二次剩余构成。
*   **参数集 P**：文中定义的特殊参数集 (v;k1,k2,k3;λ)，其中 v ≡ 3 (mod 4) 是素数，满足特定条件，用于构造斜Hadamard矩阵。
*   **群作用 (Group Actions) 和 H-轨道 (H-orbits)**：通过乘法群 Z*v 的子群 H 对 Zv 元素的作用来构造 SDS 的基块。

## 4. 主要方法
*   **理论构造**：基于数论和组合设计理论，利用整数模 v 的环 Zv 中的性质来构造差分族。
*   **Goethals-Seidel 阵列**：将构造出的 SDS 结合 Paley-Todd 差分集转换为适合 Goethals-Seidel 阵列的 4 个 circulant 矩阵，进而生成 Hadamard 矩阵。
*   **计算搜索与验证**：对 v ≤ 131 的参数集 P 进行计算搜索，以验证 SDS 的存在性猜想，并给出已知 SDS 或明确指出未决情况。
*   **H-轨道方法**：当 Z*v 存在适当的子群 H 时，将 SDS 的基块构造为 H-轨道的并集，从而简化构造过程。
*   **D-optimal SDSs 转换**：在某些情况下，利用已知的 D-optimal SDSs (v;k2,k3;λ') 结合 Paley-Todd 差分集来构造所需的 (v;k1,k2,k3;λ) SDS。

## 5. 主要结果
*   **首次构造斜Hadamard矩阵**：成功构造了阶数为 4·239 = 956 和 4·331 = 1324 的斜Hadamard矩阵，此前这些阶数的矩阵尚未被发现。
*   **新的循环差分族**：构造了多个新的循环 (v;k1,k2,k3;λ) 差分族，其中 v ≡ 3 (mod 4) 是素数。
*   **对 SDS 存在性猜想提供证据**：通过对 v ≤ 131 范围内参数集 P 的详尽计算，总结了 SDS 的存在情况，为“对于参数集 P 中的每个参数集，至少存在一个 SDS”这一猜想提供了强有力的计算证据。
*   **具体实例提供**：
    *   为参数集 (239; 119, 112, 106; 158) 构造了三个非等价的 SDS，每个均可生成一个阶数为 956 的斜Hadamard矩阵。
    *   为参数集 (331; 165, 155, 155, 155; 299) 构造了六个非等价的四基块 SDS，每个均可生成一个阶数为 1324 的斜Hadamard矩阵。

## 6. 应用领域
*   **组合设计理论 (Combinatorial Design Theory)**：特别是差分集和 Hadamard 矩阵理论。
*   **有限域理论 (Finite Field Theory)**：在 Zv 上进行构造。
*   **离散数学 (Discrete Mathematics)**：作为基础研究。
*   **编码理论 (Coding Theory)**：Hadamard 矩阵在纠错码和序列设计中具有应用。
*   **密码学 (Cryptography)**：某些组合结构可用于设计密码系统。

## 7. 关键文献引用
*   **[6]** Đoković, D. Ž. (2014). New results on the existence of Hadamard matrices. *J. Comb. Theory Ser. A*, 124:200–211.
*   **[12]** Koukouvinos, C., Mitrouli, M., & Seberry, J. (2000). Skew-Hadamard matrices of order 4m. *J. Comb. Theory Ser. A*, 90(1):159–171.
*   **[13]** Lam, P. W., & Seberry, J. (1987). Generalised Hadamard matrices and self-dual codes. *IEEE Trans. Inf. Theory*, 33(4):599–601. (Likely referring to Goethals-Seidel array source)
*   **[15]** Paley, R. E. A. C. (1933). On orthogonal matrices. *J. Math. Phys.*, 12(1-4):311–320. (Likely referring to Paley-Todd difference sets source)

## 8. 标签
Hadamard matrices, Skew-Hadamard matrices, Supplementary Difference Sets, Cyclic difference families, Goethals-Seidel array, Paley-Todd difference set, Combinatorial design, Finite fields, Computational search, Number theory.
