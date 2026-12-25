---
title: Summary
---

- $P(T, 2\varepsilon) \le N(T, \varepsilon) \le P(T, \varepsilon)$ (@prop:rmn-packing), and the unit sphere has a net with at most $(1 + 2/\varepsilon)^n$ points (@prop:rmn-volume).
- Two $\varepsilon$-nets give $\lVert A \rVert$ up to the factor $1/(1 - 2\varepsilon)$ (@lem:rmn-net-norm).
- Independent sub-Gaussian entries with mean $0$ give $\lVert A \rVert \le CK(\sqrt m + \sqrt n + t)$ with a probability of at least $1 - 2e^{-t^2}$ (@thm:rmn-upper).
- Independent isotropic sub-Gaussian rows give $\lvert s_k(A) - \sqrt m \rvert \le CK^2(\sqrt n + t)$ for all $k$ with the same probability (@thm:rmn-two-sided). So tall matrices are nearly isometries (@cor:rmn-isometry).
- The tail bound for a quadratic form is first Gaussian, with $\lVert A \rVert_F$, and then exponential, with $\lVert A \rVert$ (@thm:rmn-hanson-wright).
- The sine of the angle between the eigenvectors number $k$ of $S$ and $T$ is at most $2 \lVert S - T \rVert$ divided by the gap (@thm:rmn-davis-kahan). The second eigenvector finds two groups with at most $C/\mu^2$ errors, with a probability of at least $1 - 2e^{-n}$ (@thm:rmn-communities).
- For a square Gaussian matrix $\mathbb{P}(s_n(G) \le \varepsilon/\sqrt n) \le C\varepsilon$ (@thm:rmn-smallest).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_k(A)$ | the singular values of $A$, $s_1(A) \ge \cdots \ge s_n(A)$ | @sec:rmn-opening |
| $N(T, d, \varepsilon)$ | the covering number of $T$, with open balls and centres in $T$ | @sec:rmn-covering |
| $P(T, d, \varepsilon)$ | the packing number of $T$ | @sec:rmn-covering |
| $d_H(u, v)$ | the Hamming distance, the number of places where $u$ and $v$ differ | @sec:rmn-covering |
| $V(n, r)$ | the number of points in a Hamming ball of radius $r$ | @sec:rmn-covering |
| $\bar A$ | the mean of the table $A$ of a network | @sec:rmn-communities |
| $\gamma$ | the distance of an eigenvalue from the others | @sec:rmn-communities |
| $G$ | a square matrix of independent $N(0, 1)$ entries | @sec:rmn-square |
