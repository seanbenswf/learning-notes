# Legendre Pair 研究待办事项

> 本项目的任务管理文件

**最后更新**: 2026-01-15

---

## 🎯 当前任务

### 高优先级

- [x] 搞清 Compression Matrix 定义的二维 DFT 索引值与原序列 DFT 索引值的具体双射 #compression #DFT #mapping
  - ✅ 完成详细理论推导和证明
  - ✅ 发现 ComMat-CRT 对偶关系
  - 📄 详见：`notes/ComMat_DFT_discussion/ComMat_DFT_discussion.md`

- [x] 整理Ilias给我发的邮件中和科研有关的内容，列一下后续要学什么内容 #documentation #learning
  - ✅ 已完成邮件内容整理
  - 📄 总结文件已生成

- [ ] 根据整理结果提炼todo，生成的总结文件先不进行处理 #documentation #planning

- [ ] 精读 Perera & Kotsireas (2025) - FFT-like 低复杂度算法文献 #fft #algorithm #theory
  - **核心突破：** 算术复杂度从 O(ℓ²) 降至 O(ℓ log ℓ)
  - **速度提升：** 比传统组合算法快99%（ℓ = 45, 63）
  - **理论贡献：**
    - 推导Legendre对矩阵方程行列式：det(M(ℓ)) = 2ℓ(ℓ+1)^(ℓ-1)
    - 确定特征值（2和2ℓ+2）、特征多项式和谱半径
    - 发现PSD不变性：PSD(A,s) + PSD(B,s) = 2ℓ+2
  - **应用目标：** 搜索任意奇数长度的Legendre对
  - **重点理解：**
    1. FFT-like算法的核心思想（Bluestein算法应用）
    2. 矩阵方程M(ℓ)x = b的理论基础
    3. PSD不变性的数学证明
    4. 如何在实际搜索中实现该算法
  - 📄 文献卡片：`papers/cards/perera_kotsireas_2025_fft_like.md`

### 中优先级

- [x] 对所有100长一下的长度进行子群轨道的搜索 #lp #search #subgroup
  - ✅ 已完成搜索

- [x] 对Lps.orbit.search项目做进一步优化，优化结果在update里 #lp #optimization #code
  - ✅ 已完成优化

- [ ] 利用codex，整理高效计算compression pair的方法，将其工程化放到github上 #lp #optimization #github

- [ ] 针对 145 长及其他 open 长的 Legendre pair，在现有搜索结果上对其他子群空间进行搜索 #lp #search #subgroup
- [ ] 整理小本子中第 42 页与第 52 页相关内容 #documentation

### 研究方向

- [ ] 观察 Theorem 3.4 是否可以拓展到其他长度或序列类型 #theory #extension
- [ ] 研究多因子同时压缩的伽罗瓦理论（改进方向 2） #theory #galois
- [ ] 探索与代数整数环的联系（改进方向 4） #theory #algebra
- [ ] 分析 333 长的 Legendre pair，评估重要子群中 LPS 的高概率存在及其可利用结构 #lp #lps #structure
- [ ] 研究新方法中排列内部的等价类重复来源及对应的对称结构 #symmetry #equivalence
- [ ] 探索新方法能否应用到 Golay pair 搜索 #golay #method
  - 最小 open 长为 106，若 115 长 LP 有效则推测 Golay 情形也有效
- [ ] 实验与理论分析：从 comseq 列到 compression matrix 列的转化是否造成结果差异 #compression #experiment #theory

---

## ✅ 已完成

### 2026-01-15

- [x] 深入研究 Compression Matrix 与 DFT 索引映射关系 #compression #DFT #theory
  - 建立了完整的理论框架
  - 证明了 ComMat 映射和 CRT 映射的逆映射公式
  - 发现了 ComMat-CRT 对偶关系（空间域 vs 频域）
  - 核心定理：$\text{DFT}_{2D}(p, q) = \text{DFT}_{1D}(k)$，其中 $p = k \bmod n$，$q = k \bmod m$
  - 给出了长度 15 的完整例子和详细展开验证
  - 证明已通过 Gemini 审查确认正确
  - 文档：`notes/ComMat_DFT_discussion/ComMat_DFT_discussion.md`

### 2026-01-14

- [x] 复现 65 长中产生的超大输出案例并再次运行记录 #lp #experiment
  - 输入：[1,1,1,-1,-1,1,-1,-1,1,1,1,-1,-1], [1,1,1,5,1,-3,-5,1,-1,-1,3,-5,3]
  - 结果：成功完成，日志文件为 `ell65.log`，已本地化为 `ell65.log.md`

### 2026-01-13

- [x] 学习 DCC 文章 LP77 定理 3.4 的证明，观察是否可以拓展 #lp #theory #dcc
  - 创建详细解释文档：`notes/turner_2021_theorem3.4_correct.md`
  - 深入分析频率覆盖范围问题
  - 理解为什么需要对所有因子应用定理

---

## 📋 标签说明

- `#lp` - Legendre Pair 相关
- `#theory` - 理论分析
- `#experiment` - 实验任务
- `#compression` - 压缩方法
- `#DFT` - 离散傅里叶变换
- `#documentation` - 文档整理
- `#search` - 搜索算法
- `#subgroup` - 子群方法