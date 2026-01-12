# 结果章节写作模板 - Results Section Template

#writing #results #template

**最后更新**: 2026-01-11

---

## 黄金结构（四步法）

1. **整体概述**：我们做了什么，得到的全局结论。
2. **数据呈现**：引入核心图表，指出关键数据。
3. **重点观察**：从数据中提炼1-2个最值得关注的现象或亮点。
4. **初步解释/意义**：对这些现象给出直接、合理的解释，或其领域意义。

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

## 负面结果与对比写法（备用）

- **确认一致**：Our results for [案例A] are fully consistent with those reported in [文献].
- **澄清差异**：A discrepancy appears in [案例B], where [他人结果] differs from our count. We have verified our enumeration exhaustively, and suggest this may be due to [可能原因：misprint / non-exhaustive search].
- **报告负面结果**：Despite the significant reduction, our exhaustive search for [目标X] yielded no solutions, which strongly suggests their non-existence under the given constraints.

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