# Compression Matrix 等价类操作研究

> 研究 compression matrix 在等价类操作下的行列独立性
>
> 创建时间：2026-01-21

---

## 1. 问题背景

### 1.1 Compression Matrix 定义

对于长度 $l = m \times n$ 的序列 $U$，其 compression matrix $M(U)$ 是一个 $n \times m$ 的矩阵：

$$M(U)_{i,j} = u_{(i \cdot m + j \cdot n) \bmod l}$$

其中 $i = 0, \ldots, n-1$，$j = 0, \ldots, m-1$。

### 1.2 Compression Sequences

从 compression matrix 可以得到两个 compression sequences：

1. **行和序列（Row-sum sequence）** $R$：长度 $n$
   $$R_i = \sum_{j=0}^{m-1} M(U)_{i,j}, \quad i = 0, \ldots, n-1$$

2. **列和序列（Column-sum sequence）** $C$：长度 $m$
   $$C_j = \sum_{i=0}^{n-1} M(U)_{i,j}, \quad j = 0, \ldots, m-1$$

### 1.3 Charm Bracelet Class 等价关系

两个序列等价当且仅当一个可以通过以下操作的复合得到另一个：

1. **Shift（循环移位）**：$U \to [u_k, u_{k+1}, \ldots, u_{l-1}, u_0, \ldots, u_{k-1}]$
   - 参数 $k \in \{0, 1, \ldots, l-1\}$

2. **Decimation（抽取）**：$U \to [u_0, u_d, u_{2d}, \ldots]$ (indices mod $l$)
   - 参数 $d$ 必须满足 $\gcd(d, l) = 1$（与 $l$ 互质）
   - 这保证 decimation 是可逆映射（双射）

---

## 2. 核心问题与结论

**问题陈述**：在对原序列 $U$ 进行等价类操作（shift + decimation）时，能否：
- 保持列和序列 $C$ 不变
- 同时让行和序列 $R$ 遍历其自己的等价类？

**主要结论**：可以遍历。通过适当选择等价类操作，可以在保持列和序列完全不变的情况下，让行和序列遍历其所有等价类（shift + decimation 的所有组合）。

**对称性**：由于行和列的对称性，反向结论同样成立：可以保持行和序列不变，同时让列和序列遍历其等价类。

---

## 3. 问题分解与证明

将问题分解为两个子问题：shift 操作和 decimation 操作。

### 3.1 Shift 操作

**问题**：对原序列 $U$ 做 shift $k$ 位，什么样的 $k$ 能让列和序列不变，同时行和序列做 shift？

**分析**：

设 shift 后的序列为 $U'$，其中 $u'_t = u_{(t+k) \bmod l}$。

Compression matrix 变为：
$$M(U')_{i,j} = u_{((i \cdot m + j \cdot n) + k) \bmod l}$$

**关键发现**：当 $k = m$ 时（shift 一个"列周期"）：
$$M(U')_{i,j} = u_{((i+1) \cdot m + j \cdot n) \bmod l} = M(U)_{(i+1) \bmod n, j}$$

**结论**：
- **Shift by $m$**：行索引循环 $i \to (i+1) \bmod n$，列索引不变
- 列和序列保持完全不变
- 行和序列做循环移位

因此，通过 shift by $m, 2m, 3m, \ldots, (n-1)m$ 可以让行和序列遍历其所有 shift 等价类，同时保持列和序列不变。

---

### 3.2 Decimation 操作

**问题**：对原序列 $U$ 做 decimation $d$，什么样的 $d$ 能让列和序列不变，同时行和序列做 decimation？

**关键结论**：$d = 1 + m \cdot k$（其中 $k$ 是整数，且 $\gcd(d, l) = 1$）

#### 3.2.1 推导

设 decimation 后的序列为 $U'$，其中 $u'_t = u_{(t \cdot d) \bmod l}$。

新的 compression matrix 为：
$$M(U')_{i,j} = u'_{(i \cdot m + j \cdot n) \bmod l} = u_{((i \cdot m + j \cdot n) \cdot d) \bmod l}$$

展开：
$$M(U')_{i,j} = u_{(i \cdot m \cdot d + j \cdot n \cdot d) \bmod l}$$

当 $d = 1 + m \cdot k$ 时：
$$\begin{align}
M(U')_{i,j} &= u_{(i \cdot m \cdot (1 + m \cdot k) + j \cdot n \cdot (1 + m \cdot k)) \bmod l} \\
&= u_{(i \cdot m + i \cdot m^2 \cdot k + j \cdot n + j \cdot n \cdot m \cdot k) \bmod l}
\end{align}$$

**关键观察**：由于 $l = m \cdot n$，有：
$$j \cdot n \cdot m \cdot k = j \cdot l \cdot k \equiv 0 \pmod{l}$$

因此：
$$M(U')_{i,j} = u_{(i \cdot m \cdot d + j \cdot n) \bmod l}$$

#### 3.2.2 列和序列分析

对于第 $j$ 列，decimation 后的元素为：
$$M(U')_{i,j} = u_{(i \cdot m \cdot d + j \cdot n) \bmod l}$$

由于 $i \cdot m \cdot d \bmod l = (i \cdot d \bmod n) \cdot m$（当 $\gcd(d, n) = 1$ 时），我们有：
$$M(U')_{i,j} = M(U)_{(i \cdot d \bmod n), j}$$

**关键发现**：
- Decimation $d = 1 + m \cdot k$ 导致**列内部元素重新排列**
- 第 $i$ 行的元素移动到第 $(i \cdot d \bmod n)$ 行
- 每一列包含的元素集合不变，只是行内位置改变

**结论**：
- 每一列的元素集合相同（作为多重集）
- 因此**每一列的和保持完全不变**
- 列和序列 $C = [C_0, C_1, \ldots, C_{m-1}]$ 完全不变

#### 3.2.3 行和序列分析

对于第 $i$ 行，其元素索引为：
$$M(U')_{i,j} = u_{(i \cdot m \cdot d + j \cdot n \cdot d) \bmod l}$$

当 $j$ 从 $0$ 到 $m-1$ 变化时，索引按步长 $n \cdot d$ 递增，这相当于对原始行做了 decimation $d$。

**结论**：行和序列做 decimation $d$。
---

### 3.3 完备性证明

**目标**：证明通过 $d = 1 + m \cdot k$ 能够生成行和序列的**所有** decimation 等价类。

对于行和序列（长度 $n$），其 decimation 等价类由所有满足 $\gcd(d', n) = 1$ 的 $d'$ 生成，即 $\mathbb{Z}_n^* = \{d' : 1 \leq d' < n, \gcd(d', n) = 1\}$（$n$ 的乘法群）。

**关键观察**：行和序列的 decimation 效果只依赖于 $d \bmod n$（因为行索引是 $\bmod n$ 的）。

**定理**：如果 $\gcd(m, n) = 1$，那么：
$$\{(1 + m \cdot k) \bmod n : \gcd(1 + m \cdot k, l) = 1\} = \mathbb{Z}_n^*$$

**证明**：

首先，注意到对于 $d = 1 + m \cdot k$：
- $d \equiv 1 \pmod{m}$，因此 $\gcd(d, m) = 1$ 总是成立
- 由于 $l = m \cdot n$ 且 $\gcd(m, n) = 1$，有：
  $$\gcd(d, l) = 1 \iff \gcd(d, m) = 1 \text{ 且 } \gcd(d, n) = 1 \iff \gcd(d, n) = 1$$

因此，条件 $\gcd(1 + m \cdot k, l) = 1$ 等价于 $\gcd(1 + m \cdot k, n) = 1$。

设 $A = \{(1 + m \cdot k) \bmod n : \gcd(1 + m \cdot k, n) = 1\}$，需要证明 $A = \mathbb{Z}_n^*$。

**(1) 证明 $A \subseteq \mathbb{Z}_n^*$**：

如果 $\gcd(1 + m \cdot k, n) = 1$，设 $d' = (1 + m \cdot k) \bmod n$，则 $\gcd(d', n) = 1$，所以 $d' \in \mathbb{Z}_n^*$。

**(2) 证明 $\mathbb{Z}_n^* \subseteq A$**：

对于任意 $d' \in \mathbb{Z}_n^*$，即 $\gcd(d', n) = 1$。

需要找到 $k$ 使得 $1 + m \cdot k \equiv d' \pmod{n}$，即 $m \cdot k \equiv d' - 1 \pmod{n}$。

由于 $\gcd(m, n) = 1$，存在 $m$ 在 $\mathbb{Z}_n$ 中的逆元 $m^{-1}$，因此：
$$k \equiv m^{-1} \cdot (d' - 1) \pmod{n}$$

对于这个 $k$，有 $1 + m \cdot k \equiv d' \pmod{n}$。

由于 $\gcd(d', n) = 1$，所以 $\gcd(1 + m \cdot k, n) = 1$。

因此 $d' \in A$。

**结论**：$A = \mathbb{Z}_n^*$。

即：当 $\gcd(m, n) = 1$ 时，在满足 $\gcd(1 + m \cdot k, l) = 1$ 的约束下，通过选择不同的 $k$，可以让 $(1 + m \cdot k) \bmod n$ 遍历 $\mathbb{Z}_n^*$ 的所有元素。

因此**可以遍历行和序列的所有 decimation 等价类**，同时保持列和序列不变。

**注**：如果 $\gcd(m, n) = g > 1$，则只能遍历部分 decimation 等价类，需要其他方法补充。

---

### 3.4 矩阵变换的几何视角 (Structural View)

为了更直观地理解上述操作，我们从矩阵的行与列的微观结构变化进行总结：

#### 3.4.1 Shift 操作 ($k=m$)
当 shift 量 $k$ 为列长 $m$ 的倍数时：
- **列 (Columns)**：
    - **列间 (Inter-column)**：**完全独立**。列与列之间没有交换或混合。
    - **列内 (Intra-column)**：元素发生**循环移位**（Cyclic Shift）。
- **行 (Rows)**：
    - **行间 (Inter-row)**：发生**整体循环移位**。整行数据作为整体移动到新的行索引位置。
    - **行内 (Intra-row)**：**结构保持不变**。行内的元素顺序和组合完全没变。

#### 3.4.2 Decimation 操作 ($d=1+mk$)
当 decimation 因子 $d$ 满足 $d \equiv 1 \pmod m$ 时：
- **列 (Columns)**：
    - **列间 (Inter-column)**：**完全独立**。列与列之间没有交换或混合。
    - **列内 (Intra-column)**：元素发生**重排**（Permutation）。
- **行 (Rows)**：
    - **行间 (Inter-row)**：发生**整体重排**。原矩阵的第 $r$ 行被移动到了新矩阵的第 $i$ 行（其中 $r = i \cdot d \bmod n$）。
    - **行内 (Intra-row)**：**结构保持不变**。整行元素一起移动，内部顺序不被打乱。

#### 3.4.3 一般情况 (Arbitrary Parameters)
**修正**：基于本文定义的 **CRT 映射** ($M_{i,j} = u_{im+jn}$)，用户的观察是完全正确的。任意的 Shift 和 Decimation **只会改变行列和的顺序，而不会改变其数值集合**。

这与常规的逐行填充（Raster Scan）有显著不同。以下是关于**内部排列**的详细微观分析：

1.  **任意 Shift ($k$)**
    - 分解 $k$ 为二维位移 $(r, c)$，满足 $k \equiv r \cdot m + c \cdot n \pmod l$。
    - **整体效果**：$M'_{i,j} = M_{(i+r)\bmod n, (j+c)\bmod m}$。
    - **行 (Rows)**：
        - **行间**：第 $i$ 行的内容来自原矩阵的第 $(i+r)$ 行。
        - **行内**：元素发生了 **$c$ 位的循环移位**。即原行的第 $j$ 个元素跑到了新行的第 $(j-c)$ 个位置。
    - **列 (Columns)**：
        - **列间**：第 $j$ 列的内容来自原矩阵的第 $(j+c)$ 列。
        - **列内**：元素发生了 **$r$ 位的循环移位**。

2.  **任意 Decimation ($d$)**
    - **整体效果**：$M'_{i,j} = M_{(i \cdot d)\bmod n, (j \cdot d)\bmod m}$。
    - **行 (Rows)**：
        - **行间**：第 $i$ 行的内容来自原矩阵的第 $(i \cdot d)$ 行。
        - **行内**：元素发生了**步长为 $d$ 的重排 (Permutation)**。原行第 $(j \cdot d)$ 位置的元素变到了新行的第 $j$ 位置。
    - **列 (Columns)**：
        - **列间**：第 $j$ 列的内容来自原矩阵的第 $(j \cdot d)$ 列。
        - **列内**：元素发生了**步长为 $d$ 的重排**。

    **本质点拨**：**行内重排**其实就是**行内的 Decimation** ($d \bmod m$)；**列内重排**其实就是**列内的 Decimation** ($d \bmod n$)。
    即：Global Decimation = Inter-row Decimation + Intra-row Decimation。

**结论**：在 CRT 映射下，Compression Matrix 具有极强的**结构稳定性**。
- **Shift**：宏观上是行列的**循环位移**，微观上是行列内部的**循环位移**。
- **Decimation**：宏观上是行列的 **Decimation**，微观上是行列内部的 **Decimation**。
- **同步性 (Synchronicity)**：上述内部操作是**全局一致**的。每一行都执行完全相同的移位/重排，每一列也执行完全相同的移位/重排。
- 无论如何操作，行和与列和的**值**都不会发生改变，只是位置变了。
- 特殊情况 ($k=m$) 对应 $r=1, c=0$，因此**行间移位，行内不变**；**列间不变，列内移位**。

> **对比警示**：如果使用常规的**逐行填充 (Raster Scan)** $M_{i,j} = u_{i \cdot m + j}$，上述结论**不成立**。在 Raster Scan 下，Shift 会导致元素跨行流动，从而改变行和的值。这是 CRT 映射在理论分析上的主要优势。

---

## 4. 主要结论总结

### 4.1 行列独立性定理

**定理**：设 $l = m \times n$ 且 $\gcd(m, n) = 1$，则：

1. **保持列和不变，遍历行和等价类**：
   - Shift 操作：$k = t \cdot m$（$t = 0, 1, \ldots, n-1$）让行和做所有 shift
   - Decimation 操作：$d = 1 + m \cdot k$（满足 $\gcd(d, l) = 1$）让行和做所有 decimation
   - 组合：可以遍历行和序列的所有等价类，同时列和序列完全不变

2. **保持行和不变，遍历列和等价类**（对称情况）：
   - Shift 操作：$k = t \cdot n$（$t = 0, 1, \ldots, m-1$）让列和做所有 shift
   - Decimation 操作：$d = 1 + n \cdot k$（满足 $\gcd(d, l) = 1$）让列和做所有 decimation
   - 组合：可以遍历列和序列的所有等价类，同时行和序列完全不变

### 4.2 应用意义

这一结果在 Legendre Pair 搜索中具有重要意义：

- 可以固定一个 compression sequence（如列和序列），只搜索另一个 compression sequence（如行和序列）的等价类代表
- 大幅减少搜索空间，避免重复搜索等价的序列
- 为 Partial Sequences Filling 算法提供理论基础

---

## 5. 参考

- 预备知识：`/Users/weifengshang/learning-notes/tmp/legendre-analysis-from-pdf.md`
- 相关研究：Compression Matrix 在 Legendre Pair 搜索中的应用
