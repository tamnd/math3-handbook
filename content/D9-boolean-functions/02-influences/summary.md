---
title: Summary
---

- The influence $\operatorname{Inf}_i[f]$ of a Boolean $f$ is the probability that $i$ is a pivotal coordinate, $f(x) \ne f(x^{\oplus i})$. The total influence $\mathbf{I}[f]$ is the mean number of pivotal coordinates (@def:infl-influence).
- With the derivative $D_i f$, $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = \sum_{S \ni i} \hat{f}(S)^2$ and $\mathbf{I}[f] = \sum_k k \, W^k[f]$ (@prop:infl-fourier). For increasing Boolean $f$, $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$ (@prop:infl-monotone).
- The inequality of Poincaré $\operatorname{Var}(f) \le \mathbf{I}[f]$ holds with equality exactly for degree at most $1$ (@thm:infl-poincare).
- Among increasing Boolean functions of an odd number $n$ of bits, the majority has the largest total influence, about $\sqrt{2n/\pi}$ (@thm:infl-majority).
- A set of $a$ points has at most $\frac{1}{2} a \log_2 a$ inside edges, with equality for subcubes, so $\mathbf{I}[f] \ge 2 \alpha \log_2 (1/\alpha)$ (@thm:infl-edge-isoperimetry).
- With $s_w$ tribes of $w$ bits, the tribes function is nearly balanced, and each influence is $\frac{\ln n}{n}(1 + o(1))$ (@prop:infl-tribes).
- On a product of probability spaces, $\operatorname{Inf}_i[f] = \mathbb{E}[\operatorname{Var}_i f]$ and $\operatorname{Var}(f) \le \mathbf{I}[f]$ for $f \in L^2$ (@prop:infl-product).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Inf}_i[f]$ | the influence of the coordinate $i$ on $f$ | @sec:infl-influence |
| $\mathbf{I}[f]$ | the total influence of $f$, the sum of the influences of its coordinates | @sec:infl-influence |
| $\operatorname{MaxInf}[f]$ | the largest influence of a coordinate on $f$ | @sec:infl-influence |
| $D_i f$ | the discrete derivative of $f$ in the direction $i$ | @sec:infl-derivative |
| $L_i f$ | the Laplacian of $f$ in the direction $i$, the function $f - \mathbb{E}_i f$ | @sec:infl-derivative |
| $e(A)$ | the number of edges of the cube with both ends in the set $A$ | @sec:infl-edges |
| $\partial A$ | the edge boundary of a set $A$ of points of the cube, the edges with exactly one end in $A$ | @sec:infl-edges |
| $\mathrm{Tribes}_{w, s}$ | the tribes function with $s$ tribes of $w$ coordinates | @sec:infl-tribes |
| $\operatorname{Var}_i f$ | the variance of $f$ in the coordinate $i$, a function of the other coordinates | @sec:infl-product |
