# 文献卡片：Challenging Design Theory Problems

## 1. 基本信息
- **标题**: Challenging Design Theory Problems
- **作者**: Ilias S. Kotsireas (Ηλιας Σ. Κοτσιρεας)
- **机构**: CARGO Lab, Wilfrid Laurier University, Waterloo, Ontario, Canada
- **会议**: Artificial Intelligence & Mathematical Sciences (AIMS 2025), Shkodër, Albania, December 15–17, 2025

## 2. 研究对象
- 研究Turyn/Golay四元组的构造、性质和存在性猜想
- 探讨反对称约束（anti-symmetry）在Turyn/Golay四元组搜索中的应用
- 分析初等对称函数（Elementary Symmetric Functions, ESF）的谱分布及其对搜索算法的影响

## 3. 核心概念
- **Turyn/Golay四元组**：四个长度为n的{−1,+1}序列X, Y, Z, W，满足NX(s) + NY(s) + NZ(s) + NW(s) = 0对所有s=1,…,n-1
- **非周期自相关函数**（NPAF）：NA(s) = Σk=0^(n-1-s) ak·ak+s
- **Hall多项式**：序列对应的离散生成函数（discrete generating function）
- **反对称约束**：在四元组上施加的结构性条件，例如Y和W的后半部分是X和Z的负数
- **第二初等对称函数**（2nd ESF）：e2(a1,…,an) = Σi<j ai·aj

## 4. 主要方法
- **穷举搜索算法**：在反对称约束下进行系统性搜索
- **变量减半**：利用反对称约束将搜索空间减半
- **谱分析**：研究第二ESF在布尔立方体上的取值谱
- **解耦搜索**：基于ESF谱的性质，将搜索分解为四个独立部分
- **Hall多项式方法**：通过|hX(eiθ)|² + |hY(eiθ)|² + |hZ(eiθ)|² + |hW(eiθ)|² = 4n的条件进行分析

## 5. 主要结果
- 完成了n≤17范围内Turyn/Golay四元组的穷举搜索，并发现了大量实例
- 证明了Turyn/Golay四元组猜想蕴含Hadamard猜想（但通过更特殊的四元组结构）
- 发现了第二ESF在布尔立方体上的谱具有非常简单的公式描述
- 对于偶数n，谱的大小为⌊n/2⌋+1，取值为Ak = -n/2 + 2·(k+1)²
- 对于奇数n，谱的大小为⌊n/2⌋+1，取值为Ak = -(n-1)/2 + 2·k·(k+1)
- 证明了反对称约束可以揭示新的结构性性质，并与第二ESF相关
- 最小未解决的情况是n≈100，另一个重要情况是n=167（对应HM(668)）

## 6. 应用领域
- **Hadamard矩阵构造**：Turyn/Golay四元组可用于构造Hadamard矩阵
- **设计理论**：研究组合设计中的困难问题和开放猜想
- **人工智能**：结合AI方法解决组合优化问题
- **密码学**：序列的自相关性质在密码学中的应用
- **信号处理**：低自相关序列在通信系统中的应用

## 7. 关键文献引用
- [Eliahou, 2025] - 反对称约束下Turyn/Golay四元组的系统性研究
- [Turyn, 1974] - Turyn/Golay四元组的原始构造
- [现有6种构造方法] - 文献中已知的Turyn/Golay四元组构造方法
- [第二ESF谱研究] - Maple实验数据支持的理论公式

## 8. 标签
- #Turyn/Golay四元组
- #Hadamard矩阵
- #非周期自相关
- #Hall多项式
- #反对称约束
- #初等对称函数
- #布尔立方体
- #穷举搜索
- #变量减半
- #谱分析
- #设计理论
- #人工智能