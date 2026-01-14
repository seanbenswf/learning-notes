# 逻辑跳跃诊断与修复案例集

#writing #toolkit #deep-dive #case-study

**最后更新**: 2026-01-14

---

## 使用说明

本文档收集真实写作中的逻辑跳跃问题及其修复方案，作为实战参考。每个案例包含：
- 问题诊断
- 跳跃点分析
- 多个改进方案
- 推荐方案及理由

---

## 案例 1：从定义例子到等价关系的跳跃

### 原始文本

```latex
For example, $U_* = [1,-1, *, *]$ is a partial sequence with $\supp(U_{*}) = \{0,1\}$.
The equivalent relation of partial sequence is inherited by the complete sequences.
```

### 问题诊断

**跳跃点**:
- 第一句：给出 partial sequence 的具体例子
- 第二句：突然开始讨论等价关系

**为什么是跳跃**:
1. 从"例子"直接跳到"等价关系"，缺少过渡
2. 读者会想：为什么突然讨论等价关系？这和前面的定义有什么关系？
3. 缺少动机：等价关系对 partial sequence 为什么重要？

**逻辑链条断裂**:
```
定义 → 直觉解释 → 例子 → [断裂] → 等价关系
                              ↑
                        缺少过渡句
```

### 改进方案

#### 方案 1：添加动机句（推荐）

```latex
For example, $U_* = [1,-1, *, *]$ is a partial sequence with $\supp(U_{*}) = \{0,1\}$.

Since our goal is to search at the level of equivalence classes,
we need to understand how equivalence relations behave for partial sequences.
Specifically, the equivalence relation naturally extends from complete
sequences to partial sequences.
```

**改进点**:
- "Since our goal is..." 回扣前文的搜索动机
- "we need to understand..." 说明为什么要讨论等价关系
- "Specifically" 引出形式化描述
- 建立清晰的因果链：目标（等价类搜索）→ 需求（理解等价关系）→ 结论（关系扩展）

**使用的衔接技巧**:
- `Since` - 回扣前文动机
- `we need to` - 建立必要性
- `Specifically` - 引出形式化描述

---

#### 方案 2：从例子过渡

```latex
For example, $U_* = [1,-1, *, *]$ is a partial sequence with $\supp(U_{*}) = \{0,1\}$.

A natural question arises: if two complete sequences are equivalent,
are the corresponding partial sequences also equivalent?
The answer is yes—the equivalence relation extends from complete
sequences to partial sequences.
```

**改进点**:
- "A natural question arises" 引出读者可能的疑问
- 用问答形式建立过渡
- "extends from... to..." 方向清晰

**使用的衔接技巧**:
- 问答式过渡（引出自然疑问）
- `The answer is yes` - 直接回答
- `extends from... to...` - 方向性表述

---

#### 方案 3：强调重要性

```latex
For example, $U_* = [1,-1, *, *]$ is a partial sequence with $\supp(U_{*}) = \{0,1\}$.

To enable equivalence-class-level search, a key property must hold:
the equivalence relation must be preserved when we restrict sequences
to partial sequences. Formally, the equivalence relation extends from
complete sequences to partial sequences.
```

**改进点**:
- "To enable..." 明确目标
- "a key property must hold" 强调重要性
- "Formally" 引出形式化描述

**使用的衔接技巧**:
- `To enable` - 目标导向
- `a key property must hold` - 强调必要性
- `Formally` - 引出形式化定义

---

### 推荐方案

**方案 1** 最适合，原因：
1. **简洁直接** - 不啰嗦，不过度解释
2. **动机明确** - 回扣前文的等价类层面搜索目标
3. **因果清晰** - 使用 "Since... we need to..." 建立清晰的因果关系
4. **自然流畅** - 读者不会感到突兀

### 通用模式提取

**从定义/例子到性质讨论的过渡模板**:

```
[定义或例子]

Since [回扣前文目标/动机],
we need to [说明为什么需要讨论这个性质].
[衔接词], [性质的形式化描述].
```

**适用场景**:
- 介绍完概念后，需要讨论其性质
- 从具体例子过渡到抽象性质
- 需要建立"为什么要讨论这个"的动机

---

## 案例 2：（待补充）

（未来可以继续添加更多实战案例）

---

## 诊断清单

当你写完一段话后，运行以下检查：

### 1. 逻辑链条完整性
- [ ] 每两个句子之间的逻辑关系是否清晰？
- [ ] 是否有突然转换话题的地方？
- [ ] 读者是否需要"猜测"你为什么要讨论这个？

### 2. 动机显化
- [ ] 引入新概念/性质时，是否说明了"为什么"？
- [ ] 是否回扣了前文的目标或问题？
- [ ] 读者是否能理解这个讨论的必要性？

### 3. 过渡句存在性
- [ ] 从例子到性质，是否有过渡句？
- [ ] 从定义到应用，是否有过渡句？
- [ ] 从问题到解决方案，是否有过渡句？

### 4. 衔接词使用
- [ ] 是否使用了明确的衔接词？
- [ ] 衔接词是否准确表达了逻辑关系？
- [ ] 是否过度依赖隐含的逻辑关系？

---

## 修复策略

### 策略 1：添加动机句
**何时使用**: 引入新概念或性质时
**模板**: `Since [目标], we need to [说明必要性].`

### 策略 2：问答式过渡
**何时使用**: 从具体到抽象，或引出自然疑问时
**模板**: `A natural question arises: [问题]? The answer is [回答].`

### 策略 3：强调重要性
**何时使用**: 引入关键性质或定理时
**模板**: `To [目标], a key property must hold: [性质].`

### 策略 4：回扣前文
**何时使用**: 需要建立与前文的联系时
**模板**: `Recall that [前文内容]. This motivates [当前讨论].`

---

## 相关资源

- [学术说服力工具箱](../academic_persuasion_toolkit.md) - 核心句式和模板
- [因果 vs 递进辨析](causality_vs_addition.md) - 衔接词使用详解
- [今日训练计划](../daily_plan_2026-01-14.md) - 逻辑衔接专项训练

---

**记住**: 逻辑跳跃是学术写作中最常见的问题之一。每次写完一段话，都要问自己：读者能跟上我的思路吗？如果不能，就需要添加过渡句。
