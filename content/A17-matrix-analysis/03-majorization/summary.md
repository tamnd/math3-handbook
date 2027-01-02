---
title: Summary
---

- $x \prec y$ when $S_k(x) \le S_k(y)$ for all $k$ and the totals agree. The even list is the least one with a given total.
- $x \prec y$ exactly when T-transforms $tI + (1 - t)P_{jk}$ take $y$ to $x$, and exactly when $x = Dy$ with $D$ doubly stochastic.
- Hall's theorem gives Birkhoff's theorem: the doubly stochastic matrices are the convex combinations of the permutation matrices, and these are the extreme points.
- The theorem of Hardy, Littlewood and Pólya: $x \prec y$ exactly when $x$ lies in the convex hull of the permutations of $y$, and exactly when $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ for each convex $\varphi$.
- A Schur-convex function respects the order. For a symmetric differentiable $f$ the test is $(x_i - x_j)(\partial_i f - \partial_j f) \ge 0$. The entropy is Schur-concave.
- $x \prec_w y$ holds exactly when $x \le u \prec y$ for some $u$, and exactly when $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ for each convex increasing $\varphi$. For lists with entries $\ge 0$, $x \prec_{w \log} y$ gives $x \prec_w y$ and $x^p \prec_w y^p$.
- Muirhead: $M_a \le M_b$ on positive lists exactly when $a \prec b$. The AM-GM inequality is the case $(1, \dots, 1) \prec (n, 0, \dots, 0)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x^\downarrow$ | the entries of $x$ in decreasing order | @sec:majz-opening |
| $x^\uparrow$ | the entries of $x$ in increasing order | @sec:majz-opening |
| $S_k(x)$ | the sum of the $k$ largest entries of $x$ | @sec:majz-opening |
| $x \prec y$ | $x$ is majorized by $y$ | @sec:majz-order |
| $x \prec_w y$ | $x$ is weakly majorized by $y$ | @sec:majz-weak |
| $x \prec_{w \log} y$ | $x$ is weakly log-majorized by $y$ | @sec:majz-weak |
| $x \prec_{\log} y$ | $x$ is log-majorized by $y$ | @sec:majz-weak |
