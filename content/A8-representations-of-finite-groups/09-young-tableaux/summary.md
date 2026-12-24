---
title: Summary
---

- A Young tableau fills a diagram with $1, \dots, n$, and it is standard when its rows and columns increase. The row group $R_t$ fixes the tabloid $\{t\}$, and the column group $C_t$ meets $R_t$ in $1$ (@def:ytab-tableau, @def:ytab-standard, @def:ytab-row-column-groups).
- The polytabloid $e_t = \sum_{q \in C_t}\varepsilon(q)\{qt\}$ satisfies $\sigma e_t = e_{\sigma t}$, and the Specht module $S^\lambda$ is their span in $M^\lambda$ (@def:ytab-polytabloid, @lem:ytab-polytabloid-action, @def:ytab-specht).
- Every submodule of $M^\lambda$ contains $S^\lambda$ or is orthogonal to it. So $S^\lambda$ is irreducible with the character $\chi^\lambda$, and it can be written with rational matrices (@lem:ytab-submodule, @thm:ytab-irreducible, @cor:ytab-rational).
- The polytabloids of the standard tableaux form a basis of $S^\lambda$, by dominance of tabloids and Garnir relations. So $\chi^\lambda(1) = f^\lambda$, with integer matrices (@lem:ytab-dominance-tabloids, @prop:ytab-garnir, @thm:ytab-standard-basis, @cor:ytab-dimension).
- The restriction of $\chi^\lambda$ to $S_{n - 1}$ is the sum of the $\chi^\mu$ for the $\mu$ that $\lambda$ covers, and $\sum_\lambda (f^\lambda)^2 = n!$ (@thm:ytab-branching, @prop:ytab-sum-squares).
- $\xi^\mu = \sum_\lambda K_{\lambda\mu}\chi^\lambda$, where the Kostka number counts the fillings with content $\mu$ whose rows increase weakly and whose columns increase strictly (@def:ytab-kostka, @thm:ytab-young-rule).
- $f^\lambda = n!/\prod h(i, j)$, proved by the hook walk (@def:ytab-hook, @thm:ytab-hook-length).
- $\chi^\lambda$ at a class is a signed sum over border strips, and at an $n$-cycle it is $(-1)^k$ on the hooks $(n - k, 1^k)$ and $0$ elsewhere (@def:ytab-border-strip, @thm:ytab-murnaghan-nakayama, @prop:ytab-n-cycle).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $t(i, j)$ | the number in the box $(i, j)$ of a tableau $t$ | @sec:ytab-opening |
| $R_t$, $C_t$ | the row group and the column group of a tableau $t$ | @sec:ytab-opening |
| $\kappa_t$ | the signed sum of the column group of $t$ in the group algebra | @sec:ytab-specht |
| $e_t$ | the polytabloid of a tableau $t$ | @sec:ytab-specht |
| $S^\lambda$ | the Specht module of the partition $\lambda$ | @sec:ytab-specht |
| $K_{\lambda\mu}$ | the Kostka number | @sec:ytab-rules |
| $h(i, j)$ | the hook length of the box $(i, j)$ | @sec:ytab-hooks |
| $\operatorname{ht}(\gamma)$ | the height of a border strip, its number of rows minus one | @sec:ytab-mn |
