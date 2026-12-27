---
title: Summary
---

- A kernel estimate with $h = n^{-1/(2\beta + 1)}$ has a squared error of at most the order $n^{-2\beta/(2\beta + 1)}$ over a Hölder class (@thm:mnlb-kernel-upper). Local polynomials have this rate for regression, also at the ends (@thm:mnlb-local-polynomial).
- An estimate with a small error gives a test (@lem:mnlb-reduction). Two parameters at the distance $2s$ give the bound $\frac{s^2}{2} (1 - d_{TV})$ for the worst risk (@thm:mnlb-le-cam). So the rate at a point cannot be improved (@thm:mnlb-point-lower).
- Many hypotheses need Fano's bound (@lem:mnlb-fano) and many words with large distances (@lem:mnlb-varshamov-gilbert). They give the rate for the integrated error (@thm:mnlb-l2-lower).
- Assouad's lemma (@thm:mnlb-assouad) turns a cube of $2^m$ laws into $m$ tests.
- Over an ellipsoid the projection has the minimax rate (@thm:mnlb-projection). The best linear rule has the weights $(1 - \mu a_j)_+$ (@prop:mnlb-linear-minimax), and in the limit no other rule is better (@thm:mnlb-pinsker, stated).
- Soft thresholds at $\sqrt{2 \ln d}$ come within a factor $2 \ln d + 1$ of an oracle, up to one more unit of risk (@thm:mnlb-oracle). So one rule has nearly the rate of every ellipsoid (@cor:mnlb-adaptive).
- Private answers lose information (@lem:mnlb-privacy-contraction). For a proportion the largest error has the order $\frac{1}{n(e^\varepsilon - 1)^2}$ for $\varepsilon \le 1$ and $n(e^\varepsilon - 1)^2 \ge \frac{16}{9}$ (@prop:mnlb-private-mean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma(\beta, L)$ | Hölder class | @sec:mnlb-kernel |
| $\mathcal{P}(\beta, L)$ | densities in the Hölder class | @sec:mnlb-kernel |
| $l$ | largest integer that is strictly smaller than $\beta$ | @sec:mnlb-kernel |
| $w_i$ | weights of a local polynomial | @sec:mnlb-regression |
| $d_H(w, w')$ | Hamming distance of two words | @sec:mnlb-fano |
| $\Theta(\beta, Q)$ | Sobolev ellipsoid | @sec:mnlb-series |
| $\varepsilon$ | noise level | @sec:mnlb-series |
| $P_\beta$ | Pinsker's constant | @sec:mnlb-series |
| $s_\lambda$ | soft threshold | @sec:mnlb-adaptation |
| $\varepsilon$ | level of privacy | @sec:mnlb-privacy |
| $\mathrm{CV}(h)$ | criterion of cross-validation | @sec:mnlb-computing |
