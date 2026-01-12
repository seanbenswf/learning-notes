```markdown
# 文献卡片：A low-complexity algorithm to search for Legendre pairs

## 1. 基本信息

- **标题**：A low-complexity algorithm to search for Legendre pairs
- **作者**：Sirani M. Perera, Ilias S. Kotsireas
- **机构**：Embry-Riddle Aeronautical University, Wilfrid Laurier University
- **发表**：Linear Algebra and its Applications, 2025
- **DOI/链接**：https://doi.org/10.1016/j.laa.2025.01.010

## 2. 研究对象

本文研究了如何通过矩阵结构来搜索Legendre对，以构建Hadamard矩阵。传统方法依赖于组合算法，而本文提出了一种基于快速傅里叶变换（FFT）的低复杂度算法，用于计算Legendre对的乘积，并在数值实验中验证了其效率。

## 3. 核心概念

- **Legendre 对**：一种重要的组合对象，可用于构造Hadamard矩阵。
- **离散傅里叶变换 (DFT)**：一种用于信号处理的数学工具，用于将序列转换为频域表示。
- **矩阵方程**：描述Legendre对特性的矩阵关系式，具有特定的结构和性质。
- **Gershgorin 圆盘**：用于分析矩阵特征值的理论工具，可以确定特征值的范围。
- **FFT-like 算法**：类似快速傅里叶变换的高效算法，用于降低计算复杂度。

## 4. 主要方法

本文通过分析Legendre对矩阵方程的结构，结合Gershgorin圆盘理论，提出了一个低复杂度的算法。该算法利用FFT-like技术，减少计算时间复杂度。同时，通过矩阵分解和优化，进一步降低了运算量。文中还使用C语言实现了该算法，并与传统组合算法进行了对比测试。

## 5. 主要结果

- 结果1：提出了一种基于FFT-like的低复杂度算法，用于计算Legendre对的乘积。
- 结果2：该算法在计算时间上比传统组合算法提高了99%的效率。
- 结果3：验证了该算法在搜索Legendre对时的有效性，特别是在奇数长度大于50的情况下表现更优。

## 6. 应用领域

- 数字信号处理
- 矩阵分析
- 组合算法优化
- Hadamard矩阵构造

## 7. 关键文献引用

1. [Hadamard, 1893] Sur la convergence des séries trigonométriques
2. [Djokovic, 2005] On the existence of Hadamard matrices
3. [Bluestein, 1970] A linear filtering approach to the computation of the discrete Fourier transform

## 8. 标签

`#矩阵分析` `#算法优化` `#FFT` `#Legendre对` `#Hadamard矩阵`