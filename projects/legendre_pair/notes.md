# Legendre Pair 研究笔记

> 记录研究过程中的技术发现、洞察和思考

**最后更新**: 2026-01-23

---

## 📝 理论洞察

### Compression Matrix 行列独立性定理与几何视角 (2026-01-23)

**核心发现**：
- 在对原序列 $U$ 进行等价类操作（shift + decimation）时，可以保持一个 compression sequence（如列和序列）不变，同时让另一个 compression sequence（如行和序列）遍历其所有等价类
- 当 $\gcd(m, n) = 1$ 时，通过适当的等价类操作可以完整遍历行和序列的所有等价类（shift + decimation 的所有组合）
- 对称性：可以保持行和序列不变，同时让列和序列遍历其等价类

**几何视角 (Structural View)** (2026-01-23):
- 在 CRT 映射下，Compression Matrix 具有极强的**结构稳定性**
- **Shift**：宏观上是行列的**循环位移**，微观上是行列内部的**循环位移**
- **Decimation**：宏观上是行列的 **Decimation**，微观上是行列内部的 **Decimation**
- **同步性 (Synchronicity)**：上述内部操作是**全局一致**的
- 无论如何操作，行和与列和的**值**都不会发生改变，只是位置变了
- CRT 映射的优势：在常规逐行填充下，Shift 会导致元素跨行流动，从而改变行和的值

**关键结论**：
1. **保持列和不变，遍历行和等价类**：
   - Shift 操作：$k = t \cdot m$（$t = 0, 1, \ldots, n-1$）让行和做所有 shift
   - Decimation 操作：$d = 1 + m \cdot k$（满足 $\gcd(d, l) = 1$）让行和做所有 decimation
   - 组合：可以遍历行和序列的所有等价类，同时列和序列完全不变

2. **保持行和不变，遍历列和等价类**（对称情况）：
   - Shift 操作：$k = t \cdot n$（$t = 0, 1, \ldots, m-1$）让列和做所有 shift
   - Decimation 操作：$d = 1 + n \cdot k$（满足 $\gcd(d, l) = 1$）让列和做所有 decimation
   - 组合：可以遍历列和序列的所有等价类，同时行和序列完全不变

**应用意义**：
- 可以固定一个 compression sequence，只搜索另一个 compression sequence 的等价类代表
- 大幅减少搜索空间，避免重复搜索等价的序列
- 为 Partial Sequences Filling 算法提供理论基础

**详细文档**: 见 `notes/compression_matrix_equivalence/compression_matrix_equivalence.md`

### Theorem 3.4 的频率覆盖分析 (2026-01-13)

**核心发现**：
- Theorem 3.4 对单个压缩参数只覆盖部分频率，不能覆盖所有频率
- 不同的 δ₁ 覆盖互补的频率集合

**关键洞察**：
- 对于 ℓ=77，δ₁=77 覆盖 60 个频率（与 77 互质），但不覆盖 7 和 11 的倍数
- 这就是为什么论文要对所有因子应用定理
- Theorem 3.4 是必要条件（快速筛选），不是充分条件（完整验证）

**理论意义**：
- 提供了两阶段验证策略：先用 Theorem 3.4 快速筛选，再完整验证
- 计算复杂度从 O(ℓ) 降低到 O(τ(ℓ))，对于 ℓ=77 有 19 倍加速

**详细分析**: 见 `notes/turner_2021_theorem3.4_correct.md`

---

## 🔬 实验观察

### 待补充

*(记录实验中的异常现象、模式发现等)*

---

## 💻 代码优化与工程进展

### LPS Orbit Search 代码优化 (2026-01-16)

**Step2 性能优化**：
- Step2 kernel 输出改为批量缓冲写出（减少 `std::cout` 逐字符开销）
- `sig2/sig3` 构造由 `std::ostringstream` 改为 `std::to_chars` 追加到 `std::string`
- 维护 `neg_count`，leaf 处拼接序列字符串时精确 `reserve`，并在同一 leaf 复用到 1~2 条签名输出

**Step2 后处理（pipeline）**：
- 新增 `step2-postprocess`：对 `step2-run` 的 shard 输出做 `$2/$3` 抽取、`sort -u`、全局 `sort -m -u`、`comm` 求交集，并过滤 `$2∈common && $3∈common`，最后合并为单一输出文件
- `step2-postprocess` 支持 `--jobs` 并行处理每个 shard 的抽取/排序/过滤（减少线性瓶颈）

**运行入口改进**：
- 新增 `run-all`：一键跑 Step0 → Step1 → complete → Step2 codegen+make → Step2 分片并行 → Step2 后处理合并
- `step2-run`/`run-all` 新增 `--lines-per-shard`：控制每个 shard 里最多包含多少行 `comseq`（分片数量动态增长）；`--jobs` 仍表示最大并行进程数

**详细文档**: 见项目代码仓库的 `LPS.orbit.search.update.md`

---

## 💡 技术技巧

### 待补充

*(记录有用的计算技巧、编程方法等)*

---

## 🤔 待解决的问题

1. **Compression Matrix 索引双射**
   - 问题：二维 DFT 索引值与原序列 DFT 索引值的具体双射关系
   - 重要性：理解压缩方法的数学基础
   - 难度：易

2. **等价类重复问题**
   - 问题：排列内部的等价类重复来源及对应的对称结构
   - 重要性：减少冗余计算
   - 难度：中

3. **Golay Pair 应用**
   - 问题：新方法能否应用到 Golay pair 搜索
   - 重要性：扩展方法的适用范围
   - 难度：中

---

## 📚 文献笔记

### Perera & Kotsireas 2025

**主要贡献**：
- 提出用 PSD 不变量进行频域检查的框架
- 证明了 PAF ⟺ PSD 的等价性（Wiener-Khinchin 定理应用）
- 使用 compression + PSD 剪枝 + DFT 计算的组合方法
- 找到 ℓ=45 和 ℓ=63 的 Legendre pairs

**关键技术**：
- PSD 不变量：|DFT(a)[j]|² + |DFT(b)[j]|² = 2ℓ+2 (j≠0)
- M(ℓ) = (2ℓ+2)I - 2J 的谱分析
- 增量 DFT + 早期剪枝（论文声称用 FFTW，实际不用）

**批判性评价**：
- 论文存在包装过度问题（声称 99% 加速，实际对比基准不明确）
- (ℓ-1)/4 界只是经验观察，不是理论证明
- 真正有价值的是 PSD 不变量框架和频域分析思路
- 工程实现有一定参考价值，理论创新几乎为零

**详细笔记**: `notes/perera_2025_analysis.md`

---

### Turner et al. 2021

**主要贡献**：
- 使用伽罗瓦理论证明 PSD 对称性
- 提出基于压缩的搜索方法
- 找到 ℓ=77 的 Legendre pair

**关键技术**：
- 分圆域 Q(ω) 的自同构
- δ₁-模压缩
- 多因子验证策略

**详细笔记**: `notes/turner_2021_theorem3.4_correct.md`

---

## 🔄 更新日志

- 2026-01-23: 添加 Compression Matrix 几何视角，新增 2D-DFT 搜索完整文档
- 2026-01-21: 添加 Compression Matrix 行列独立性定理
- 2026-01-13: 创建笔记文件，添加 Theorem 3.4 分析