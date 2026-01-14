# 文献卡片：A low-complexity algorithm to search for Legendre pairs
## 1. 基本信息
*   **标题**：A low-complexity algorithm to search for Legendre pairs
*   **作者**：Sirani M. Perera, Ilias S. Kotsireas
*   **机构**：
    *   Sirani M. Perera: Department of Mathematics, Embry-Riddle Aeronautical University, Daytona Beach, FL 32114, USA
    *   Ilias S. Kotsireas: Wilfrid Laurier University, Waterloo, Ontario, Canada
*   **发表信息**：
    *   **期刊**：Linear Algebra and its Applications
    *   **接受日期**：Accepted 8 January 2025
    *   **在线发表**：Available online xxxx (2025)
    *   **DOI**：10.1016/j.laa.2025.01.010

## 2. 研究对象
本文主要研究Legendre对，这是一种重要的组合对象，可用于构造Hadamard矩阵。研究的目标是开发一种低算术和时间复杂度的算法，以高效地搜索具有任意奇数长度的Legendre对，取代传统的组合算法。

## 3. 核心概念
*   **Legendre对**：由两个相同奇数长度、元素为{-1, +1}的序列(LA, LB)组成，满足其周期自相关函数（PAF）之和为-2的条件，并可用于构造Hadamard矩阵。
*   **Hadamard矩阵**：一种所有元素为-1或+1的方阵H，满足H H^t = n I_n。Hadamard猜想是关于其存在性的未解问题。
*   **离散傅里叶变换 (DFT)**：将时域序列转换为频域序列的数学变换。
*   **快速傅里叶变换 (FFT)**：一种高效计算DFT的算法，可将复杂度从O(n^2)降低到O(n log(n))。
*   **FFTW库**：一个广泛使用的开源软件库，用于高效计算DFT及其各种特例。
*   **循环矩阵 (Circulant Matrices)**：由其第一行（或列）通过循环移位完全确定的结构化矩阵，可以利用DFT进行对角化并通过FFT计算。
*   **周期自相关函数 (PAF)**：衡量序列与其自身循环移位之间的相似性。
*   **功率谱密度 (PSD)**：表征信号在不同频率上功率分布的量。
*   **矩阵分析**：利用矩阵的结构和性质来解决问题。
*   **算法复杂度**：衡量算法所需计算资源（时间或空间）的效率。
*   **Gershgorin圆定理**：用于估计矩阵特征值在复平面上的位置范围。

## 4. 主要方法
1.  **矩阵结构探索**：深入分析Legendre对矩阵方程（A A^t + B B^t = M(l)）的结构和性质，其中A和B是由Legendre对序列生成的循环矩阵。
2.  **谱分析**：利用Gershgorin圆研究Legendre对矩阵方程中矩阵的谱边界，并通过特征值、特征向量、特征多项式和谱半径来描述其性质。
3.  **FFT-like算法开发**：提出一种基于Bluestein算法的低复杂度FFT-like算法，用于高效计算DFT矩阵与Legendre对序列的乘积，从而计算功率谱密度（PSD）值。该方法将算术复杂度从O(l^2)降低到O(n log(n))。
4.  **PSD不变性**：发现并利用Legendre对的PSD不变性（PSD(LA,s) + PSD(LB,s) = 2l+2），作为搜索和剪枝Legendre对搜索空间的关键特性。
5.  **C语言实现与数值验证**：通过C语言实现所提出的FFT-like算法，并进行数值实验，以证明其在搜索Legendre对方面的低时间复杂度和显著加速效果。

## 5. 主要结果
1.  **高效搜索算法**：成功开发了一种低算术复杂度（从O(l^2)降至O(n log(n))）和低时间复杂度的算法，用于搜索任意奇数长度的Legendre对��
2.  **显著速度提升**：数值结果表明，与传统的组合算法相比，所提出的FFT-like算法在搜索45和63阶Legendre对时，速度提升至少99%。
3.  **Legendre对特性表征**：
    *   建立了Hadamard矩阵行列式与Legendre对矩阵方程行列式之间的关系。
    *   推导了Legendre对矩阵方程的行列式：det(M(l)) = 2l(l+1)^{l-1}。
    *   确定了Legendre对矩阵方程的特征值（2和2l+2）、特征多项式和谱半径。
    *   通过Gershgorin圆定理，给出了特征值谱的边界。
    *   发现Legendre对具有PSD不变性：PSD(LA,s) + PSD(LB,s) = 2l+2，为Legendre对的表征提供了新视角。

## 6. 应用领域
*   **组合设计**：Hadamard矩阵的构造及其相关数学猜想的研究。
*   **算法设计与优化**：开发高效的搜索和计算算法，特别是在需要处理大量数据或复杂结构时。
*   **数字信号处理**：虽然本文直接应用于组合数学，但其核心方法FFT/DFT在信号处理中有广泛应用。
*   **应用科学与工程**：利用结构化矩阵理论解决各种应用问题，如窄带和宽带多波束成形、天线阵列中的互耦效应、图像处理以及电路复杂性和功耗的降低和最小化。

## 7. 关键文献引用
Perera, S. M., & Kotsireas, I. S. (2025). A low-complexity algorithm to search for Legendre pairs. *Linear Algebra and its Applications*. https://doi.org/10.1016/j.laa.2025.01.010

## 8. 标签
Legendre对, Hadamard矩阵, 算法复杂度, FFT, 矩阵分析, 组合数学, 离散傅里叶变换, 结构化矩阵, 功率谱密度, 线性代数
