---
title: Summary
---

- A centred Gaussian vector is a family $\langle g, t_i \rangle$, and the mean of its maximum depends only on the canonical metric $d(s, t) = \lVert X_s - X_t \rVert_{L^2}$ (@def:gcp-canonical-metric).
- Along the path $Z_u = \sqrt u \, X + \sqrt{1-u} \; Y$ the derivative of $\mathbb{E} f(Z_u)$ is $\frac12 \sum_{i,j} (\Sigma^X_{ij} - \Sigma^Y_{ij}) \, \mathbb{E} \, \partial_i \partial_j f(Z_u)$ (@lem:gcp-interpolation).
- Smaller distances give a smaller maximum: in law if the variances agree (@thm:gcp-slepian), and always in the mean (@thm:gcp-sudakov-fernique).
- For minima of maxima the distances inside a row and between two rows act in opposite directions (@thm:gcp-gordon).
- $\sqrt m - \sqrt n \le \mathbb{E} s_n(G) \le \mathbb{E} s_1(G) \le \sqrt m + \sqrt n$ for $m \ge n$, with tails $e^{-\tau^2/2}$ (@thm:gcp-gaussian-matrix).
- $\mathbb{E} \sup_t X_t \ge c \, \varepsilon \sqrt{\log N(T, d, \varepsilon)}$ for each $\varepsilon > 0$ (@thm:gcp-sudakov).
- A polytope with $V$ vertices and a diameter of at most $1$ has $N(K, \varepsilon) \le V^{\lceil 1/\varepsilon^2 \rceil}$ in every dimension (@lem:gcp-maurey).
- The kernel of an $m \times n$ Gaussian matrix misses a closed set $T$ on the sphere, up to a probability of $e^{-(a_m - w(T))^2/2}$, if $w(T) < a_m$ (@thm:gcp-escape).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d(s, t)$ | the canonical metric of a process, $d_X$ for the process $X$ | @sec:gcp-opening |
| $Z_u$ | the path from $Y$ to $X$, $0 \le u \le 1$ | @sec:gcp-interpolation |
| $F_\beta$ | the smooth maximum, $\frac1\beta \log \sum_i e^{\beta x_i}$ | @sec:gcp-sudakov-fernique |
| $a_k$ | the mean length of a standard Gaussian vector in $\mathbb{R}^k$ | @sec:gcp-matrices |
| $w(T)$ | the Gaussian width of $T$ | @sec:gcp-width |
