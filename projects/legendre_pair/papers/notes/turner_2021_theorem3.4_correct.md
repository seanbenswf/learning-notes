# Turner et al. 2021 - Theorem 3.4 正确解析

> **文献来源**: Turner, J.S., Kotsireas, I.S., Bulutoglu, D.A., Geyer, A.J. (2021). "Legendre pair of length 77 using complementary binary matrices with fixed marginals". *Designs, Codes and Cryptography*.

> **说明**: 本文档基于 Gemini 2.5 Flash 对原文的分析，由 Claude Sonnet 4.5 整理和扩展。

---

## 1. 定理陈述（精确版本）

**Theorem 3.4**: 设 $v$ 和 $u$ 是长度为 $\ell$ 的整数向量（索引为 $Z_\ell$），且 $\delta_1 \delta_2 = \ell$。设 $p$ 和 $q$ 分别是 $v$ 和 $u$ 的 $\delta_1$-模压缩。设 $\omega = e^{2\pi i/\delta_1}$。

定义：

$$
PSD(v, \delta_2) := \left( \sum_{j=0}^{\delta_1-1} p_j \omega^j \right) \cdot \left( \sum_{j=0}^{\delta_1-1} p_j \omega^{-j} \right)
$$

$$
PSD(u, \delta_2) := \left( \sum_{j=0}^{\delta_1-1} q_j \omega^j \right) \cdot \left( \sum_{j=0}^{\delta_1-1} q_j \omega^{-j} \right)
$$

类似地，对于 $r \in Z^*_{\delta_1}$（与 $\delta_1$ 互质的整数）：

$$
PSD(v, r\delta_2) := \left( \sum_{j=0}^{\delta_1-1} p_j \omega^{rj} \right) \cdot \left( \sum_{j=0}^{\delta_1-1} p_j \omega^{-rj} \right)
$$

**如果** $(PSD(v, \delta_2) + PSD(u, \delta_2)) \in \mathbb{Q}$（是有理数），**那么**：

$$
PSD(v, \delta_2) + PSD(u, \delta_2) = PSD(v, r\delta_2) + PSD(u, r\delta_2)
$$

对所有 $r \in Z^*_{\delta_1}$ 成立。

---

## 2. 定理的直观理解

### 2.1 用简单语言说明

想象你有两个数值序列 $v$ 和 $u$（与 Legendre pair 相关）。你对它们进行"压缩"得到更短的序列 $p$ 和 $q$。然后，你计算这些压缩序列在某个"频率" $\omega$（一个复数单位根）处的"功率"（PSD）。

**定理的核心发现**：如果两个序列的 PSD 之和是一个**有理数**（如 1/2, 39/2 等），那么这个和在所有"相关频率" $\omega^r$（$r$ 与 $\delta_1$ 互质）处都**完全相同**。

换句话说：**一旦 PSD 和是有理数，它就展现出强大的代数对称性——你不需要逐个检查所有频率，它们自动相等。**

### 2.2 关键概念

- **$\delta_1$-模压缩**：将长度 $\ell = \delta_1 \delta_2$ 的向量 $v$ 压缩成长度 $\delta_1$ 的向量 $p$：

  $$
  p_j = \sum_{k=0}^{\delta_2-1} v_{j+k\delta_1}
  $$
- **PSD（功率谱密度）**：在这里特指压缩向量在单位根 $\omega$ 处的 DFT 系数的模平方
- **$Z^*_{\delta_1}$**：与 $\delta_1$ 互质的整数模 $\delta_1$ 的乘法群。例如：

  - $Z^*_7 = \{1, 2, 3, 4, 5, 6\}$（大小为 $\varphi(7) = 6$）
  - $Z^*_{11} = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$（大小为 $\varphi(11) = 10$）
- **有理数条件**：$PSD(v, \delta_2) + PSD(u, \delta_2) \in \mathbb{Q}$ 是触发对称性的关键

---

## 3. 证明结构（基于伽罗瓦理论）

### 3.1 证明的核心思想

这个定理的证明**不是**基于组合或 DFT 的直接计算，而是基于**代数数论**中的伽罗瓦理论。

### 3.2 证明步骤

#### Step 1: 建立代数框架

- 定义 $\omega = e^{2\pi i/\delta_1}$，这是 $\delta_1$ 次本原单位根
- 考虑**分圆域** $\mathbb{Q}(\omega)$：包含 $\mathbb{Q}$ 和 $\omega$ 的最小域
- 已知结果：
  - $[\mathbb{Q}(\omega) : \mathbb{Q}] = \varphi(\delta_1)$（域扩张的次数）
  - $\text{Gal}(\mathbb{Q}(\omega)/\mathbb{Q}) \cong Z^*_{\delta_1}$（伽罗瓦群同构于乘法群）

#### Step 2: 利用域自同构

伽罗瓦群中的每个元素 $r \in Z^*_{\delta_1}$ 对应一个**域自同构** $\sigma_r: \mathbb{Q}(\omega) \to \mathbb{Q}(\omega)$，满足：

- $\sigma_r(\omega) = \omega^r$（将单位根映射到其 $r$ 次幂）
- $\sigma_r(z) = z$ 对所有 $z \in \mathbb{Q}$（保持有理数不变）
- $\sigma_r$ 保持域运算（加法和乘法）

#### Step 3: 应用有理性假设

**关键前提**：$PSD(p, \delta_1) + PSD(q, \delta_1) \in \mathbb{Q}$

因为这个和是有理数，应用任何自同构 $\sigma_r$ 都不会改变它：

$$
\sigma_r(PSD(p, \delta_1) + PSD(q, \delta_1)) = PSD(p, \delta_1) + PSD(q, \delta_1)
$$

#### Step 4: 变换 PSD 项

对 $PSD(p, \delta_1)$ 应用 $\sigma_r$：

$$
\sigma_r\left( \left( \sum_{j} p_j \omega^j \right) \cdot \left( \sum_{j} p_j \omega^{-j} \right) \right)
$$

因为 $p_j \in \mathbb{Z} \subset \mathbb{Q}$，所以 $\sigma_r(p_j) = p_j$。因此：

$$
= \left( \sum_{j} p_j (\omega^r)^j \right) \cdot \left( \sum_{j} p_j (\omega^r)^{-j} \right)
$$

$$
= \left( \sum_{j} p_j \omega^{rj} \right) \cdot \left( \sum_{j} p_j \omega^{-rj} \right)
$$

这正是 $PSD(v, r\delta_2)$ 的定义！

#### Step 5: 结论

由于：

$$
\sigma_r(PSD(p, \delta_1)) + \sigma_r(PSD(q, \delta_1)) = \sigma_r(PSD(p, \delta_1) + PSD(q, \delta_1))
$$

且右边等于原值（因为是有理数），所以：

$$
PSD(v, r\delta_2) + PSD(u, r\delta_2) = PSD(v, \delta_2) + PSD(u, \delta_2)
$$

对所有 $r \in Z^*_{\delta_1}$ 成立。证毕。

### 3.3 证明的精妙之处

1. **代数 vs 组合**：不是通过直接计算 DFT，而是通过域的对称性
2. **有理性的威力**：有理数在伽罗瓦自同构下的不变性是关键
3. **群作用**：$Z^*_{\delta_1}$ 的群结构自然地作用在单位根上
4. **优雅性**：一旦建立框架，结论几乎是自动的

---

## 4. 定理的实际意义

### 4.1 计算复杂度的巨大降低

**问题背景**：验证 $(v, u)$ 是否为 Legendre pair 需要检查多个 PSD 条件。

**原本的计算量**：

- 对于每个因子 $\delta_1 | \ell$
- 需要检查 $\varphi(\delta_1)$ 个条件（对应 $Z^*_{\delta_1}$ 中的每个 $r$）
- 总条件数：$\sum_{\delta_1 | \ell} \varphi(\delta_1)$

**Theorem 3.4 的优化**：

- 对于每个因子 $\delta_1 | \ell$
- **只需检查 1 个条件**（例如 $r = 1$）
- 如果这个条件给出有理数且等于目标值（如 $(\ell+1)/2$），其他所有条件自动满足
- 总条件数：$\tau(\ell)$（$\ell$ 的因子个数）

### 4.2 具体例子：$\ell = 77 = 7 \times 11$

**因子分析**：

- $\delta_1 = 1$：$\varphi(1) = 1$
- $\delta_1 = 7$：$\varphi(7) = 6$
- $\delta_1 = 11$：$\varphi(11) = 10$
- $\delta_1 = 77$：$\varphi(77) = 60$

**计算量对比**：

- **原本**：$1 + 6 + 10 + 60 = 77$ 个条件
- **使用 Theorem 3.4**：$4$ 个条件（每个因子 1 个）
- **加速比**：$77 / 4 = 19.25$ 倍

对于更大的 $\ell$，加速比会更显著！

### 4.3 与 Corollary 3.5 的联系

**Corollary 3.5**：向量 $u, v \in \{0,1\}^\ell$ 构成 LP 当且仅当：

$$
PSD(v, \ell) + PSD(u, \ell) = \frac{\ell+1}{2} \quad \forall \ell | \ell
$$

这里 $(\ell+1)/2 \in \mathbb{Q}$，所以 Theorem 3.4 直接适用。这意味着：

- 只需验证 $PSD(v, \delta_2) + PSD(u, \delta_2) = (\ell+1)/2$ 对每个因子 $\delta_1$ 的**一个代表** $r = 1$
- 其他所有 $r \in Z^*_{\delta_1}$ 自动满足

---

## 5. 定理的局限性与扩展方向

### 5.1 局限性

1. **必要条件而非充分条件**：

   - Theorem 3.4 只说明了 PSD 和的对称性
   - 满足这些条件不一定能构造出完整的 Legendre pair
   - 还需要其他约束（如解压缩的可行性）
2. **仅适用于特定频率**：

   - 定理只保证 $r \in Z^*_{\delta_1}$ 的情况
   - 不涉及 $r \notin Z^*_{\delta_1}$ 的频率

   **深入分析**：这是定理的一个关键局限。让我们详细理解频率覆盖范围：

   对于固定的压缩参数 $\delta_1$（其中 $\delta_1 \delta_2 = \ell$），Theorem 3.4 只保证在频率集合：
   $$\mathcal{F}_{\delta_1} = \{k\delta_2 : k \in Z^*_{\delta_1}\}$$
   上的 PSD 和相等。

   根据 Theorem 2.1，这对应原序列在频率 $\{k\delta_2 : k \in Z^*_{\delta_1}\}$ 处的 DFT。

   **关键问题**：这个集合**不包括所有频率** $\{1, 2, \ldots, \ell-1\}$。

   特别地，频率集合 $\mathcal{F}_{\delta_1}$ **不包括** $\ell$ 的因子的倍数（除了与 $\delta_1$ 互质的情况）。

   **具体例子：$\ell = 77 = 7 \times 11$**

   考虑不同的压缩参数：

   - **情况 1**：$\delta_1 = 77, \delta_2 = 1$
     - $Z^*_{77} = \{k : \gcd(k, 77) = 1\}$，大小为 $\varphi(77) = 60$
     - 覆盖频率：$\{1, 2, 3, 4, 5, 6, 8, 9, 10, 12, \ldots\}$（所有与 77 互质的数）
     - **不覆盖**：$\{7, 11, 14, 21, 22, 28, 33, \ldots\}$（7 或 11 的倍数）

   - **情况 2**：$\delta_1 = 11, \delta_2 = 7$
     - $Z^*_{11} = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$，大小为 $\varphi(11) = 10$
     - 覆盖频率：$\{7, 14, 21, 28, 35, 42, 49, 56, 63, 70\}$（7 的倍数，但不是 11 的倍数）
     - **不覆盖**：$\{1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 22, 33, \ldots\}$

   - **情况 3**：$\delta_1 = 7, \delta_2 = 11$
     - $Z^*_7 = \{1, 2, 3, 4, 5, 6\}$，大小为 $\varphi(7) = 6$
     - 覆盖频率：$\{11, 22, 33, 44, 55, 66\}$（11 的倍数，但不是 7 的倍数）
     - **不覆盖**：$\{1, 2, \ldots, 10, 12, 13, 14, \ldots\}$

   **关键观察**：
   - 单个压缩参数无法覆盖所有频率
   - 不同的 $\delta_1$ 覆盖**互补**的频率集合
   - 需要综合所有因子才能覆盖更完整的频率范围

   **为什么论文要对所有因子应用 Theorem 3.4？**

   这正是论文搜索算法的核心策略：
   - 对 $\ell$ 的每个因子 $\delta_1 \in \{1, 7, 11, 77\}$ 都应用 Theorem 3.4
   - 每个因子覆盖不同的频率子集
   - 综合所有因子的检查，可以覆盖更多（但仍不是全部）频率
   - 这提供了一个**必要条件**的快速筛选机制

   **必要条件 vs 充分条件**：
   - **Theorem 3.4（必要条件）**：如果 $(v,u)$ 是 Legendre pair，则必须满足所有因子的 Theorem 3.4 条件
   - **Legendre Pair 定义（充分必要条件）**：要求**所有** $\ell-1$ 个非零频率处 $PSD(v,k) + PSD(u,k) = (\ell+1)/2$
   - **差距**：即使通过所有因子的 Theorem 3.4 检查，仍需验证剩余频率（但数量已大大减少）

   **实际应用**：
   - 第一步：用 Theorem 3.4 快速筛选（检查 $\tau(\ell)$ 个因子）
   - 第二步：对通过筛选的候选，进行完整验证（检查所有 $\ell-1$ 个频率）
   - 这种两阶段策略大大提高了搜索效率
3. **依赖有理性假设**：

   - 如果 $PSD(v, \delta_2) + PSD(u, \delta_2) \notin \mathbb{Q}$，定理不适用
   - 但对于 Legendre pair，这个和总是 $(\ell+1)/2 \in \mathbb{Q}$

### 5.2 可能的改进方向

#### 方向 1: 推广到更一般的序列

**问题**：定理能否推广到非二进制序列或更一般的互补序列？

**思路**：

- 考虑 $\{-1, +1\}$ 序列（Golay pairs）
- 考虑 $q$-ary 序列（$q > 2$）
- 关键：PSD 和的有理性是否仍然成立？

**潜在价值**：扩大定理的适用范围

#### 方向 2: 多因子同时压缩的伽罗瓦理论

**问题**：对于 $\ell = \delta_1 \delta_2 \cdots \delta_n$（多个因子），是否有类似的伽罗瓦对称性？

**思路**：

- 考虑 $\mathbb{Q}(\omega_1, \omega_2, \ldots, \omega_n)$ 的伽罗瓦群
- 利用中国剩余定理：$Z^*_\ell \cong Z^*_{\delta_1} \times Z^*_{\delta_2} \times \cdots \times Z^*_{\delta_n}$
- 研究多维伽罗瓦作用

**潜在价值**：进一步减少计算量，特别是对于高度合数的 $\ell$

#### 方向 3: 有理性条件的放松

**问题**：是否存在比"PSD 和是有理数"更弱的条件，仍能保证某种对称性？

**思路**：

- 考虑 PSD 和属于某个中间域 $\mathbb{Q} \subset K \subset \mathbb{Q}(\omega)$
- 研究 $K$ 的伽罗瓦群的子群作用
- 可能得到部分对称性（减少但不完全消除冗余检查）

**潜在价值**：理论深化，可能发现新的结构

#### 方向 4: 与代数整数环的联系

**问题**：PSD 值作为代数整数有什么性质？

**思路**：

- $PSD(p, \delta_1) \in \mathbb{Z}[\omega]$（分圆整数环）
- 研究其范数、迹等不变量
- 利用代数数论的工具（理想分解、类群等）

**潜在价值**：

- 可能发现 PSD 值的更深层次约束
- 为搜索算法提供新的剪枝条件

#### 方向 5: 计算伽罗瓦群的高效算法

**问题**：如何高效计算和利用伽罗瓦群的结构？

**思路**：

- 对于大的 $\delta_1$，$Z^*_{\delta_1}$ 的结构可能复杂
- 研究快速判定 $r \in Z^*_{\delta_1}$ 的算法
- 利用群的生成元减少计算

**潜在价值**：实际搜索算法的优化

#### 方向 6: 与压缩矩阵理论的统一

**问题**：Theorem 3.4（伽罗瓦理论）与压缩矩阵方法（组合理论）如何统一？

**思路**：

- 压缩矩阵的行列和约束 ↔ 伽罗瓦对称性
- 是否存在更深层次的代数-组合对应？
- 范畴论的视角？

**潜在价值**：

- 理论的统一和简化
- 可能发现新的构造方法

---

## 6. 与论文其他部分的联系

### 6.1 与 Theorem 2.1 的关系

**Theorem 2.1**：关于压缩向量的 DFT 与原向量 DFT 的关系

- 建立了 $\Phi_{\delta_2}(v) = \Phi_p(\delta_1)$ 的对应
- 是 Theorem 3.4 的基础（连接压缩前后的 PSD）

### 6.2 与 Theorem 3.3 的关系

**Theorem 3.3**：关于 DFT 矩阵和同时解压缩的关系

- 提供了矩阵表示的视角
- 与 Theorem 3.4 互补（一个是矩阵，一个是伽罗瓦）

### 6.3 与搜索算法的关系

**Section 4**：递归搜索方法

- Theorem 3.4 用于**验证阶段**
- 大幅减少需要检查的 PSD 条件数
- 使得长度 77 的搜索成为可能

---

## 7. 学习建议

### 7.1 前置知识

要完全理解 Theorem 3.4 的证明，需要：

1. **抽象代数**：

   - 群、环、域的基本概念
   - 域扩张和伽罗瓦理论基础
   - 分圆域的性质
2. **代数数论**：

   - 单位根和分圆多项式
   - 伽罗瓦群的计算
   - 域自同构的性质
3. **组合数学**：

   - 互补序列和 Legendre pair 的定义
   - DFT 和 PSD 的基本性质

### 7.2 推荐学习路径

1. **入门**：先理解定理的**陈述**和**实际意义**（Section 1-2, 4）
2. **应用**：学习如何在搜索算法中使用（Section 6.3）
3. **理论**：深入学习伽罗瓦理论（Section 3）
4. **扩展**：思考改进方向（Section 5.2）

### 7.3 相关文献

- **伽罗瓦理论**：

  - Ian Stewart, "Galois Theory" (4th ed.)
  - 冯克勤等，《代数数论简史》
- **分圆域**：

  - Washington, "Introduction to Cyclotomic Fields"
- **互补序列**：

  - Golay, "Complementary series" (1961)
  - Đoković & Kotsireas, "Compression of periodic complementary sequences" (2015)

---

## 8. 总结

### 8.1 定理的核心价值

**Theorem 3.4** 是 Turner et al. 2021 论文的**理论基石**之一：

1. **理论贡献**：揭示了 Legendre pair 搜索中的深刻代数对称性
2. **计算贡献**：将验证复杂度从 $O(\sum \varphi(\delta_i))$ 降低到 $O(\tau(\ell))$
3. **方法论贡献**：展示了如何用代数数论工具解决组合优化问题

### 8.2 证明的精髓

- **不是**通过直接计算 DFT 或组合论证
- **而是**通过伽罗瓦理论的优雅对称性
- 关键洞察：**有理性 + 域自同构 = 自动对称**

### 8.3 实际意义

- 使得长度 77 的 Legendre pair 搜索成为可能（首次发现）
- 为更长长度（如 85, 115, 145 等）的搜索提供理论基础
- 展示了**代数与组合的深刻联系**

---

## 9. 附录：符号表


| 符号                                        | 含义                                                    |
| ------------------------------------------- | ------------------------------------------------------- |
| $\ell$                                      | 向量长度                                                |
| $v, u$                                      | 长度为$\ell$ 的整数向量                                 |
| $\delta_1, \delta_2$                        | $\ell$ 的因子，$\delta_1 \delta_2 = \ell$               |
| $p, q$                                      | $v, u$ 的 $\delta_1$-模压缩                             |
| $\omega$                                    | $\delta_1$ 次本原单位根，$\omega = e^{2\pi i/\delta_1}$ |
| $PSD(v, \delta_2)$                          | 压缩向量$p$ 在 $\omega$ 处的功率谱密度                  |
| $Z^*_{\delta_1}$                            | 与$\delta_1$ 互质的整数模 $\delta_1$ 的乘法群           |
| $\varphi(\delta_1)$                         | 欧拉函数，$\|Z^*_{\delta_1}\|$                          |
| $\mathbb{Q}(\omega)$                        | 分圆域，包含$\mathbb{Q}$ 和 $\omega$ 的最小域           |
| $\text{Gal}(\mathbb{Q}(\omega)/\mathbb{Q})$ | $\mathbb{Q}(\omega)$ 在 $\mathbb{Q}$ 上的伽罗瓦群       |
| $\sigma_r$                                  | 伽罗瓦自同构，$\sigma_r(\omega) = \omega^r$             |
| $\tau(\ell)$                                | $\ell$ 的因子个数                                       |

---

**文档创建日期**: 2026-01-13
**作者**: Claude Sonnet 4.5（基于 Gemini 2.5 Flash 的分析）
**用途**: 正确理解 Turner et al. 2021 论文中的核心定理
**版本**: 1.0（修正版）
