# The Exact Joint Spectral Envelope of the Second-Largest Adjacency and Laplacian Eigenvalues

**Qirui Zhu · Jiayuan Wang**

[Paper preprint on Hexagon](https://hexagonmath.org/2611.01220v1) · [Reproducibility archive on Zenodo (DOI)](https://doi.org/10.5281/zenodo.24620192) · [Read the paper (PDF)](paper/paper.pdf) · [LaTeX sources](paper/README.md) · [Reproduce the results](REPRODUCE.md) · [中文介绍](README.zh-CN.md)

## Overview

For finite simple undirected connected graphs on at least two vertices, let $\lambda_2(G)$ and $\mu_2(G)$ denote the second-largest adjacency and combinatorial Laplacian eigenvalues, counting multiplicity. We determine

$$F(t)=\inf\{\mu_2(G):\lambda_2(G)\ge t\},\qquad 0\le t\le 2,$$

and classify all minimizers.

The problem originates in Cazenave's spectral inequality, previously proved by Alexander M. Kramer. This manuscript studies the joint extremal function and sharp strengthenings; it does not claim established publication priority.

## Main results

- For $0<t<1$, double-star minimizers form an infinite staircase accumulating at 1.
- $F(0)=1$, $F(1)=(3+\sqrt5)/2$, and $F(t)=3$ for $1<t\le\sqrt3$.
- Above $\sqrt3$, twenty finite transition levels are followed by an infinite six-level pattern, beginning at the smallest possible index $k=4$.
- $F(2)=2+\sqrt3$; the manuscript classifies all minimizers.
- The sharp strengthened inequality is $\mu_2^2\ge(8/\sqrt3)\lambda_2+1$. The sharp nonstar gap in Cazenave's original quadratic inequality is $5-2\sqrt5$.

## Manuscript

The 24-page manuscript was submitted to Hexagon on 27 November 2026 (15:01:50 UTC), identifier **hexagon:2611.01220v1**. The last recorded authenticated Hexagon status was *under review*. The manuscript is publicly available as a preprint at [Hexagon](https://hexagonmath.org/2611.01220v1). The Zenodo DOI below identifies the companion reproducibility software archive, not the manuscript itself. Submission and computational verification do not constitute external peer review.

- [Hexagon preprint record](https://hexagonmath.org/2611.01220v1)
- [Zenodo reproducibility archive (software DOI 10.5281/zenodo.24620192)](https://zenodo.org/records/24620192)
- [Submitted PDF](paper/paper.pdf)
- [Hexagon TeX ZIP](paper/hexagon_submission.zip)
- [arXiv-compatible archive](paper/arxiv_submission.tar.gz) (prepared, not submitted)
- [Editable LaTeX sources and build notes](paper/README.md)
- [Unified proof (Chinese)](docs/UNIFIED_PROOF.zh.md) · [Counterexamples and corrections](docs/COUNTEREXAMPLES.zh.md) · [Literature notes](docs/LITERATURE_NOTES.zh.md)

## Reproducibility

The independent verifier reconstructs the finite search from integer matrices, with no floating-point spectral comparisons. It checks 2,450 rooted branches, 307 residual combinations, 198 trees, 2,459 labelled supergraph states, 795 budget vectors, twenty transition levels and seventeen symbolic dominance rules.

```sh
python -m pip install -r requirements.txt
python -u verify_independent.py --certificate certificates.regenerated.json
python -c "from pathlib import Path; assert Path('certificates.json').read_bytes() == Path('certificates.regenerated.json').read_bytes()"
```

Use CPython 3.12.10 and pinned dependencies. See [REPRODUCE.md](REPRODUCE.md) for details. The original [manuscript-cited snapshot](https://github.com/V0idream/0019-spectral-envelope-reproducibility/tree/0429292efb836eb0f712994c51bd97b99ef96cfa) remains unchanged. [SHA256SUMS](SHA256SUMS) checks the original reproduction files (the original README is preserved as REPRODUCTION_README.md); [paper/SHA256SUMS](paper/SHA256SUMS) checks the three manuscript artifacts.

## Citation and provenance

See [CITATION.cff](CITATION.cff). Cite the manuscript using its Hexagon preprint record; cite the Zenodo DOI when referring to the reproducibility software archive. Human contributors directed and organized the research and reported understanding parts of it. Gemini contributed mathematical exploration and proof development; ChatGPT contributed coordination, counterexample search and review; Codex independently reconstructed the exact verification, audited and revised arguments, and prepared the paper. No human line-by-line verification of every proof or proof-assistant kernel formalization is claimed.

Python code: [MIT](LICENSE-CODE.txt). Manuscript, original data and explanatory materials: [CC BY 4.0](LICENSE-DATA.md). Third-party references retain their rights.
