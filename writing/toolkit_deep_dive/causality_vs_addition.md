# 因果 vs 递进：常见混淆辨析

#writing #toolkit #deep-dive

**最后更新**: 2026-01-14

---

## 核心区别

**因果关系（Causality）**: A → B（A 导致 B）
- 前句是**原因**，后句是**结果**
- 逻辑链条：如果没有 A，就不会有 B

**递进关系（Addition）**: A + B（A 和 B 并列）
- 前句和后句是**平行**的信息
- 信息叠加：B 补充或加强 A，但不是 A 的结果

---

## 对比例句

### 例子 1：Compression Matrix

**因果（Consequently）**:
```
The compression matrix encodes both orbit symmetries and block structure.
Consequently, we can pre-filter invalid combinations before enumeration.
```
- 逻辑：**因为**矩阵编码了对称性，**所以**我们能预过滤
- 测试：如果矩阵不编码对称性，我们就不能预过滤

**递进（Moreover）**:
```
The compression matrix encodes both orbit symmetries and block structure.
Moreover, it provides a compact representation that reduces memory usage.
```
- 逻辑：矩阵编码对称性（信息1），**并且**还减少内存（信息2）
- 测试：即使矩阵不编码对称性，它仍然可以减少内存

### 例子 2：Charm Bracelet Class

**因果（Consequently）**:
```
Each charm bracelet class contains 300,540,195 sequences,
but only 323,396 distinct classes exist.
Consequently, a naive search will repeatedly explore equivalent sequences.
```
- 逻辑：**因为**存在大量等价序列，**所以**会重复搜索
- 这是推导关系：前面的数据 → 后面的结论

**如果改成递进（Moreover）就错了**:
```
Each charm bracelet class contains 300,540,195 sequences.
Moreover, a naive search will repeatedly explore equivalent sequences. ✗
```
- 问题：重复搜索不是"额外的信息"，而是前面数据的**后果**

### 例子 3：算法优点

**递进（Moreover）**:
```
Our method reduces the search space by 99%.
Moreover, it maintains completeness guarantees.
```
- 逻辑：方法快（优点1），**并且**还完备（优点2）
- 这是两个独立的优点，不是因果关系

**如果改成因果（Consequently）就错了**:
```
Our method reduces the search space by 99%.
Consequently, it maintains completeness guarantees. ✗
```
- 问题：搜索空间缩减不会**导致**完备性

---

## 判断技巧

### 测试 1：反向推理
- **因果**: 能说"因为 A，所以 B" → 用 Consequently
- **递进**: 不能说"因为 A，所以 B" → 用 Moreover

### 测试 2：独立性
- **因果**: B 依赖于 A，没有 A 就没有 B
- **递进**: B 独立于 A，即使没有 A，B 仍然成立

### 测试 3：替换测试
- 能替换成 "This enables/allows/leads to" → 因果
- 能替换成 "In addition/Also" → 递进

---

## 常见错误

### 错误 1：列举优点时用因果

**错误写法**:
```
Our algorithm is fast. Consequently, it is memory-efficient. ✗
```
- 问题：快不会导致省内存，这是两个独立的优点
- 正确：`Moreover, it is memory-efficient.`

### 错误 2：推导结论时用递进

**错误写法**:
```
The matrix is sparse. Moreover, we can use sparse solvers. ✗
```
- 问题：能用稀疏求解器是稀疏性的结果，不是并列信息
- 正确：`Consequently, we can use sparse solvers.`

### 错误 3：混淆"补充信息"和"推导结果"

**错误写法**:
```
The algorithm has O(n log n) complexity.
Consequently, it is suitable for real-time applications. ✗
```
- 问题：复杂度低不直接导致适合实时应用（还需要考虑常数因子、内存等）
- 正确：`This makes it suitable for real-time applications.`（更谨慎的表述）

---

## 实战练习

### 练习 1：判断关系

判断以下句子应该用因果还是递进：

1. "The subgroup has order 4. ___, it contains exactly 3 non-identity elements."
2. "Our method is deterministic. ___, it produces reproducible results."
3. "The algorithm is parallelizable. ___, it scales well on multi-core systems."

**答案**:
1. 因果（Consequently）- 阶数4直接推导出3个非单位元
2. 因果（Consequently）- 确定性导致可重复
3. 因果（Consequently）- 可并行化导致扩展性好

### 练习 2：改错

找出以下句子的错误并改正：

1. "The matrix is symmetric. Moreover, we can use eigenvalue decomposition."
2. "Our approach reduces memory usage. Consequently, it is easy to implement."

**答案**:
1. 错误：应该用因果（Consequently），因为对称性是能用特征值分解的前提
2. 错误：应该用递进（Moreover），因为省内存和易实现是两个独立的优点

---

## 快速参考卡

| 场景 | 正确用法 | 错误用法 |
|------|---------|---------|
| 列举优点 | Moreover | Consequently |
| 推导结论 | Consequently | Moreover |
| 补充信息 | Moreover | Consequently |
| 因果推理 | Consequently | Moreover |

---

## 相关资源

- [学术说服力工具箱](../academic_persuasion_toolkit.md) - 核心句式和模板
- [今日训练计划](../daily_plan_2026-01-14.md) - 逻辑衔接专项训练

---

**记住**: 每次用衔接词前问自己：后句是前句的**结果**还是**补充**？这个简单的问题能帮你避免90%的错误。
