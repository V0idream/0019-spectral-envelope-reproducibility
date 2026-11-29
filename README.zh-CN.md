# 邻接与拉普拉斯次大特征值的精确联合谱边界

**Qirui Zhu（第一作者） · Jiayuan Wang（第二作者、通讯作者）**

[Hexagon 论文预印本](https://hexagonmath.org/2611.01220v1) · [Zenodo 复现软件存档（DOI）](https://doi.org/10.5281/zenodo.24620192) · [论文 PDF](paper/paper.pdf) · [LaTeX 源码](paper/README.md) · [英文首页](README.md)

研究对象为至少两个顶点的有限简单无向连通图。记邻接矩阵与组合拉普拉斯矩阵按重数排列的次大特征值分别为 $\lambda_2(G)$、$\mu_2(G)$。

本研究确定联合极值函数

$$F(t)=\inf\{\mu_2(G):\lambda_2(G)\ge t\},\qquad t\in[0,2],$$

及全部极值图。

| 参数区间 | 结果 |
|---|---|
| $t=0$ | $F(0)=1$ |
| $0<t<1$ | 双星无限阶梯，累积于 1 |
| $t=1$ | $F(1)=(3+\sqrt5)/2$ |
| $1<t\le\sqrt3$ | $F(t)=3$，七类六顶点极值图 |
| $\sqrt3<t\le\lambda_2(G_4)$ | 二十级精确过渡阶梯 |
| $\lambda_2(G_4)<t<2$ | 从最小参数 $k=4$ 开始的周期六阶梯 |
| $t=2$ | $F(2)=2+\sqrt3$ |

另证明最优强化 $\mu_2^2\ge(8/\sqrt3)\lambda_2+1$ 和非星图的精确平方间隙 $5-2\sqrt5$。Cazenave 原猜想已有 Kramer 的公开证明；本研究重点是联合极值函数及强化结论。

24 页英文稿于北京时间 2026 年 11 月 27 日 23:01:50 提交 Hexagon，编号 **hexagon:2611.01220v1**。Hexagon 最后记录的状态为审核中，未声称通过同行评议。论文预印本可在 [Hexagon](https://hexagonmath.org/2611.01220v1) 查看。注意：下方 Zenodo DOI 对应配套复现软件存档，并非论文自身的 DOI。

[Hexagon 论文记录](https://hexagonmath.org/2611.01220v1) · [Zenodo 复现软件存档（DOI 10.5281/zenodo.24620192）](https://zenodo.org/records/24620192) · [统一数学证明](docs/UNIFIED_PROOF.zh.md) · [反例和勘误](docs/COUNTEREXAMPLES.zh.md) · [文献调查](docs/LITERATURE_NOTES.zh.md) · [复现说明](REPRODUCE.md) · [引用信息](CITATION.cff)

独立验证代码使用精确特征多项式、根计数与代数区间符号完成有限分类。[原始固定复现版本](https://github.com/V0idream/0019-spectral-envelope-reproducibility/tree/0429292efb836eb0f712994c51bd97b99ef96cfa) 保持不变。

Gemini、ChatGPT 和 Codex 实质参与数学探索、证明、反例检查及认证。人类贡献者负责研究组织和方向选择，并报告理解部分内容。证明包含计算机辅助认证，未声称 Lean 内核形式化或人类逐行审查。

代码采用 MIT 许可，论文、原创数据与说明采用 CC BY 4.0。
