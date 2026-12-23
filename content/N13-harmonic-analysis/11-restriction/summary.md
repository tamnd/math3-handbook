---
title: Summary
---

- A bound $\lVert \hat f \rVert_{L^q(\mu)} \le C \lVert f \rVert_p$ gives values of $\hat f$ on a surface (@def:hrs-restriction). For a hyperplane it holds only for $p = 1$ (@prop:hrs-hyperplane).
- For $q = 2$ the bounds for $R$, $E$ and $f \mapsto f * \check\mu$ are equivalent (@lem:hrs-tt-star).
- The constant $1$ on the sphere gives the condition $p < \frac{2n}{n+1}$. A small cap and its dual tube give $\frac{n+1}{p'} \le \frac{n-1}{q}$ (@prop:hrs-knapp).
- For a surface with nonzero Gauss curvature and $q = 2$ the bound holds exactly for $1 \le p \le \frac{2(n+1)}{n+3}$ (@thm:hrs-stein-tomas). The proof cuts the kernel along one variable, interpolates on each slice, and adds the slices with the Hardy-Littlewood-Sobolev inequality.
- For $\partial_t u = i\Delta u$ the norm of $u$ in $L^q(\mathbb{R}^{n+1})$, $q = \frac{2(n+2)}{n}$, is at most $C \lVert f \rVert_2$ (@thm:hrs-strichartz). The best constants are $12^{-1/12}$ for $n = 1$ and $2^{-1/2}$ for $n = 2$.
- For curves with curvature in the plane the bound holds for $p < \frac43$ and $q \le \frac{p'}{3}$ (@thm:hrs-plane).
- For $p \le \frac{2(n+1)}{n+3}$ and for the dual exponents the Bochner-Riesz means of order $a > a(p)$ are bounded on $L^p$ (@thm:hrs-bochner-riesz).
- If the frequencies of $P$ are integer points on one circle, $\lVert P \rVert_4 \le 3^{1/4} \lVert P \rVert_2$ (@thm:hrs-zygmund).
- @alg:hrs-extension computes $Eg$ on the circle by a sum, and @alg:hrs-energy the fourth power of the $L^4$ norm by counting.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Rf$ | the restriction of $\hat f$ to a surface | @sec:hrs-tt-star |
| $Eg$ | the extension of a function $g$ on a surface | @sec:hrs-tt-star |
| $\check\mu$ | the inverse transform of a measure $\mu$ | @sec:hrs-tt-star |
| $S_\delta$ | a cap of radius $\delta$ on the unit sphere | @sec:hrs-necessary |
| $B_R^a f$ | the Bochner-Riesz mean of order $a$ with the radius $R$ | @sec:hrs-bochner-riesz |
| $m_a$, $K_a$ | the multiplier $(1 - \lvert \xi \rvert^2)^a$ on the unit ball and its kernel | @sec:hrs-bochner-riesz |
