---
title: Summary
---

- A code is perfect when the balls of radius $t$ around its words fill the space. Then $M \, V_q(n, t) = q^n$ and $d = 2t + 1$.
- $\operatorname{Ham}(r, q)$ has one column for each class of proportional vectors of $\mathbb{F}_q^r$. It is perfect with $d = 3$, and the syndrome names the position and the size of the error.
- Extending keeps $k$, and for a binary code with odd $d$ it gives $d + 1$. Puncturing with $d \ge 2$ keeps $k$ and lowers $d$ by at most 1. Shortening lowers $k$ by at most 1 and keeps $d$ or raises it.
- The simplex code is the dual of the Hamming code. All its nonzero words have weight $q^{r-1}$.
- $\mathcal{G}_{24}$ is a self-dual $[24, 12, 8]$ code, and $\mathcal{G}_{12}$ is a self-dual $[12, 6, 6]_3$ code. Punctured at one position they give the perfect codes $\mathcal{G}_{23}$ and $\mathcal{G}_{11}$.
- Over alphabets of prime power size every perfect code is trivial or has the parameters of a Hamming or a Golay code.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Ham}(r, q)$ | the Hamming code of redundancy $r$ over $\mathbb{F}_q$ | @sec:hgol-hamming |
| $\widehat{C}$, $\widehat{d}$ | the extended code of $C$ and its minimum distance | @sec:hgol-modify |
| $\mathcal{G}_{24}$, $\mathcal{G}_{23}$ | the extended and the binary Golay code | @sec:hgol-golay |
| $B$ | the bordered circulant of $\mathcal{G}_{24}$ | @sec:hgol-golay |
| $\mathcal{G}_{12}$, $\mathcal{G}_{11}$ | the extended and the ternary Golay code | @sec:hgol-ternary |
| $S$ | the matrix of signs of $\mathcal{G}_{12}$ | @sec:hgol-ternary |
