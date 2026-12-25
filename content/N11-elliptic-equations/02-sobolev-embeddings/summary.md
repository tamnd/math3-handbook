---
title: Summary
---

- Scaling allows $\lVert u \rVert_{L^q} \le C \lVert \nabla u \rVert_{L^p}$ on $\mathbb{R}^n$ only for $p < n$ and $\frac1q = \frac1p - \frac1n$ (@prop:esm-scaling). This number $q$ is the Sobolev exponent $p^* = \frac{np}{n-p}$. In space $2^* = 6$.
- A body with small shadows has a small volume: $|E|^{n-1} \le \prod_i |E_i|$ (@lem:esm-loomis-whitney).
- For $1 \le p < n$ the gradient in $L^p$ bounds $u$ in $L^{p^*}(\mathbb{R}^n)$ (@thm:esm-sobolev). The case $p = 1$ uses integrals along lines, and the case $p > 1$ uses it for a power of $|u|$.
- A function minus its mean over a convex set is at most a constant times the Riesz potential of $|\nabla u|$ (@lem:esm-riesz-potential). For $p > n$ this gives Hölder continuity with the exponent $1 - \frac np$ (@thm:esm-morrey).
- On a Lipschitz domain $k - \frac np$ decides: below $0$ we get $L^q$ for $\frac1q \ge \frac1p - \frac kn$, at $0$ every finite $q$, above $0$ a space $C^{m,\gamma}(\bar U)$ (@thm:esm-embedding).
- The embedding into $L^q(U)$ is compact for $q < p^*$ (@thm:esm-rellich-kondrachov). Concentration, translation to infinity and oscillation are the ways to lose compactness (@ex:esm-lost).
- On a connected Lipschitz domain $\lVert u - u_U \rVert_{L^p} \le C \lVert \nabla u \rVert_{L^p}$ (@thm:esm-poincare-wirtinger). On balls the constant is $C r$ (@cor:esm-sobolev-poincare). A thin corridor makes it large (@ex:esm-dumbbell). A function that is $0$ on a large set needs no mean (@prop:esm-zero-set).
- For $p = n$ the function $\exp(c |u|^{n/(n-1)})$ is integrable (@thm:esm-trudinger).
- The best constant for $n = 3$ and $p = 2$ is $0.42726$, with the extremal function $(1 + |x|^2)^{-1/2}$ (@ex:esm-extremal). For $p = 1$ Sobolev's inequality is an isoperimetric inequality (@prop:esm-isoperimetric).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p^*$ | the Sobolev exponent $np/(n - p)$ of $p < n$ | @sec:esm-opening |
| $K_{n,p}$ | the constant in the Sobolev inequality of this chapter | @sec:esm-sobolev |
| $I_1 f$ | the Riesz potential of order 1 of $f$ | @sec:esm-morrey |
| $[u]_\gamma$ | the Hölder seminorm of $u$ with the exponent $\gamma$ | @sec:esm-morrey |
| $C^{m,\gamma}(\bar U)$ | the functions with $m$ derivatives, those of order $m$ Hölder continuous | @sec:esm-morrey |
| $u_E$ | the mean of $u$ over the set $E$ | @sec:esm-morrey |
| $S_n$ | the best constant in the Sobolev inequality for $p = 2$ | @sec:esm-best-constant |
