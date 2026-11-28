# Manuscript

This directory preserves the author-approved 24-page English manuscript and its submission archives, licensed under CC BY 4.0.

- [PDF](paper.pdf)
- [Hexagon source ZIP](hexagon_submission.zip)
- [arXiv-compatible source archive](arxiv_submission.tar.gz)
- [Editable LaTeX source](main.tex), [bibliography](references.bib), [figures](figures/), and [sections](sections/)

Build from this directory with Tectonic 0.17.0+20260731 or a compatible TeX installation:

```sh
tectonic --keep-logs --keep-intermediates main.tex
```

The paper uses AMS LaTeX, TikZ and PGFPlots. The precomputed figure data are included; no Python step is required to compile. The independent verification code and certificate are at the repository root. Both source archives were independently extracted and compiled during manuscript preparation, each producing 24 pages. Use [SHA256SUMS](SHA256SUMS) to verify the three original manuscript artifacts. The arXiv package has been prepared but not submitted.
