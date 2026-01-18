# 文献卡片：Two results on complexities of decision problems of groups
## 1. 基本信息
*   **标题**：Two results on complexities of decision problems of groups
*   **作者**：Uri Andrews, Matthew Harrison-Trainor, Turbo Ho
*   **机构**：无明确列出，作者感谢了CSU Desert Studies Center及National Science Foundation (Grant No. DMS-2153823, DMS-2054558) 的支持。
*   **发表信息**：arXiv:2403.02492v1 [math.LO]，2024年3月4日提交

## 2. 研究对象
本文主要研究群的判定问题的复杂性，具体关注同构问题（Isomorphism Problem）和字问题（Word Problem）。研究对象涵盖递归呈现群（recursively presented groups）、有限生成递归呈现群（finitely generated recursively presented groups）和有限呈现群（finitely presented groups）。研究目标是量化这些判定问题的复杂性，超越传统的图灵度量，转而使用可计算等价关系（computably enumerable equivalence relations, ceers）及其可计算归约。

## 3. 核心概念
*   **群论判定问题**：由Dehn提出的三大问题：字问题、共轭问题、同构问题，这些问题在一般情况下都被证明是不可计算的。
*   **图灵度（Turing Degrees）**：衡量不可计算问题复杂性的传统方法。
*   **可计算等价关系（Computably Enumerable Equivalence Relations, CEERs）**：本文提出的衡量判定问题复杂性的更精细的度量。一个CEER是一个定义在自然数集上的可计算枚举等价关系。
*   **可计算归约（Computable Reduction）**：用于比较CEERs复杂性的方法。如果存在一个全可计算函数Φ使得 i E j 当且仅当 Φ(i) F Φ(j)，则称 E 可计算归约到 F (E ≤ F)。
*   **递归呈现群（Recursively Presented Groups）**：生成元集合和关系集合都是可计算集的群。
*   **有限生成递归呈现群（Finitely Generated Recursively Presented Groups）**：生成元集合有限，关系集合是可计算集的群。
*   **有限呈现群（Finitely Presented Groups）**：生成元集合和关系集合都是有限集的群。
*   **Σ0
    3-完全性（Σ0
    3-completeness）**：一个等价关系如果属于Σ0
    3类且所有Σ0
    3等价关系都能可计算归约到它，则称其为Σ0
    3-完全的，代表了该复杂性层级的最高难度。
*   **CEER的Rice定理模拟**：研究CEERs的指标集的复杂性，类似于图灵度理论中的Rice定理。

## 4. 主要方法
*   **可计算归约**：将一个已知的Σ0
    3-完全CEER（例如基于c.e.集上的移位算子的CEER `U`）归约到群的同构问题。
*   **L-结构编码**：构建1-生成递归呈现的L-结构，其同构问题等价于`U`。其中`L`是一个包含一元函数符号的语言。
*   **群编码**：利用Harrison-Trainor和Ho的工具（基于小消去理论，small cancellation theory），将L-结构有效编码成6-生成递归呈现群，使得L-结构之间的同构等价于所编码群之间的同构。
*   **有限损伤构造（Finite Injury Construction）**：在构建CEER的Rice定理模拟时，采用标准的有限损伤构造，通过满足或破坏一系列需求来确保所需的归约关系。

## 5. 主要结果
1.  **同构问题复杂性**：证明了6-生成递归呈现群的同构问题是Σ0
    3-完全等价关系。这表明其复��性与同构问题在递归呈现群的层面上所能达到的最高难度相同。
2.  **字问题CEERs的分类**：证明了与有限呈现群、有限生成递归呈现群或递归呈现群的字问题可计算等价的CEERs指标集合是Σ0
    3-完全的。这意味着无法比“等价于某个特定群的字问题”更简单地描述这些CEERs的集合。
3.  **CEER指标集的普遍性定理（Rice定理模拟）**：提出并证明了一个普遍性定理：如果一个CEER指标集`S`是Σ0
    3类，并且在无限CEERs上是“proper”（即既不包含所有无限CEERs，也不排除所有无限CEERs），那么其在可计算等价下的闭包`[S]`是Σ0
    3-完全的。
4.  **最优性结果**：通过构建一个Π0
    3集合`T`，其在无限CEERs上是proper，但`[T]`既不是Σ0
    3-难也不是Π0
    3-难，证明了上述普遍性定理中`S`是Σ0
    3的假设是最优的。

## 6. 应用领域
*   **计算群论（Computational Group Theory）**：为群的判定问题提供了更精确的复杂性度量。
*   **可计算性理论（Computability Theory）**：深化了对可计算等价关系及其复杂性的理解，扩展了Rice定理在CEERs领域的应用。
*   **数理逻辑（Mathematical Logic）**：特别是模型论和递归论的交叉领域，为理解数学结构的可计��性和可判定性提供了新工具。
*   **理论计算机科学（Theoretical Computer Science）**：对计算问题的内在复杂性进行分类和理解。

## 7. 关键文献引用
*   **[12] Charles F. Miller, III. On group-theoretic decision problems and their classiﬁcation, 1971.** (关于有限呈现群同构问题的经典结果)
*   **[11] Matthew Harrison-Trainor and Meng-Che Ho. Finitely generated groups are universal among ﬁnitely generated structures. Ann. Pure Appl. Logic, 2021.** (用于将L-结构编码到群中的关键技术)
*   **[2] Uri Andrews and Luca San Mauro. Analogs of the countable borel equivalence relations in the setting of computable reducibility. submitted.** (Σ0
    3-完全性判据的应用)
*   **[8] M. Dehn. ¨Uber unendliche diskontinuierliche Gruppen. Math. Ann., 1911.** (群论三大判定问题的提出者)
*   **[13] P. S. Novikov. Ob algoritmiˇceskoı nerazreˇsimosti problemy toˇzdestva slov v teorii grupp. Izdat. Akad. Nauk, 1955.** (字问题不可解性的早期证明)
*   **[5] William W. Boone. Certain simple, unsolvable problems of group theory. V, VI. Indag. Math., 1957.** (字问题不可解性的早期证明)

## 8. 标签
Group Theory, Computability Theory, Decision Problems, Isomorphism Problem, Word Problem, Computable Equivalence Relations (CEERs), Complexity, Sigma0_3-completeness, Recursively Presented Groups, Finitely Presented Groups, Mathematical Logic, Rice's Theorem.
