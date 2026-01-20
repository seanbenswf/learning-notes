# 115长 Legendre 对搜索：高性能算法技术规范

**版本**: 1.0 (2026-01-14)
**目标**: 实现对 $N=115$ 长度 Legendre 对空间的极致去重穷举搜索。

---

## 1. 算法分层架构 (Hierarchical Architecture)

搜索过程分为四个核心阶段，每一层都旨在通过代数约束大幅削减下一层的计算量。

### Level 1: 行压缩等价类预处理 (Row-Compression Pruning)
- **输入**: $N=115$。选择 $n=5, m=23$ 的 5-compression。
- **操作**: 
    1. 枚举所有长度为 5、元素和为 $\pm 1$ 的 $\pm 1$ 序列。
    2. 计算其在 $\mathbb{Z}_5$ 上的 PSD 值。
    3. 构建 **行压缩配对表**: 存储所有满足 $PSD_A(k) + PSD_B(k) \approx \text{const}$ 条件的行压缩序列对。
- **去重**: 仅保留行压缩序列的规范代表元（Canonical Row Compression），消除 10 倍冗余。

### Level 2: 多重集组合搜索 (Multiset Composition)
- **操作**: 基于 Level 1 的结果，确定 23 列中每一列的“行类型”。
- **约束**: 利用 $k=23$ 处的 DFT 退化性质（即行 DFT 的直接加和），验证 $PSD(23)$ 是否满足 Legendre 条件。
- **复杂度**: 这是一个多重集排列问题，规模约为 $10^8$，完全可控。

### Level 3: 排列与 Canonical 判重 (Permutation & Orbit Pruning)
- **操作**: 枚举 23 列的排列顺序。
- **去重 (核心)**: 
    - **组内去重**: 使用“首次命中”原则。一旦当前分支生成的第一个完整候选序列的 Canonical Hash 已被处理，则跳过整个分支。
    - **Canonical 计算**: 
        1. 针对 $N=115$ 预计算 88 个 Decimation 算子。
        2. 使用 **PSD 指纹预筛选**：通过比较 PSD 的字典序快速锁定 Decimation 因子。
        3. 在时域内通过 **Booth 算法** 快速计算 Shift + Negation 的最小表示。

### Level 4: 最终 PSD(1) 验证 (Final Verification)
- **操作**: 仅对通过去重筛选的唯一等价类代表元计算 $k=1$ 处的 $PSD$。
- **精度**: 使用 `__float128` 或延迟舍入的符号计算，确保不会因浮点误差漏掉合法解。

---

## 2. 高性能 Canonical Hash 算法

为了应对 115 长搜索中的海量候选，Canonical 计算必须优化：

### 算法步骤：
1. **输入**: 序列 $A$。
2. **频率域过滤**:
    - 计算 $PSD_A = \{|\hat{A}_k|^2\}_{k \in \{1, 5, 23\}}$。
    - 遍历 88 个 $d \in \mathbb{Z}_{115}^\times$，找到使 $PSD_{D_d(A)}$ 字典序最小的 $d$。
3. **时域收缩**:
    - 应用选定的 $d$ 得到序列 $A'$。
    - 比较 $A'$ 与 $-A'$，取较小者。
    - 使用 **最小表示法 (Lexicographical Smallest Shift)** 在 $O(N)$ 时间内找到循环平移的最优解。
4. **输出**: 115 位二进制压缩后的 Hash 值。

---

## 3. 并行化与存储优化

### 3.1 任务分发
- 以 **行压缩序列对 (Row-Compression Pairs)** 为单位进行任务划分。
- 每个工作节点负责一个或多个“组”的完整搜索。

### 3.2 判重容器 (Deduplication Store)
- 使用 **布隆过滤器 (Bloom Filter)** 进行一级快速查重，减少对 Redis 或哈希表的访问压力。
- 二级存储使用分布式的 **LRU Cache + Persistent KV Store**（如 RocksDB）保存已搜索过的 128-bit Canonical Hash。

---

## 4. 实验预期与指标

- **搜索深度**: 23 列。
- **预期重复率**: 在未做 Level 3 去重前，每个等价类预期出现 50~100 次。
- **目标**: 将 65 长实验中出现的 1TB 输出量，在 115 长下压缩至 **GB 级别**（仅保留唯一解）。

---
*Created for the 115-length Legendre Pair Search Project.*
