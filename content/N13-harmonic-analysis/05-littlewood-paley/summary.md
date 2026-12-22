---
title: Summary
---

- The sums $\sum_{j \le N} e_{2^j}$ and $\sum_{j \le N} e_j$ have the same norm in $L^2$. In $L^4$ the first stays of the size $\sqrt N$, and the second is larger by a factor of the size $N^{1/4}$ (@ex:hlp-opening).
- Sums $\sum a_j r_j$ with random signs have equivalent norms in all $L^p$ with $0 < p < \infty$ (@thm:hlp-khinchin). So a bounded linear operator on $L^p$ is bounded on lists of functions (@prop:hlp-marcinkiewicz-zygmund).
- The pieces $\Delta_j f$ add up to $f$ (@prop:hlp-decomposition), and for $1 < p < \infty$ the norms of $Sf$ and $f$ in $L^p$ are equivalent (@thm:hlp-littlewood-paley). The upper bound is a singular integral with values in $\ell^2$, and the lower bound follows by duality.
- On the line sharp cuts at the powers of $2$ give the same result (@thm:hlp-sharp). For arbitrary intervals only $p \ge 2$ is possible (@rem:hlp-rubio).
- For $1 < p, r < \infty$ the maximal functions of a list satisfy the bound of $L^p$ with values in $\ell^r$ (@thm:hlp-fefferman-stein). At $r = 1$ it fails (@ex:hlp-many-intervals).
- The norms of $g(f)$, $Af$ and $f$ in $L^p$ are equivalent for $1 < p < \infty$, and $\lVert g(f) \rVert_2 = \frac12 \lVert f \rVert_2$ (@thm:hlp-g-function).
- If the frequencies of $f$ lie in $|\xi| \le R$, each derivative costs a factor $R$, and the step from $L^p$ to $L^q$ a factor $R^{n(1/p - 1/q)}$ (@prop:hlp-bernstein).
- $f$ is in $H^s$ when $\sum_j 2^{2js} \lVert \Delta_j f \rVert_2^2$ is finite. For $0 < \gamma < 1$, a bounded $f$ is in $C^{0,\gamma}$ exactly when $\lVert \Delta_j f \rVert_\infty \le C 2^{-j\gamma}$ (@thm:hlp-holder).
- For $f \in L^p(\mathbb{T})$, $1 < p < \infty$, $S_{2^j} f \to f$ almost everywhere (@thm:hlp-lacunary). Lacunary series have equivalent norms in all $L^p$ with $p < \infty$ (@prop:hlp-lacunary-series).
- The fast Fourier transform computes the pieces (@alg:hlp-pieces), and the slope of the logarithms of their sizes gives the Hölder exponent (@alg:hlp-exponent).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r_j$ | the Rademacher functions | @sec:hlp-khinchin |
| $\Delta_j f$ | the piece of $f$ at the frequencies of size $2^j$ | @sec:hlp-decomposition |
| $\Delta_{<j} f$ | the sum of the pieces below $j$ | @sec:hlp-decomposition |
| $Sf$ | the square function of $f$ | @sec:hlp-decomposition |
| $S_I f$ | the part of $f$ with the frequencies in $I$ | @sec:hlp-sharp |
| $D_j f$ | the sharp piece of $f$ | @sec:hlp-sharp |
| $g(f)$ | the function of Littlewood and Paley from the Poisson extension | @sec:hlp-g-function |
| $Af$ | the area integral | @sec:hlp-g-function |
| $[f]_\gamma$ | the Hölder seminorm | @sec:hlp-norms |
| $V_j f$ | the smooth partial sum on the circle | @sec:hlp-lacunary |
