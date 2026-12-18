---
title: Summary
---

- An outer measure on a metric space is metric if it adds on sets at positive distance (@def:haus-metric-outer). Then every Borel set passes the test of Carathéodory (@thm:haus-metric-borel).
- The Hausdorff measure $\mathcal{H}^s(E)$ is the limit as $\delta \to 0$ of the least sums $\sum_j (\operatorname{diam} U_j)^s$ over δ-covers of $E$ (@def:haus-measure). It is a metric outer measure, so a measure on the Borel sets (@thm:haus-properties). $\mathcal{H}^0$ is counting measure (@prop:haus-counting).
- A Lipschitz map with constant $L$ multiplies $\mathcal{H}^s$ by at most $L^s$, an isometry keeps it, and a similarity of ratio $r$ multiplies it by $r^s$ (@prop:haus-lipschitz, @prop:haus-scaling). On $\mathbb{R}$, $\mathcal{H}^1 = m^*$. On Euclidean $\mathbb{R}^n$, $\mathcal{H}^n = \kappa_n m_n$ with $1 \le \kappa_n \le n^{n/2}$ (@prop:haus-lebesgue-line). In fact $\kappa_n = 2^n/\alpha_n$, which we state without proof. With the distance $d_\infty$, $\mathcal{H}^n = m_n$.
- $\mathcal{H}^s(E)$ jumps from $\infty$ to $0$ at one value of $s$, the Hausdorff dimension (@thm:haus-jump, @def:haus-dimension). It is monotone, countably stable and not raised by Lipschitz maps (@prop:haus-countable-stability). Countable sets have dimension $0$, and nonempty open sets of $\mathbb{R}^n$ have dimension $n$. Curves of class $C^1$ with nonvanishing derivative have dimension $1$ (@ex:haus-dimension-examples).
- The similarity dimension of ratios $r_i$ is the root $s$ of $\sum_i r_i^s = 1$ (@def:haus-similarity-dimension, @alg:haus-similarity). The attractor $F$ of similarities has $\mathcal{H}^s(F) \le (\operatorname{diam} F)^s$. Under the open set condition, $\dim_H F = s$, which we state without proof (@thm:haus-self-similar).
- The mass distribution principle gives lower bounds (@thm:haus-mass-distribution). With the Cantor measure it gives $\frac12 \le \mathcal{H}^s(C) \le 1$ for $s = \log 2/\log 3$ (@prop:haus-cantor).
- The box-counting dimension counts the cubes of one grid of side $\delta$ that meet a set (@def:haus-box-dimension), and $\dim_H \le \underline{\dim}_B \le \overline{\dim}_B$ (@thm:haus-box-compare). The rationals of $[0, 1]$ have box-counting dimension $1$ and Hausdorff dimension $0$. For a self-similar set with equal ratios and the open set condition the two agree, and the slope of a log-log fit estimates them (@alg:haus-box-count).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{diam} A$, $\operatorname{dist}(A, B)$ | the diameter of a set, and the distance between two sets | @sec:haus-metric-outer |
| $\mathcal{H}^s_\delta$, $\mathcal{H}^s$ | the Hausdorff sums with covers of diameter at most $\delta$, and the $s$-dimensional Hausdorff measure | @sec:haus-measure |
| $\alpha_n$, $\kappa_n$ | the volume of the unit ball of $\mathbb{R}^n$, and the constant with $\mathcal{H}^n = \kappa_n m_n$ | @sec:haus-measure |
| $m_n(E)$ | the Lebesgue measure of a set $E \subseteq \mathbb{R}^n$, from Chapter 3 | @sec:haus-measure |
| $\dim_H E$ | the Hausdorff dimension of $E$ | @sec:haus-dimension |
| $\varphi(s)$ | the sum $\sum_i r_i^s$ of the powers of the ratios | @sec:haus-self-similar |
| $\mu_c$ | the Cantor measure, with distribution function the Cantor function $c$ | @sec:haus-self-similar |
| $N_\delta(E)$ | the number of grid cubes of side $\delta$ that meet $E$ | @sec:haus-box |
| $\underline{\dim}_B E$, $\overline{\dim}_B E$, $\dim_B E$ | the lower, upper and plain box-counting dimensions | @sec:haus-box |
