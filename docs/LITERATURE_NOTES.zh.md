> 公开研究说明 / Public supporting research note. The submitted English manuscript is the authoritative manuscript version: [PDF](../paper/paper.pdf). This note is not a peer-review report.

# 原创性与投稿调查

调查日期为 2026-11-27。以 Cazenave §7 的明确命题为起点，检索 arXiv、Hexagon、出版社、作者公开版本及文献索引。检索项包括两种次大特征值的联合极值、平方下界、伴随线性界、$\mu_2\le3$ 和 $\mu_2\le2+\sqrt3$、grounded Laplacian、double-star、barbell、Hoffman limit points、spectral Pareto frontier 和 staircase。下述判断按命题和矩阵类型区分。

## 原命题及公开证明

- Tristan Cazenave 在 *Lemmas and Conjectures in Spectral Graph Theory* arXiv:2611.03879v1 的 §7 Conjecture 6(ii) 提出 $\mu_2^2\ge4\lambda_2+1$。其 Theorem 1 已给线性界及符号度数方法。应按原文使用组合拉普拉斯、从大到小计数和连通图假设。[原稿 §7](https://arxiv.org/html/2611.03879v1#S7)
- Alexander M. Kramer 的 *A proof of a conjecture of Cazenave on graph eigenvalues* 为 Hexagon 公开预印本，页面标为 v1，2026-11-10。其 Theorem 1 证明原猜想并刻画线性、平方不等式的等号。Corollary 4 已给过了 $\lambda_2(P_4)$ 的首个非平凡全局跳点，由细分一个边的三叶星达到。公开 PDF 的 Lemma 3 用向下取整字样，但由证明中的同号邻点整数性应取向上取整，Theorem 1 对 $1<t<2$ 的调用同样需要此修正。取整修复不改变其已公开的主结论。所核资料未确认期刊出版。Hexagon 编号与 arXiv 同格式，公开 arXiv 同号条目是另一篇物理论文。[预印本页面](https://hexagonmath.org/2611.00232v1) · [原 PDF](https://hexagonmath.org/pdf/2611.00232v1) · [arXiv 同号条目](https://arxiv.org/abs/2611.00232)
- Hexagon 的后续 Conjecture 6(iii) 稿件涉及最大拉普拉斯值 $\mu_1$，与本项目的 $\mu_2$ 极值不同。[作者稿](https://hexagonmath.org/pdf/2611.01102v1)

## 相关的单谱结构

- J. Li、J.-M. Guo、W. C. Shiu，*On the second largest Laplacian eigenvalues of graphs*，LAA 438 (2013), 2438–2446，已刻画全部 $\mu_2\le3$ 的连通图。因此本项目中间平台的七类图应明确表述为已知拉普拉斯结构中加入 $\lambda_2>1$ 后的筛选及参数区间，独立证明仍可保留。[出版社](https://doi.org/10.1016/j.laa.2012.10.047)
- Y. R. Wu、G. L. Yu、J. L. Shu，*Graphs with small second largest Laplacian eigenvalue*，EJC 36 (2014), 190–197，给出 $\mu_2\le\theta$ 的结构，$\theta$ 是 $x^3-5x^2+6x-1$ 最大根。尤其相关的是同一顶点共用若干三角形、叶和短路径的族及少数例外。原文出版页摘要可见，公开后续论文的 Theorem 2.4 明确逐项复述其结构。$(1,\sqrt3]$ 的谱约束属于其覆盖范围。[出版社](https://www.sciencedirect.com/science/article/pii/S0195669813002114) · [后续作者论文 §2](https://imar.ro/journals/Mathematical_Reports/Pdfs/2016/2/4.pdf)
- H. Chang、H. Lin，*On the second largest Laplacian eigenvalue of trees*，RAIRO Operations Research 59(5) (2025), 3069–3077。Theorem 1.1 已刻画同一阈值 $2+\sqrt3$ 下的树，Corollary 3.2 单列等号，含 $P_{12}$。本文的 198 棵树是增加最大度界及严格谱筛选后的可复核计数。联合邻接约束和全超图认证属于本项目的增量。已核读开放授权的出版全文镜像的这些陈述，逐图对照仍留待整理正式稿。[出版 DOI](https://doi.org/10.1051/ro/2025112) · [出版全文镜像](https://www.researchgate.net/publication/394300615_On_the_second_largest_Laplacian_eigenvalue_of_trees)
- C. Chen、H. Cha、H. Shan、M. Liu 在 arXiv:2611.02005v1 分类 $lambda_2\le(\sqrt5-1)/2$ 的图。该邻接阈值恰与第一个双星端点相同，其全邻接分类与本文在拉普拉斯目标下筛选的极值不同。[作者预印本](https://arxiv.org/abs/2611.02005)
- Guo 的较早树论文也求若干最小 $\mu_2$ 及极值树。双星商矩阵的计算和星形低拉普拉斯特征属于成熟技术；低谱无限阶梯的增量是固定 $\lambda_2$ 门槛后，跨所有连通图确定最小 $\mu_2$。[Guo，LAA](https://doi.org/10.1016/j.laa.2005.02.031) · [标准谱图论参考](https://doi.org/10.1007/978-1-4614-1939-6)

## 接地块、杠铃图与谱累积

- Pirani、Sundaram 关于 grounded Laplacian 的作者稿明确使用删除行列所得主子矩阵，并研究其最小特征值。本项目用同一标准对象的最高与耦合特征值；主子矩阵概念、Schur 补、消去后的极点/留存谱均属标准背景。[作者稿](https://arxiv.org/abs/1406.2271)
- Hoffman 理论及 J. B. Shearer 的构造研究最大邻接特征值的极限点。Guo 及 Oliveira、Trevisan、Belardo 等相关论文研究普通或无符号拉普拉斯谱半径的极限点。本对象则同时使用两个次大值，由一个联合优化边界筛出周期。单个谱半径极限点的密度或构造不能直接判定这条边界。[Shearer 原文](https://www.sciencedirect.com/science/article/pii/0024379589904497) · [拉普拉斯谱半径极限点](https://www.sciencedirect.com/science/article/pii/S0024379508002565) · [线型树作者稿](https://arxiv.org/abs/2405.06091)
- 对称杠铃、双星和共用接点短支路构造是已知结构。值得比较的是这些对象在联合次大谱极值问题中的用途。还检索了固定阶数的谱线性组合、符号拉普拉斯、归一化拉普拉斯与代数连通度工作。矩阵、特征值顺序或对象集合不同时，仅作为邻近文献。[固定阶谱线性组合](https://www.sciencedirect.com/science/article/pii/S0024379526003897)

## 贡献归类

| 内容 | 归类及证据 |
|---|---|
| 线性界、原猜想、其星图等号和早期跳点 | 既有公开结果。可写统一或简化证明并清楚署引。 |
| 最优斜率 $8/\sqrt3$、精确非星间隙、原线性界的双团杠铃逼近 | 经本项目证明的强化或构造应用。公开优先权仍需核对。 |
| $t=1,2$ 的全部极值图与中间平台的参数表 | 端点的联合筛选与等号升级。中间平台需引用 Li–Guo–Shiu；同阈值树分支需对照 Chang–Lin。 |
| 二十级过渡、周期六和弱等号子区间 | 最有独立论文价值的联合结果。文献检索未定位同一命题，仍需领域读者与引文链核查。 |
| 度数归约、响应与精确证书 | 处于不同层次。Schur、交错与有限图编码是工具，联合阈值下的覆盖与证书是本项目的实质应用。 |

检索覆盖了可访问的网上原稿、出版条目及引用链。未获得 MathSciNet 的详尽索引结果，也未逐篇检查付费全文和 Chang–Lin 的所有排版图。数学认证只涉及本文明确定义的极值函数；原创性与同行评议保持单独状态。
