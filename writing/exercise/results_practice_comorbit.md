# Results 写作练习 - ComOrbit Project

**练习日期**: 2026-01-19  
**练习目标**: 运用 Results 四步法写作完整的结果段落

---

## 实验数据摘要

### 核心信息
- **方法**: COMLPS Pipeline（结合了 union-of-orbits 和 compression matrix）
- **实现**: C++ using H3I servers of Beihang University
- **测试范围**: 长度 15-99 中所有非素数的奇数长度且非平方数（共 20 个长度）
- **子群搜索**: 对每个长度的所有子群进行搜索

### 关键发现
1. 成功重构了所有已知长度的在子群轨道并空间中的 Legendre pair
2. 新发现了 **长度 91 和 93** 的新 DFT1 序列 Legendre pair（之前已搜到但未搜全）
3. 在 20 个长度中仅有 7 个长度搜到了 LPS，且大部分子群是没有 LP 的
4. 最长长度 **99** 运行了 **3000 分钟**
5. 长度 **93** 的一个子群找到了 **130 个非等价 LPs**
6. 发现了子群存在 LPs 的一种 pattern，基于此指导开展了长度 169 的搜索并发现了该 open length 下的 LPs

### 与文献对比
- 与 Turner et al. (2021) 的结果在已知长度上完全一致
- 在部分子群找到了更多的 LPs（比文献更全面）

---

## 练习任务

请运用 **Results 四步法**，将上述数据组织成一个完整的结果段落（150-200 词）：

### 步骤 1: 整体概述（2-3 句）
**模板参考**：
```
Our [方法/算法] is implemented in [环境/语言].
Our computations [核心成就的动词] all [范围].
```

**你的任务**：
- 说明实现环境（C++ using H3I servers of Beihang University）
- 说明总体成就（成功重构已知结果，发现新的 LPS）
- 强调方法的可行性（通过长度 99 的长时间运行证明）

---

### 步骤 2: 数据呈现（2-3 句）
**模板参考**：
```
The [性能/结果] is provided in Table/Figure X.
As shown in Table X, [1-2个关键数据点].
```

**你的任务**：
- 引用 Table 1（假设包含运行时间和非等价 LPS 个数）
- 指出 1-2 个关键数据点（例如：长度 99 的 3000 分钟，长度 93 的 130 个 LPs）
- 用 "Notably" 或 "For example" 强调重要发现

---

### 步骤 3: 重点观察（2-3 句）
**模板参考**：
```
Notably, [特殊案例或对比].
For example, [具体数字对比], showing [改进程度].
```

**你的任务**：
- 使用 "Notably" 指出 20 个长度中只有 7 个有 LPS
- 对比不同长度的表现（例如：93 的丰富 vs 大部分长度的空缺）
- 使用 "In contrast" 建立对比关系

---

### 步骤 4: 初步解释（2-3 句）
**模板参考**：
```
This [现象] can be explained by [机制或原因].
The likely reason is [理论联系].
```

**你的任务**：
- 用 "This observation suggests" 或 "can be attributed to" 解释为什么某些长度/子群有 LPs 而其他没有
- 提到发现了某种 pattern（不透露具体细节）
- 说明这个 pattern 如何指导了长度 169 的搜索并取得成功

---

## 写作提示

### 必须使用的句式模板
1. `Our [method] is implemented in [environment]`
2. `As shown in Table 1, ...`
3. `Notably, ...`
4. `This observation suggests ...` 或 `can be attributed to ...`

### 关键数字
- **20 个长度**（测试范围）
- **7 个长度**（找到 LPS）
- **3000 分钟**（长度 99）
- **130 个 LPs**（长度 93）
- **91 和 93**（新发现）
- **169**（基于 pattern 搜索的 open length）

### 与文献对比
- 提到 Turner et al. (2021)
- 使用 "are identical to" 或 "matches" 说明一致性
- 使用 "extends" 或 "found additional" 说明扩展

---

## 开始写作

请在下方写出你的完整段落：

---

Our ComOrbit method is implemented in C++ using H3I servers of Beihang University. We searched for Legendre pairs in all subgroup space across 20 odd lengths less than 100 that are neither prime nor perfect squares  Our computations reconstructed all known Legendre pairs from the literature, and discovered new Legendre pair at length 91 and 93. The length which subgroup space has Legendre pair is provided in Table 1. Notably, only 7 length contain Legendre pairs in their subgroup space. Therefore, this demonstrates that the union-of-orbits approach requires careful selection of lengths. In the computation, the search of length 95 required approximately 50 hours, which is the longest case but no legendre pair is found. In contrast, there are 130 non-equivalent Legendre pairs in all subgroup space of length 93. This result is significantly larger than for other lengths. The reason is likely that there are many subgroups of order 3 in this length. We also identified the pattern of subgroup which is more likely to contain Legendre pair. Guided by this pattern, we conducted a targeted search of length 169 and successfully discovered a Legendre pair after 2000 hours of computation. This discovery removes 169 from the list of open lengths below 200, which now contains only nine values: 115, 145, 159, 161, 175, 177, 185, 187, 195.