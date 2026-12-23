---
title: Summary
---

- $P(T, 2\varepsilon) \le N(T, \varepsilon) \le P(T, \varepsilon)$ (@prop:rmn-packing), and the unit sphere has a net with at most $(1 + 2/\varepsilon)^n$ points (@prop:rmn-volume).
- The largest value of $\lvert \langle Ax, y \rangle \rvert$ on two $\varepsilon$-nets gives $\lVert A \rVert$ up to the factor $1/(1 - 2\varepsilon)$ (@lem:rmn-net-norm).
- Independent entries with mean $0$ and $\psi_2$ norms of at most $K$ give $\lVert A \rVert \le CK(\sqrt m + \sqrt n + t)$ with a probability of at least $1 - 2e^{-t^2}$ (@thm:rmn-upper).
- Independent isotropic rows give $\lvert s_k(A) - \sqrt m \rvert \le CK^2(\sqrt n + t)$ for all $k$ with the same probability (@thm:rmn-two-sided). For $m \ge CK^4 n/\delta^2$ the matrix $A/\sqrt m$ is nearly an isometry (@cor:rmn-isometry).
- A quadratic form $\langle X, AX \rangle$ differs from its mean by $t$ or more with a probability of at most $2e^{-cM}$, where $M = \min(t^2/(K^4 \lVert A \rVert_F^2), t/(K^2 \lVert A \rVert))$ (@thm:rmn-hanson-wright).
- The angle of an eigenvector changes by at most $2 \lVert S - T \rVert$ divided by the gap, measured by the sine (@thm:rmn-davis-kahan). So the second eigenvector finds two groups with at most $C/\mu^2$ errors (@thm:rmn-communities).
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
