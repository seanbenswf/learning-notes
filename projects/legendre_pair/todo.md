# Legendre Pair 研究待办事项

> 本项目的任务管理文件

**最后更新**: 2026-01-18

---

## 🎯 当前任务

### 高优先级

- [ ] Lps.Orbit.Search项目中：轨道解压缩考虑在一条解压缩中的并行策略实现

- [x] 精读 Perera & Kotsireas (2025) - FFT-like 低复杂度算法文献 #fft #algorithm #theory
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

- [ ] 阅读 Ilias 分享的学术论文 #lp #learning #literature
  - **来源**: 邮件附件和推荐
  - **目标**: 跟进领域最新进展
  - **最新添加 (2026-01-18)**:
    - [ ] [LEVERAGING GALOIS THEORY AND COMPUTATIONAL RESULTS IN THE SEARCH FOR LEGENDRE PAIRS](../papers/articles/arquette_2025_dissertation.pdf) - 博士论文，利用Galois理论分析LP压缩
      - 📄 [卡片](../papers/cards/arquette_2025_dissertation.md)
    - [ ] [Two Constructions of Quaternary Legendre Pairs of Even Length](../papers/articles/jedwab_pender_2024_quaternary.pdf) - 四元Legendre对构造
      - 📄 [卡片](../papers/cards/jedwab_pender_2024_quaternary.md)
    - [ ] [Quaternary Legendre pairs II](../papers/articles/kotsireas_etal_2025_quaternary.pdf) - 四元Legendre对的进一步研究
      - 📄 [卡片](../papers/cards/kotsireas_etal_2025_quaternary.md)
    - [ ] [New Turyn-type sequences](../papers/articles/london_kotsireas_2025_turyn.pdf) - 新的Turyn型序列
      - 📄 [卡片](../papers/cards/london_kotsireas_2025_turyn.md)
    - [ ] [New Results on Periodic Golay Pairs](../papers/articles/lumsden_etal_2025_periodic.pdf) - 周期Golay对新结果
      - 📄 [卡片](../papers/cards/lumsden_etal_2025_periodic.md)
    - [ ] [A low-complexity algorithm to search for Legendre pairs](../papers/articles/perera_etal_2025_legendre.pdf) - FFT-like低复杂度算法
      - 📄 [卡片](../papers/cards/perera_etal_2025_legendre.md)
    - [ ] [A 64-modular Hadamard matrix of order 668](../papers/articles/eliahou_2025_64modular_hadamard.pdf) - 64-模Hadamard矩阵
      - 📄 [卡片](../papers/cards/eliahou_2025_64modular_hadamard.md)
    - [ ] [Algebraic Equations over Finite Fields](../papers/slides/mesnager_2025_rama_slide.pdf) - 有限域代数方程（RAMA 2025）
      - 📄 [卡片](../papers/cards/mesnager_2025_rama.md)
    - [ ] [New Results in Periodic Golay Pairs](../papers/slides/kotsireas_2025_rama_pg90_slide.pdf) - 周期Golay对最新进展（RAMA 2025）
      - 📄 [卡片](../papers/cards/kotsireas_2025_rama_pg90.md)
    - [ ] [Challenging Design Theory Problems](../papers/slides/kotsireas_2025_shkoder_slide.pdf) - 设计理论挑战问题（AIMS 2025）
      - 📄 [卡片](../papers/cards/kotsireas_2025_shkoder.md)
    - [ ] [Two results on complexities of decision problems of groups](../papers/articles/andrews_etal_2024_decision_problems_groups.pdf) - 群论判定问题复杂性
      - 📄 [卡片](../papers/cards/andrews_etal_2024_decision_problems_groups.md)
    - [ ] [Binary linear codes with few weights from Boolean functions](../papers/articles/wang_zheng_zhang_2021_binary_linear_codes.pdf) - 布尔函数的二元线性码
      - 📄 [卡片](../papers/cards/wang_zheng_zhang_2021_binary_linear_codes.md)

- [ ] 关注 DCC 期刊的投稿要求和截止日期 #publication #dcc #deadline
  - **期刊**: Designs, Codes and Cryptography
  - **目的**: 为后续投稿做准备

- [x] 利用codex，整理高效计算compression pair的方法，将其工程化放到github上 #lp #optimization #github
  - **完成时间**: 2026-01-20
  - **成果**: 创建 `lps_pipeline/` 项目结构
  - **核心组件**:
    - decomp_pairs.py（第 1 步：分解）
    - enumerate_row.cpp（第 2 步：枚举）
    - run_all_t.py（一键运行脚本）
  - **实测**: ell=55, m=5 和 m=11 全 t 层跑通
  - **下一步**: 上传到 GitHub，编写用户文档

- [x] 针对 145 长及其他 open 长的 Legendre pair，在现有搜索结果上对其他子群空间进行搜索 #lp #search #subgroup
- [ ] 整理小本子中第 42 页与第 52 页相关内容 #documentation

### 研究方向

- [ ] 观察分圆域（cyclotomic field）的相关性质是否可以用在DFT上 #theory #cyclotomic #DFT
  - **研究目标**: 理解分圆域与DFT的数学联系，探索可能的优化方向
  - **理论背景**: 分圆域是包含所有单位根的最小扩域，与DFT的复数旋转因子密切相关
  - **潜在应用**: 可能用于DFT计算的优化或理论分析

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

### 2026-01-18

- [x] 邮件附件文件归档（7个PDF文件） #documentation #literature
  - 时间：17:16-17:48
  - 来源：Ilias Kotsireas 邮件
  - 归档文件：7个PDF（2篇文章、3个幻灯片、2本书籍）
  - 文献库更新：总数从23增至30
  - 更新文档：FILE_CLASSIFICATION.md、INDEX.md

- [x] 为新增文献生成文献卡片 #documentation #literature
  - 时间：17:48-18:07
  - 生成卡片：7张
  - 发现并修正：3个PDF文件名错误
  - 使用模型：Gemini 2.5 Flash（中文prompts）

- [x] 添加分圆域研究任务 #theory #cyclotomic #DFT
  - 内容：观察分圆域（cyclotomic field）的相关性质是否可以用在DFT上
  - 研究目标：理解分圆域与DFT的数学联系，探索可能的优化方向
  - 理论背景：分圆域是包含所有单位根的最小扩域，与DFT的复数旋转因子密切相关

### 2026-01-17

- [x] 整理Ilias给我发的邮件中和科研有关的内容，列一下后续要学什么内容 #documentation #learning
  - 已完成邮件内容整理
  - 总结文件已生成

- [x] 根据整理结果提炼todo，生成的总结文件先不进行处理 #documentation #planning
  - 已从邮件总结中提炼待办事项

- [x] 对所有100长以下的长度进行子群轨道的搜索 #lp #search #subgroup
  - 已完成搜索

- [x] 对Lps.orbit.search项目做进一步优化，优化结果在update里 #lp #optimization #code
  - 已完成优化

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
- `#learning` - 学习任务
- `#literature` - 文献阅读
- `#publication` - 论文发表
- `#deadline` - 截止日期相关