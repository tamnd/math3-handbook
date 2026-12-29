---
title: Summary
---

- For Boolean $f$, $\hat{f}(S) = 1 - 2 \operatorname{dist}(f, \chi_S)$ (@prop:tlrn-distance). The BLR test reads $f(x)$, $f(y)$ and $f(xy)$ and accepts with probability $\frac{1}{2} + \frac{1}{2} \sum_S \hat{f}(S)^3$ (@lem:tlrn-blr-acceptance). It rejects with probability at least the distance to the nearest parity (@thm:tlrn-blr).
- Close to a parity, the vote $f(y) f(xy)$ gives $\chi_S(x)$ with probability at least $1 - 2\delta$ at every $x$ (@prop:tlrn-self-correction). At most $1/\theta^2$ coefficients have $\lvert \hat{f}(S) \rvert \ge \theta$ (@prop:tlrn-large-coefficients).
- The BLR test with the election test is a test for a dictator: rejection $\delta < \frac{1}{8}$ gives distance at most $\delta$ to some $x_i$ (@thm:tlrn-dictator). With noise, the BLR test accepts with probability $\frac{1}{2} + \frac{1}{2} \sum_S \rho^{\lvert S \rvert} \hat{f}(S)^3$ (@prop:tlrn-noise-test).
- A function is $\varepsilon$-concentrated up to degree $\mathbf{I}[f]/\varepsilon$ (@prop:tlrn-influence), up to degree $1/\delta$ with $\varepsilon = 2.313 \operatorname{NS}_\delta[f]$ (@prop:tlrn-noise), and up to degree $\log_2(s/\varepsilon)$ for a tree of size $s$ (@prop:tlrn-tree).
- The low-degree algorithm estimates the $N$ coefficients of a family from $\lceil (2N/\varepsilon) \ln(2N/\eta) \rceil$ random examples. With $\varepsilon$-concentration, $\operatorname{sgn} g$ has error below $2\varepsilon$ with probability at least $1 - \eta$ (@thm:tlrn-low-degree).
- Increasing functions, halfspaces and DNFs of width $w$ are concentrated on low degrees (@cor:tlrn-monotone, @cor:tlrn-halfspaces, @prop:tlrn-dnf-influence), so they are learnable in time $n^{O(\sqrt{n}/\varepsilon)}$, $n^{O(1/\varepsilon^2)}$ and $n^{O(w/\varepsilon)}$. Circuits of small depth are concentrated too (@thm:tlrn-lmn, stated without proof).
- With queries, the search of Goldreich and Levin finds every $S$ with $\lvert \hat{f}(S) \rvert \ge \theta$, and no $S$ with $\lvert \hat{f}(S) \rvert \le \frac{\theta}{2}$, with $\operatorname{poly}(n, 1/\theta) \log(1/\eta)$ queries (@thm:tlrn-goldreich-levin).
- A tree of size $s$ has $\lVert \hat{f} \rVert_1 \le s$ (@prop:tlrn-one-norm), and the functions with $\lVert \hat{f} \rVert_1 \le s$ are learnable with queries in time polynomial in $n$, $s$ and $1/\varepsilon$ (@thm:tlrn-kushilevitz-mansour). A parity of more than $d$ bits gives no signal to the estimates of degree at most $d$ (@prop:tlrn-parity).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{dist}(f, g)$ | the fraction of the points where $f(x) \ne g(x)$ | @sec:tlrn-blr |
| $\operatorname{sgn} t$ | the sign of $t$, with $\operatorname{sgn} 0 = 1$ | @sec:tlrn-low-degree |
| $W_{S \mid k}[f]$ | the weight of the sets $U$ with $U \cap [k] = S$ | @sec:tlrn-goldreich-levin |
| $\lVert \hat{f} \rVert_1$ | the Fourier 1-norm $\sum_S \lvert \hat{f}(S) \rvert$ | @sec:tlrn-one-norm |
