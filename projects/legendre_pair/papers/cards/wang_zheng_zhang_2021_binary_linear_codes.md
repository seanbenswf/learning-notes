# 文献卡片：Binary linear codes with few weights from Boolean functions
## 1. 基本信息
*   **标题**：Binary linear codes with few weights from Boolean functions
*   **作者**：Xiaoqiang Wang, Dabin Zheng, Yan Zhang
*   **机构**：
    *   Hubei Key Laboratory of Applied Mathematics, Faculty of Mathematics and Statistics, Hubei University, Wuhan 430062, China
    *   School of Computer Science and Information Engineering, Hubei University, Wuhan 430062, China
*   **发表信息**：
    *   **期刊**：Designs, Codes and Cryptography
    *   **卷期**：Volume 89, pages 2009–2030
    *   **年份**：2021
    *   **DOI**：https://doi.org/10.1007/s10623-021-00898-0
    *   **收稿**：16 June 2020
    *   **修订**：24 May 2021
    *   **接受**：25 May 2021
    *   **在线发布**：7 June 2021

## 2. 研究对象
本研究主要关注**具有少量汉明权重的二元线性码（binary linear codes with few weights）**。具体地，旨在利用布尔函数构建此类编码，并分析其参数及其对偶码的特性。

## 3. 核心概念
*   **布尔函数（Boolean functions）**：用于定义线性码的基础。
*   **定义集方法（Defining-set approach）**：一种构建线性码的通用方法。
*   **Walsh变换（Walsh transform）**：布尔函数的重要密码学性质，用于表征函数的特性。
*   **Few-weight codes**：指具有少量非零汉明权重的线性码。
*   **最优码（Optimal code）**：指在给定长度和维度下具有最大最小距离的码。
*   **距离最优码（Distance-optimal code）**：指相对于特定边界（如Sphere packing bound）达到最优最小距离的码。
*   **Pless幂矩（Pless power moments）**：用于分析线性码及其对偶码的权重分布。
*   **Sphere packing bound**：线性码最小距离的理论上界。
*   **二次布尔函数（Quadratic function）**：特定类型的布尔函数，其Walsh变换值具有特殊性质。

## 4. 主要方法
1.  **基于定义集构建**：采用定义集方法（`CD={(Tr_1^m(ax+bf(x)))x∈F*_pm:a,b∈F_pm}`）来构建二元线性码。
2.  **特殊定义集设计**：通过引入特殊的布尔函数 `f(x)` 和 `g(y)`，并对定义集 `D` 施加额外的限制条件来设计新的定义集 `Dε1`。提出了两种主要形式的定义集（公式3和公式4）。
3.  **Walsh变换分析**：利用具有少量Walsh变换值且满足 `f_hat(ω)f_hat(ω+1)=0` 特性的布尔函数（特别是二次布尔函数），来确保构建的线性码具有少量权重。
4.  **权重分布确定**：通过计算码字的汉明权重并结合Pless幂矩分析来确定所构建线性码的权重分布和对偶码的参数。
5.  **最优性评估**：将构建的码与已知最佳码表（`http://www.codetables.de`）进行比较，并使用Sphere packing bound评估对偶码的距离最优性。

## 5. 主要结果
1.  **代码构建与参数确定**：成功构建了两类新的二元线性码，它们各自具有至多三或四个权重。
    *   第一类线性码 (`CD0`, 当 `ε1=0` 时) 是一个 `[n, 2m-1]` 码，其对偶码参数为 `[n, n-2m+1, 3]`。
    *   第二类线性码 (`CD1`, 当 `ε1=1` 时) 是一个 `[n, 2m]` 码，其对偶码参数为 `[n, n-2m, 4]`，并且是相对于Sphere packing bound距离最优的。
2.  **显式权重枚举器**：提���了所构建线性码的显式权重枚举器。
3.  **最优性证明**：证明了部分所提出的码是现有最佳码表中的最优码或接近最优码。
4.  **Walsh变换值的应用**：展示了具有特定Walsh变换性质（如 `f_hat(ω)f_hat(ω+1)=0`）的布尔函数在构造少权重码中的重要作用。

## 6. 应用领域
*   **编码理论（Coding theory）**：错误纠正码的基础研究。
*   **密码学（Cryptography）**：布尔函数在密码系统设计中的应用。
*   **信息安全**：
    *   秘密共享（Secret sharing）
    *   认证码（Authentication codes）
*   **组合设计**：
    *   强正则图（Strongly regular graphs）
    *   关联方案（Association schemes）
*   **工程应用**：
    *   计算机和通信系统
    *   数据存储设备
    *   消费电子产品

## 7. 关键文献引用
*   **本论文**：
    *   Wang, X., Zheng, D., Zhang, Y. (2021). Binary linear codes with few weights from Boolean functions. *Designs, Codes and Cryptography, 89*(9), 2009–2030. https://doi.org/10.1007/s10623-021-00898-0
*   **相关及启发性工作**：
    *   [15] Ding, C. (2015). A connection between the weight distributions of projective binary linear codes and the Walsh spectra of Boolean functions. *Journal of Combinatorial Theory, Series A, 134*, 141-150. (指出了投影二元线性码与布尔函数Walsh谱的联系)
    *   [27] Jian, J., Wu, D., Fu, F. W., & Li, S. (2019). Linear codes with few weights from generalized Boolean functions. *Designs, Codes and Cryptography, 87*(11-12), 2635-2651. (研究了形式为(1)的线性码的其他定义集情况)
    *   [29] Li, M., & Li, S. (2019). Linear codes with few weights from two classes of Boolean functions. *Designs, Codes and Cryptography, 87*(11-12), 2737-2751. (研究了形式为(1)的线性码的其他定义集情况)
    *   [35] Pless, V. (1998). *Introduction to the theory of error-correcting codes* (3rd ed.). Wiley. (Pless幂矩的来源)
    *   [39] Rothaus, O. S. (1976). On “bent” functions. *Journal of Combinatorial Theory, Series A, 20*(3), 300-305. (Bent函数的开创性工作)
    *   [46] Wu, Y., Liu, X., Liu, C., & Zhang, H. (2020). Two new classes of linear codes with few weights. *Designs, Codes and Cryptography, 88*(12), 2549-2566. (研究了形式为(1)的线性码的D情况)

## 8. 标签
`二元线性码`, `少权重码`, `布尔函数`, `Walsh变换`, `定义集方法`, `编码理论`, `密码学`, `最优码`, `对偶码`, `距离最优`, `Pless幂矩`, `Sphere packing bound`, `二次函数`
