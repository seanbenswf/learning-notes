# Legendre Pair 研究待办事项

> 本项目的任务管理文件

**最后更新**: 2026-01-13

---

## 🎯 当前任务

### 高优先级

- [ ] 搞清 Compression Matrix 定义的二维 DFT 索引值与原序列 DFT 索引值的具体双射 #compression #DFT #mapping
- [ ] 复现 65 长中产生的超大输出案例并再次运行记录 #lp #experiment
  - 输入：[1,1,1,-1,-1,1,-1,-1,1,1,1,-1,-1], [1,1,1,5,1,-3,-5,1,-1,-1,3,-5,3]

### 中优先级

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

### 2026-01-13

- [x] 学习 DCC 文章 LP77 定理 3.4 的证明，观察是否可以拓展 #lp #theory #dcc
  - 创建详细解释文档：`papers/notes/turner_2021_theorem3.4_correct.md`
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
