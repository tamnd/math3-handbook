---
title: Summary
---

- $f_n \to f$ pointwise on $D$ when $f_n(x) \to f(x)$ at each $x \in D$ (@def:pointwise-convergence). Pointwise limits keep sums, products and inequalities (@prop:fs-pointwise-keeps), but not continuity ($x^n$), integrals (the tents $g_n$) or derivatives ($x^n/n$).
- $f_n \to f$ uniformly on $D$ when one $N$ works for all $x \in D$ (@def:uniform-convergence), that is when $\lVert f_n - f \rVert_D \to 0$ for the uniform norm $\lVert g \rVert_D = \sup_D |g|$ (@def:uniform-norm, @prop:fs-uniform-norm). To disprove it, find points $x_n$ with $|f_n(x_n) - f(x_n)| \ge \varepsilon$.
- Cauchy criterion: $(f_n)$ converges uniformly if and only if $|f_n(x) - f_m(x)| < \varepsilon$ for all $m, n \ge N$ and all $x$ (@prop:uniform-cauchy).
- A uniform limit of continuous functions is continuous (@thm:uniform-limit-continuous). Dini: a monotone sequence of continuous functions with a continuous pointwise limit on $[a, b]$ converges uniformly (@prop:fs-dini).
- Integrals: $\big|\int_a^b f_n - \int_a^b f\big| \le (b - a)\lVert f_n - f \rVert$ for continuous $f_n$ (@thm:uniform-limit-integral). Derivatives: if $f_n' \to g$ uniformly and $(f_n(c))$ converges, then $f_n \to f$ uniformly with $f' = g$ (@thm:uniform-limit-derivative). Uniform convergence of $f_n$ by itself says nothing about $f_n'$.
- M-test: $|u_k| \le M_k$ on $D$ with $\sum M_k$ convergent gives uniform convergence of $\sum u_k$, with the error of $s_n$ at most $\sum_{k > n} M_k$ (@thm:weierstrass-m-test). The sum may then be integrated, and under a bound for $u_k'$ differentiated, term by term (@cor:fs-termwise).
- Takagi's function $T(x) = \sum s(2^k x)/2^k$ is continuous and has no derivative at any point (@thm:fs-takagi-nowhere): its slopes on dyadic intervals change by an odd integer at each step.
- Bernstein polynomials $B_n f$ (@def:bernstein-polynomial) converge uniformly to each continuous $f$ on $[0, 1]$, by the three sums of @lem:fs-bernstein-moments. So each continuous function on $[a, b]$ is a uniform limit of polynomials (@thm:weierstrass-approximation). De Casteljau's algorithm computes $B_n f(x)$ by repeated weighted means (@alg:bernstein).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert g \rVert_D$ | the uniform norm $\sup_{x \in D} \lvert g(x) \rvert$ of a bounded $g$ | @sec:fs-uniform |
| $B_n f$ | the Bernstein polynomial of degree $n$ of $f$ | @sec:fs-approximation |
| $b_{n,k}$ | the Bernstein basis polynomial $\binom nk x^k (1 - x)^{n-k}$ | @sec:fs-approximation |
