# 改进自查工具箱 - Revision Self-Check Toolkit

#writing #revision #self-check #quality-control

---

> **核心价值**: 将初稿打磨成精品的系统化检查工具  
> **使用时机**: 写完初稿后、提交前、收到反馈前  
> **最后更新**: 2026-01-19

---

## 📖 目录

1. [语法与拼写检查](#一语法与拼写检查)
2. [逻辑与结构检查](#二逻辑与结构检查)
3. [表达与风格检查](#三表达与风格检查)
4. [数据一致性检查](#四数据一致性检查)
5. [常见错误库](#五常见错误库)
6. [快速检查流程](#六快速检查流程)

---

## 一、 语法与拼写检查

### 1.1 时态一致性

**Results 章节：统一过去时**

✅ **正确**：
```
We searched for Legendre pairs in all subgroup spaces.
Our computations reconstructed all known Legendre pairs.
The search required approximately 50 hours.
```

❌ **错误**：
```
We search for Legendre pairs... (现在时)
Our computation reconstructs... (现在时)
The search requires... (现在时)
```

**检查清单**：
- [ ] 检查每个动词是否为过去时
- [ ] 特别注意常用动词：search, find, discover, compute, implement, test, show, reveal
- [ ] 统一全文时态，不要混用

**Method 章节：一般现在时或过去时（全文统一）**

选择一种时态并保持一致：
- 现在时：描述方法原理
- 过去时：描述具体实现

---

### 1.2 单复数一致性

**名词单复数检查**

✅ **正确**：
```
We discovered new Legendre pairs. (复数)
We found a Legendre pair. (单数)
Only 7 lengths contain Legendre pairs. (复数)
```

❌ **错误**：
```
We discovered new Legendre pair. (应该是复数)
Only 7 length contain Legendre pair. (都应该是复数)
```

**检查清单**：
- [ ] 可数名词根据上下文确定单复数
- [ ] 主谓一致（主语复数 → 谓语动词复数）
- [ ] 专有名词复数：Legendre pairs, Golay pairs, DFT1 sequences

**冠词使用检查**

✅ **正确**：
```
in a subgroup space (单数，加冠词)
in subgroup spaces (复数，不加冠词)
```

❌ **错误**：
```
in subgroup space (缺少冠词)
in a subgroup spaces (矛盾)
```

---

### 1.3 大小写一致性

**专有名词检查**

✅ **正确**：
```
Legendre pairs (Legendre 首字母大写)
DFT1 sequences
FFTW library
Table 1, Figure 2
```

❌ **错误**：
```
legendre pairs (应首字母大写)
dft1 sequences (应首字母大写)
table 1 (应首字母大写)
```

**检查清单**：
- [ ] Legendre pairs (首字母 L 大写)
- [ ] Golay pairs (首字母 G 大写)
- [ ] DFT1, FFTW, C++, MATLAB (全大写或首字母大写)
- [ ] Table 1, Figure 2, Section 3 (首字母大写)

---

### 1.4 拼写与格式错误

**常见拼写错误**

```
separate (不是 seperate)
necessary (不是 neccessary)
occurred (不是 occured)
algorithm (不是 algoritm)
```

**格式错误检查**

✅ **正确**：
```
lengths less than 100 (有空格)
```

❌ **错误**：
```
lengthsless than 100 (缺少空格)
```

**检查清单**：
- [ ] 使用拼写检查工具
- [ ] 检查空格和标点
- [ ] 检查数字和单位之间是否有空格

---

## 二、 逻辑与结构检查

### 2.1 逻辑连贯性

**句间衔接检查**

✅ **正确**：
```
Therefore, this demonstrates that the approach requires careful selection.
This observation suggests that subgroup structure plays a key role.
Consequently, we focused on lengths with specific properties.
```

❌ **错误**：
```
Only 7 lengths contain Legendre pairs. The union-of-orbits approach requires careful selection. (缺少过渡)
```

**检查清单**：
- [ ] 每段开头用连接词承接上文
- [ ] 常用连接词：Therefore, Consequently, Thus, In contrast, Notably
- [ ] 避免逻辑跳跃

**因果链条检查**

✅ **正确**：
```
The abundance can be attributed to the specific subgroup structure.
This result aligns with the theoretical prediction.
The improvement is due to our novel compression technique.
```

❌ **错误**：
```
There are 130 Legendre pairs in length 93. (只陈述现象，没有原因)
```

**检查清单**：
- [ ] 每个现象是否有解释？
- [ ] 使用 "can be attributed to", "due to", "because of" 明确因果关系
- [ ] 避免读者"猜测"逻辑

---

### 2.2 四步法结构检查（Results 章节）

**标准结构**：
1. 整体概述（Implementation + Achievement）
2. 数据呈现（Tables + Key Numbers）
3. 重点观察（Specific Cases + Comparisons）
4. 初步解释（Why + Implications）

**检查清单**：
- [ ] 第1步：是否说明了实现环境和总体成就？
- [ ] 第2步：是否引用了 Table/Figure 并指出关键数据？
- [ ] 第3步：是否使用了 "Notably", "In contrast" 突出重点观察？
- [ ] 第4步：是否给出了初步解释或理论联系？

---

### 2.3 段落结构检查

**段落完整性**

✅ **正确的段落**：
```
第1句：主题句（概括段落内容）
第2-3句：支持细节
第4句：总结或过渡到下一段
```

**检查清单**：
- [ ] 每个段落是否有明确的主题句？
- [ ] 段落内部句子是否有逻辑递进？
- [ ] 段落之间是否有过渡？

---

## 三、 表达与风格检查

### 3.1 动词升级检查

**弱动词 → 强动词**

❌ **弱动词**：
```
Our method is useful for reducing search space. (is useful)
Our approach helps to find more solutions. (helps)
This makes the algorithm faster. (makes)
```

✅ **强动词**：
```
Our method **reduces** the search space significantly.
Our approach **enables** the discovery of additional solutions.
This **accelerates** the algorithm.
```

**检查清单**：
- [ ] 避免 "is useful", "is good", "is effective"
- [ ] 替换为具体动词：enables, reduces, accelerates, transforms, facilitates
- [ ] 检查 "helps to", "makes it" 等弱表达

---

### 3.2 句式多样性检查

**避免重复句式**

❌ **重复句式**：
```
We found X. We found Y. We found Z.
```

✅ **多样化句式**：
```
We discovered X, while Y and Z emerged from our analysis.
Notably, X was found alongside Y and Z.
Our search revealed X, Y, and Z.
```

**检查清单**：
- [ ] 检查是否连续使用相同句式开头（如 "We found...", "This shows..."）
- [ ] 尝试使用不同的主语和动词
- [ ] 适度使用被动语态（不滥用）

---

### 3.3 精准表达检查

**模糊 vs 精准**

❌ **模糊表达**：
```
The result is larger. (多大？)
This is a good improvement. (多好？)
Many subgroups. (多少？)
```

✅ **精准表达**：
```
The result is 3.5 times larger.
This represents a 78% improvement.
130 subgroups.
```

**检查清单**：
- [ ] 避免 "large", "small", "many", "few" 等模糊词
- [ ] 使用具体数字和比例
- [ ] 用 "approximately" 估计时给出上下限

---

### 3.4 专业术语一致性

✅ **正确**：
```
Legendre pairs (全文一致)
subgroup spaces (全文一致)
equivalence classes (全文一致)
```

❌ **错误**：
```
Legendre pairs / Legendre pair / legendre pairs (混用)
subgroup spaces / subgroup space (混用)
```

**检查清单**：
- [ ] 全文使用同一术语表达同一概念
- [ ] 第一次出现时定义术语
- [ ] 避免随意替换同义词

---

## 四、 数据一致性检查

### 4.1 数字一致性

**检查清单**：
- [ ] 正文中的数字与 Table/Figure 是否一致？
- [ ] 同一数据在不同段落是否一致？
- [ ] 单位是否统一（分钟 vs 小时，千 vs 百万）？

**常见错误示例**：

❌ **错误**：
```
正文：长度 95 运行了 50 小时
数据摘要：长度 99 运行了 3000 分钟
（不一致！）
```

✅ **正确**：
```
统一使用：长度 99 运行了 3000 分钟（约 50 小时）
```

---

### 4.2 范围一致性

**检查清单**：
- [ ] 测试范围在不同地方是否一致？
- [ ] "20 个长度" vs "23 个长度" 是否统一？

---

### 4.3 结果与结论一致性

**检查清单**：
- [ ] 结论是否得到数据支持？
- [ ] 是否有超出数据范围的断言？

---

## 五、 常见错误库

### 5.1 语法错误 Top 5

| 错误类型 | 错误示例 | 正确示例 | 检查方法 |
|---------|---------|---------|---------|
| 时态混用 | Our computation reconstructs | Our computations reconstructed | 统一全文时态 |
| 单复数错误 | 7 length contain | 7 lengths contain | 检查主语复数 |
| 缺少冠词 | in subgroup space | in a subgroup space | 可数名词单数加冠词 |
| 大小写错误 | legendre pairs | Legendre pairs | 专有名词首字母大写 |
| 拼写错误 | seperate | separate | 使用拼写检查器 |

---

### 5.2 逻辑错误 Top 3

| 错误类型 | 错误示例 | 正确示例 | 检查方法 |
|---------|---------|---------|---------|
| 逻辑跳跃 | Only 7 lengths contain LPs. The approach requires selection. | Only 7 lengths contain LPs. Therefore, this demonstrates that the approach requires selection. | 添加连接词 |
| 缺少解释 | There are 130 LPs in length 93. | This abundance can be attributed to the subgroup structure. | 解释现象原因 |
| 结构缺失 | 只有数据呈现 | 四步法完整 | 检查四步法结构 |

---

### 5.3 表达错误 Top 3

| 错误类型 | 错误示例 | 正确示例 | 检查方法 |
|---------|---------|---------|---------|
| 弱动词 | is useful | enables | 使用强动词 |
| 重复句式 | We found X. We found Y. | We discovered X, while Y emerged... | 多样化句式 |
| 模糊表达 | large result | 3.5 times larger | 使用具体数字 |

---

## 六、 快速检查流程

### 6.1 完整检查流程（约 10-15 分钟）

**第1步：全局扫描（3分钟）**
- [ ] 通读全文，标记明显问题
- [ ] 检查时态一致性
- [ ] 检查大小写一致性

**第2步：逐段检查（5-8分钟）**
- [ ] 检查每段的逻辑结构（四步法）
- [ ] 检查句间衔接（连接词）
- [ ] 检查单复数和冠词
- [ ] 检查动词强度

**第3步：数据核对（2分钟）**
- [ ] 核对数字一致性
- [ ] 核对 Table/Figure 引用
- [ ] 核对单位统一

**第4步：最后润色（2分钟）**
- [ ] 检查拼写（拼写检查器）
- [ ] 检查格式（空格、标点）
- [ ] 通读一遍，确保流畅

---

### 6.2 快速检查（5分钟精简版）

**结果章节快速检查**：
- [ ] 时态是否为过去时？
- [ ] 是否有四步法结构？
- [ ] 是否使用了 "Notably", "Therefore" 等连接词？
- [ ] 是否解释了数据？
- [ ] 数字是否准确？

**其他章节快速检查**：
- [ ] 时态是否统一？
- [ ] 专有名词是否大写？
- [ ] 是否有拼写错误？
- [ ] 句子是否流畅？

---

## 七、 个人错误库（自定义）

**说明**：记录你自己常犯的错误，建立个人专属检查清单

### 我的常见错误

| 错误类型 | 具体示例 | 修正方法 | 已修正次数 |
|---------|---------|---------|----------|
| 时态 | search → searched | 统一用过去时 | [ ] |
| 大小写 | legendre → Legendre | 专有名词大写 | [ ] |
| 单复数 | 7 length → 7 lengths | 主语复数 | [ ] |
| 缺空格 | lengthsless → lengths less | 检查空格 | [ ] |
| 数据不一致 | 95/50小时 vs 99/3000分钟 | 核对数据源 | [ ] |

---

## 八、 实用技巧

### 8.1 高效检查方法

1. **分次检查**：不要一次检查所有问题
   - 第1次：只检查时态
   - 第2次：只检查单复数
   - 第3次：只检查逻辑

2. **倒序检查**：从最后一句向前读
   - 更容易发现语法错误
   - 不会被内容吸引注意力

3. **朗读法**：朗读段落
   - 发现不通顺的句子
   - 发现逻辑跳跃

---

### 8.2 工具辅助

**推荐工具**：
- Grammarly（语法和拼写）
- Hemingway Editor（句子复杂度）
- spell-checker（拼写检查）
- LaTeX 编译器（LaTeX 语法）

**注意**：工具不能替代人工检查，只能辅助。

---

## 九、 与学术说服力工具箱配合使用

**学术说服力工具箱** → 写作阶段  
**改进自查工具箱** → 修改阶段

**配合使用流程**：
1. 使用学术说服力工具箱的句式模板写作初稿
2. 使用改进自查工具箱检查和修改初稿
3. 迭代改进，达到"高强度改写"标准

---

## 十、 检查清单总结

### 完整检查清单（打印版）

```
【语法与拼写】
□ 时态一致性
□ 单复数一致性
□ 大小写一致性
□ 拼写与格式

【逻辑与结构】
□ 句间衔接
□ 因果链条
□ 四步法结构
□ 段落结构

【表达与风格】
□ 动词升级
□ 句式多样性
□ 精准表达
□ 术语一致性

【数据一致性】
□ 数字一致性
□ 范围一致性
□ 结果与结论一致性

【最后润色】
□ 拼写检查
□ 格式检查
□ 通读流畅性
```

---

## 💡 使用提示

1. **不要跳过检查**：即使时间紧，至少进行快速检查（5分钟版）
2. **建立个人错误库**：记录自己的常见错误
3. **分次检查**：每次专注一个方面，提高效率
4. **迭代改进**：初稿 → 检查 → 修改 → 再检查 → 提交
5. **寻求反馈**：自查后，再请他人或 AI 点评

---

**记住**：好文章是改出来的，不是写出来的。通过系统化的自查，你可以将初稿打磨成精品。🚀