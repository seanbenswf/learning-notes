# 结果章节写作模板 - Results Section Template

#writing #results #template

**最后更新**: 2026-01-17

---

## 📋 目录

1. [黄金结构（四步法）](#黄金结构四步法) - 适用于系统性完整数据
2. [零散数据写作策略](#零散数据写作策略) - 适用于探索性/特定案例研究
3. [标准零件（句式工具箱）](#标准零件句式工具箱)
4. [引导式填空练习](#引导式填空练习示例)
5. [负面结果与对比写法](#负面结果与对比写法备用)

---

## 黄金结构（四步法）


1. **整体概述**：我们做了什么，得到的全局结论。
2. **数据呈现**：引入核心图表，指出关键数据。
3. **重点观察**：从数据中提炼1-2个最值得关注的现象或亮点。
4. **初步解释/意义**：对这些现象给出直接、合理的解释，或其领域意义。

---

## 零散数据写作策略

**适用场景**：探索性研究、特定长度的针对性实验、初步结果

### 核心思路转变

- **从"完整性"转向"代表性"** - 不强调"exhaustively searched all"，而是"we focus on representative cases"
- **从"系统枚举"转向"targeted exploration"** - 强调选择这些长度的理论动机
- **从"数据量"转向"洞察深度"** - 每个案例都要深入分析

### 改写的四步法

#### 1) 研究范围界定（Scope + Motivation）

**目标**：说明为什么选择这些特定的长度/案例

```
We focus on [对象] of specific lengths where [理论原因].
Our computational experiments target lengths v ∈ {ℓ₁, ℓ₂, ...},
selected based on [选择标准：如特殊的数论性质、理论预测等].
```

**关键词**：
- `We focus on` 而非 `We exhaustively enumerate`
- `target` 而非 `search all`
- `selected based on` - 说明选择的合理性

**实际例句**：
```
We focus on Legendre pairs of lengths where ℓ ≡ 1 (mod 4) and ℓ < 100,
as these lengths are predicted by Turyn's construction to have special structure.
Our computational experiments target five representative lengths:
ℓ ∈ {13, 29, 37, 61, 73}.
```

#### 2) 方法验证（Implementation + Feasibility）

**目标**：证明方法的可行性，而非完整性

```
Our algorithm is implemented in [语言/环境].
For length v = ℓ₁, the computation required [时间/资源],
demonstrating the feasibility of our approach for [规模范围].
```

**关键词**：
- `demonstrating the feasibility` - 强调方法可行性
- 给出具体案例的计算成本
- `our approach scales to` - 说明可扩展性

**实际例句**：
```
Our compression-based search algorithm is implemented in C++ with FFTW library.
For length ℓ = 37, the computation required approximately 6 hours on a single core,
demonstrating the feasibility of our approach for prime lengths up to 100.
```

#### 3) 案例深度分析（Case-by-case Insights）

**目标**：逐个案例分析，建立案例间的对比和联系

```
For v = ℓ₁, we found [具体发现].
Notably, [特殊现象或模式].
This observation suggests [理论意义].

In contrast, for v = ℓ₂, [不同的现象].
The difference can be attributed to [数论原因].
```

**关键词**：
- `For v = X` - 逐个案例分析
- `Notably`, `In contrast` - 建立案例间的对比
- `This observation suggests` - 从数据到理论
- `can be attributed to` - 解释差异原因

**实际例句**：
```
For ℓ = 37, our search identified 127 inequivalent Legendre pairs.
Notably, all pairs exhibit the property that their 3-compressions
have identical PAF patterns, suggesting a deeper structural constraint.

In contrast, for ℓ = 61, we found only 8 inequivalent pairs,
and their compression patterns show greater diversity.
The difference can be attributed to the fact that 37 = 3 × 12 + 1
allows richer subgroup structure than 61, which is prime.
```

#### 4) 模式提炼（Patterns + Conjectures）

**目标**：从零散数据中提炼共性，提出理论猜想

```
Across the tested lengths, we observe a consistent pattern: [模式描述].
This pattern aligns with [已知理论/猜想].
Based on these preliminary results, we conjecture that [新猜想].
```

**关键词**：
- `Across the tested lengths` - 从零散数据中提炼共性
- `preliminary results` - 承认数据的探索性
- `we conjecture` - 从数据到理论猜想
- `aligns with` - 与已知理论建立联系

**实际例句**：
```
Across the five tested lengths, we observe a consistent pattern:
all Legendre pairs with ℓ ≡ 1 (mod 4) exhibit non-trivial automorphisms.
This pattern aligns with the theoretical prediction from Turyn's construction.
Based on these preliminary results, we conjecture that this property
holds for all prime lengths of this form.
```

### 完整示例段落

```
We focus on Legendre pairs of prime lengths ℓ where ℓ ≡ 1 (mod 4) and ℓ < 100,
as these lengths are predicted by Turyn's construction to exhibit special symmetry.
Our computational experiments target five representative lengths:
ℓ ∈ {13, 29, 37, 61, 73}, selected to cover a range of prime factorizations
of 2ℓ in the sum-of-squares decomposition.

Our compression-based search algorithm is implemented in C++ with FFTW library.
For length ℓ = 37, the computation required approximately 6 hours on a single core,
demonstrating the feasibility of our approach for prime lengths up to 100.

For ℓ = 37, our search identified 127 inequivalent Legendre pairs.
Notably, all pairs exhibit the property that their 3-compressions
have identical PAF patterns at shifts s ≡ 0 (mod 3).
In contrast, for ℓ = 61, we found only 8 inequivalent pairs,
and their compression patterns show greater diversity.
The difference can be attributed to the richer subgroup structure
available when ℓ - 1 has small prime factors.

Across the five tested lengths, we observe a consistent pattern:
the number of inequivalent pairs decreases as ℓ increases,
with the ratio approximately following ℓ^(-1.5).
This pattern aligns with heuristic predictions from random matrix theory.
Based on these preliminary results, we conjecture that Legendre pairs
become increasingly sparse for large prime lengths.
```

---

## 标准零件（句式工具箱）

### 1) 整体概述句
> Our experimental setup/algorithm is implemented in [语言/平台]. The complete results/data are available at [链接]. In summary, we successfully [完成的核心任务].

### 2) 数据引导句
> The performance/result of [你的方法] is summarized in **Table/Figure X**. As shown, [1-2个宏观数据点，如总时间、关键数量].

### 3) 重点观察句
> A key finding is that ...  
> Interestingly/Notably/Surprisingly, ...  
> In contrast to [其他情况], we observe that ...

### 4) 初步解释句
> This phenomenon can be explained by/attributed to ...  
> This is because ...  
> This result aligns with/confirms the theoretical prediction that ...

---

## 引导式填空练习（示例）

假设核心结果："使用压缩矩阵，将长度 115 的搜索空间从 2^60 减少到 2^40"。

> (1. 整体概述) Our proposed compression matrix framework has been implemented and tested extensively. [填写实现环境与总体成就：如 In summary, it enables the first exhaustive search of Legendre pairs for length 115.]
>
> (2. 数据引导) The efficacy of our approach is quantified in **Table 1**. As shown, for the previously intractable case of length 115, the search space is reduced from [原始规模] to [优化后规模].
>
> (3. 重点观察) A key observation is that this reduction is not uniform; for sequences with more composite lengths, the space reduction factor is even greater, reaching up to [最大优化倍数].
>
> (4. 初步解释) This variance can be directly explained by the richer subgroup-orbit structure available in composite numbers, which our compression matrix can more fully exploit to impose constraints.

---

## 与文献对比写法

**适用场景**：验证结果、指出差异、展示改进

### 三种对比情况

#### 1) 确认一致（Validation）

**目标**：建立可信度，证明方法正确性

```
Our results for [范围] are identical to those reported by [作者] [引用].
For the lengths v ≤ X, our counts match their counts for all cases.
```

**实际例句**：
```
Our algorithms reached an exhaustive classification for lengths v ≤ 72,
significantly extending the recent classification for lengths v ≤ 34
by Crnković et al. [12].
For the lengths v ≤ 34, our results are identical to their reported results.
```

**关键词**：
- `are identical to` - 强调完全一致
- `match their counts` - 数量级验证
- `significantly extending` - 在一致的基础上展示扩展

#### 2) 澄清差异（Discrepancy Resolution）

**目标**：专业地指出差异，给出合理解释

```
[作者] reported [数值A] for [案例],
while our exhaustive search found [数值B].
We contacted the authors, and [解决方案/解释].
The source of [差异] appears to be [原因：misprint / non-exhaustive search / etc.].
```

**实际例句**：
```
For PG(34), their non-exhaustive search found 256 equivalence classes
(117 fewer than our search).
Surprisingly, for PG(40) they reported finding 9301 equivalence classes
(20 classes more than our search).
We contacted the authors, and they provided us with representatives
of 368 equivalence classes for PG(40), all of which were present in our enumeration.
The source of the 9301 count appears to simply be a misprint.
```

**关键词**：
- `while our exhaustive search found` - 对比自己的完整结果
- `We contacted the authors` - 展示严谨的验证过程
- `appears to be` - 委婉地指出可能的错误
- 用具体数字对比（256 vs 373, 9301 vs 9281）

#### 3) 展示改进（Performance Comparison）

**目标**：突出自己方法的优势

```
Previous work by [作者] achieved [结果A] using [方法A].
In comparison, our approach achieves [结果B],
representing a [改进程度] improvement.
This improvement is attributed to [技术创新点].
```

**实际例句**：
```
Previous work by Crnković et al. noted that enumeration for length 40
was out of reach with current methods.
In comparison, our multi-level compression method completed the length 40 search
in less than a day of computation time,
and successfully extended the enumeration to length 72.
This improvement is attributed to our novel multi-level compression technique
that dramatically reduces the search space for composite lengths.
```

**关键词**：
- `Previous work noted that X was out of reach` - 指出前人的局限
- `In comparison, our approach` - 建立对比
- `This improvement is attributed to` - 解释改进原因

### 对比段落的组织结构

**推荐顺序**：
1. 先说明自己的成就范围
2. 引用相关文献的工作范围
3. 确认一致的部分（建立可信度）
4. 指出扩展或改进的部分
5. 如有差异，专业地澄清

**完整示例**：
```
Our algorithms reached an exhaustive classification for lengths v ≤ 72,
significantly extending the recent classification of periodic Golay pairs
for lengths v ≤ 34 by Crnković, Danilović, Egan, and Švob [12].
For the lengths v ≤ 34, our results are identical to their reported results.

Balonin and Ðoković [11] give results for exhaustive searches
in all lengths v ≤ 26, and also report some counts for v ∈ {32, 34, 40}.
By personal communication, we were informed that the searches with v ≤ 32
were exhaustive and the searches with v > 32 were not exhaustive.
Indeed, our counts match their counts for all lengths v ≤ 32.

For PG(34), their non-exhaustive search found 256 equivalence classes
(117 fewer than our search), but surprisingly for PG(40) they reported
finding 9301 equivalence classes (20 classes more than our search).
We contacted the authors, and they provided us with representatives
of 368 equivalence classes for PG(40) and all of these were present
in our enumeration. The source of the 9301 count for PG(40) is unclear
and appears to simply be a misprint.
```

---

## 负面结果与特殊情况

- **报告负面结果**：Despite the significant reduction, our exhaustive search for [目标X] yielded no solutions, which strongly suggests their non-existence under the given constraints.
- **部分成功**：While we successfully found [结果A], attempts to extend the method to [情况B] were unsuccessful due to [技术限制].
- **意外发现**：Interestingly, we discovered [意外现象], which was not anticipated by existing theory.

---

## 快速检查清单

- [ ] 有清晰的四步结构（概述→数据→观察→解释）
- [ ] 关键数据点与图表引用准确（Table/Figure X）
- [ ] 至少 1 条可验证的重点观察（现象/亮点）
- [ ] 解释具备因果与理论关联（explained by / aligns with）
- [ ] 与既有结果的对比与一致性说明

---

## 使用建议

- 疲劳时优先使用此模板，先填空再优化措辞。
- 将最终段落交叉链接到项目笔记与数据源。
- 在提交前对照“自我检验清单”和 [学术说服力工具箱](academic_persuasion_toolkit.md)。