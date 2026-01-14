# 文献卡片：Compression of periodic complementary sequences and applications
## 1. 基本信息
*   **标题**: Compression of periodic complementary sequences and applications
*   **作者**: Dragomir Ž. Dokovi´c, Ilias S. Kotsireas
*   **机构**:
    *   Dragomir Ž. Dokovi´c: Department of Pure Mathematics, University of Waterloo, Waterloo, ON N2L 3G1, Canada
    *   Ilias S. Kotsireas: Department of Physics & Computer Science, Wilfrid Laurier University, Waterloo, ON N2L 3C5, Canada
*   **发表信息**:
    *   **期刊**: Des. Codes Cryptogr.
    *   **DOI**: 10.1007/s10623-013-9862-z
    *   **接收日期**: 4 February 2013
    *   **修订日期**: 30 June 2013
    *   **接受日期**: 2 July 2013
    *   **出版年**: 2013

## 2. 研究对象
本研究主要关注**周期性互补序列 (periodic complementary sequences)** 的 **压缩方法** 及其在 **补充差集 (Supplementary Difference Sets, SDS)** 构造和存在性问题中的应用。特别地，文章侧重于解决长度 `v <= 50` 的 SDS 的存在性问题，以及寻找新的周期性 Golay 对。

## 3. 核心概念
*   **互补序列 (Complementary Sequences)**: 一组复序列，其所有非零移位下的周期自相关函数 (PAF) 值之和为常数。
*   **m-压缩序列 (m-compressed sequence)**: 将长度 `v=dm` 的序列 `A` 压缩成长度 `d` 的序列 `A^(d)`，其项是 `a_i + a_{i+d} + ... + a_{i+(m-1)d}` 的求和。
*   **补充差集 (Supplementary Difference Sets, SDS)**: 循环群 `Z_v` 的 `t` 个子集 `X_1, ..., X_t`，满足特定参数 `(v; k_1, ..., k_t; λ)`，其中任意非零元素 `c` 在这些子集中作为 `a-b` 出现 `λ` 次。
*   **周期自相关函数 (Periodic Autocorrelation Function, PAF)**: 衡量序列与其循环移位相似性的函数。
*   **功率谱密度 (Power Spectral Density, PSD)**: 周期自相关函数的离散傅里叶变换 (DFT)，在序列分析和存在性测试中用作工具。
*   **群环方法 (Group Ring Approach)**: 利用群环 `C[x]/(x^v-1)` 的代数���构来表示和分析序列及 SDS 的性质。

## 4. 主要方法
*   **群环代数分析**: 将序列和 SDS 转化为群环 `C[x]/(x^v-1)` 中的元素，利用群环的性质（如范数 `N(X) = XX*`）推导 SDS 条件和序列性质。
*   **离散傅里叶变换 (DFT)**: 应用维纳-辛钦定理 (Wiener–Khinchin Theorem) 将 PAF 与 PSD 联系起来，使 PSD 成为分析序列性质的有效工具。
*   **PSD 测试**: 基于互补序列的 PSD 值的非负性 (`PSD A_r(s) <= β`)，作为筛选候选序列的有效计算性测试，以排除不满足条件的序列。
*   **序列压缩程序**: 提出并系统化了序列压缩过程，并通过理论证明 (Theorem 3) 表明互补性在压缩过程中得以保留，从而将搜索问题从长序列域转化到短序列域。
*   **计算搜索**: 结合 PSD 测试和压缩方法，对 SDS 参数集进行大规模计算机搜索，利用“项链”、“手链”和“加魅手链”等组合对象来减少搜索空间。

## 5. 主要结果
*   **压缩下互补性的保持**: 证明了互补序列的 m-压缩仍是互补的，并给出了压缩前后 PAF 常数之间的明确关系 (Theorem 3)。
*   **PAF 与 PSD 常数的关系**: 建立了互补序列的 PAF 常数 `α_0, α` 和 PSD 常数 `β_0, β` 之间的转换公式 (Theorem 2)。
*   **解决 SDS ��在性开放问题**: 解决了 `v <= 50` 的 15 个开放的 (v;r,s;λ) 型 SDS 存在性问题中的 14 个。其中，13 种参数集被证明不存在，1 种参数集 (50;22,21;18) 被证明存在。
*   **构造新的 SDS**: 首次构造了四组非等价的 (50;22,21;18) 型 SDS 实例。此外，首次发现了四组非等价的 (58;27,24;22) 型 SDS，产生了长度为 58 的零 PAF 二进制序列对。

## 6. 应用领域
*   **组合设计**: SDS、循环差集、平衡不完全区组设计 (BIBD) 等组合结构的设计与研究。
*   **序列设计**: 构造具有特定自相关属性（例如低自相关、零 PAF）的二进制或复数序列，在通信、雷达和密码学等领域有应用。
*   **D-最优设计**: 与 D-最优矩阵和循环 D-最优设计相关。
*   **Hadamard 矩阵**: 具有特定参数的 SDS 可用于构造 Hadamard 矩阵。

## 7. 关键文献引用
*   [1] Arasu K.T., Xiang Q.: On the existence of periodic complementary binary sequences. Des. Codes Cryptogr. 2, 257–262 (1992).
*   [5] Dokovi´c D.Ž.: Cyclic (v;r,s;λ)difference families with two base blocks and v≤50. Ann. Comb. 15, 233–254 (2011).
*   [6] Dokovi´c D.Ž., Kotsireas I.S.: New results on D-optimal matrices. J. Comb. Des. 20, 278–289 (2012).
*   [7] Fletcher R.J., Gysin M., Seberry J.: Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices. Australas. J. Comb. 23, 75–86 (2001).

## 8. 标签
周期互补序列, 序列压缩, 补充差集 (SDS), 周期自相关函数 (PAF), 功率谱密度 (PSD), 组合设计, 计算搜索, 二进制序列, 存在性问题, 群环.
