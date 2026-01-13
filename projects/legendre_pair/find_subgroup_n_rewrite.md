# `find_subgroup_n.py` Rewrite Summary

**最后更新**: 2026-01-13

**脚本路径**: `/Users/weifengshang/Documents/Sean/quadratic/code/BHIserver/golaypair/find_subgroup_n.py`

---

## 功能概述

给定模数 `l`，脚本执行以下操作：

1. 打印 **compression matrix**（CRT 风格）for `l = m * n`：
   - 矩阵大小：`m x n`
   - 矩阵元素：`(n*i + m*j) mod l`

2. 枚举 **所有不同的子群** of the unit group `U(l)`（模 `l` 的乘法群）

3. 对每个子群：
   - 打印子群（阶数 + 元素）
   - 打印 **compression-matrix alignment** 摘要：
     - `same row` / `same column` / `mixed`
     - 详细的行/列分组（哪些元素落在哪些行/列）
   - 打印子群通过乘法作用在 `Z_l` 上的轨道

---

## 相比旧版本的关键改进

### 1) 枚举所有子群（不仅限于 ≤2 个生成元）

**旧代码问题**：
- 只枚举大小为 1-2 的生成元组合，会遗漏一般情况下的子群

**新代码方案**：
- 通过扩展枚举子群：
  - 从单位子群 `{1}` 开始
  - 对每个已知子群 `H` 和每个元素 `g ∉ H`，构建 `⟨H, g⟩`
  - 去重并继续直到闭包

这避免了"生成元组合爆炸"，使枚举完整。

---

### 2) 更快的子群构造

**旧代码问题**：
- 通过嵌套循环反复"闭合"乘法，直到没有变化

**新代码方案**：
- 预计算每个 `g ∈ U(l)` 的循环子群 `⟨g⟩`
- 利用 `U(l)` 的阿贝尔性质，直接计算 `⟨H, g⟩ = H * ⟨g⟩`

子群在内部表示为整数位掩码，用于快速哈希和去重。

---

### 3) 轨道计算去重

**改进**：
- 轨道列表不再重复计算同一轨道
- 使用 `visited[x]` 标记方案，每个轨道只计算一次

---

### 4) Compression matrix 集成 + alignment 评分

**新增功能**：
- 原始独立的 `ComMat.py` 行为已集成：
  - 首先打印 compression matrix（如果可能，自动选择因式分解，或用户指定）
  - 评估每个子群的 **元素** 是否位于：
    - 单个矩阵行
    - 单个矩阵列
    - 混合行/列
  - 报告哪些元素共享行/列

---

## 使用方法

### 默认模式（自动选择互质因式分解）

如果 `l` 存在互质因式分解 `l=m*n`，自动选择：

```bash
python /Users/weifengshang/Documents/Sean/quadratic/code/BHIserver/golaypair/find_subgroup_n.py <l>
```

### 显式指定 compression-matrix 因式分解

必须满足 `m*k == l`：

```bash
python /Users/weifengshang/Documents/Sean/quadratic/code/BHIserver/golaypair/find_subgroup_n.py <l> <m> <k>
```

### 仅打印矩阵（工具模式）

```bash
python /Users/weifengshang/Documents/Sean/quadratic/code/BHIserver/golaypair/find_subgroup_n.py commat <l> <m> <n>
```

---

## 注意事项

- **Alignment** 是针对 **子群元素** 在 compression matrix 中计算的，而不是针对每个轨道
- 当 `l` 不允许非平凡的互质因式分解时，脚本打印 "Compression matrix: skipped"
  - 除非你传递显式的 `<m> <k>`（如果 `gcd(m,k) != 1`，可能在矩阵中产生重复）

---

## 相关项目

- Legendre Pair 搜索
- Compression Matrix 理论
- 子群轨道分析
