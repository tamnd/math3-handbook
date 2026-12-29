---
title: Can a polynomial of low degree hide?
---

Let $n = 40$, and let $f = 2^{20} \cdot 1_{\{(1, \dots, 1)\}}$ be $2^{20}$ times the indicator of one point of $\{-1, 1\}^{40}$. Then $\mathbb{E}[f^2] = 2^{40} \cdot 2^{-40} = 1$, so $f$ has the size of a sign in the mean square. But $f = 0$ at all points except one. A sample of a million points of the cube almost never sees that $f$ is there. This $f$ has degree $40$, and the question of this chapter is if a function of low degree can hide in the same way.

Let $f$ be a real function of degree at most $k$ with $\mathbb{E}[f^2] = 1$, with $k$ fixed and $n$ large. By @lem:dsen-nonzero, $f$ is not $0$ on at least the fraction $2^{-k}$ of the points. But a value that is not $0$ can be tiny. Can $f$ have $|f(x)| < \frac{1}{2}$ for all $x$ except a fraction $10^{-6}$ of the points? The answer is no for $k \le 6$, and in general the fraction is at least $\frac{9}{16} \cdot 9^{-k}$, for every $n$. This is @cor:hypc-anticoncentration.

The tool is the fourth moment. A function with a large peak on few points has $\mathbb{E}[f^4]$ much larger than $\mathbb{E}[f^2]^2$. A function that spreads its values has a ratio near $1$. By the inequality of Cauchy and Schwarz, the ratio is at least $1$ for each $f \ne 0$. A program computes the ratio for five examples, where $Q_n = \binom{n}{2}^{-1/2} \sum_{i < j} x_i x_j$.

| Function | Degree | $\mathbb{E}[f^4] / \mathbb{E}[f^2]^2$ |
| --- | --- | --- |
| a parity $\chi_S$ | $\lvert S \rvert$ | $1$ |
| $(x_1 + \dots + x_n)/\sqrt{n}$ | $1$ | $3 - 2/n$ |
| $Q_n$ | $2$ | $(15 n^2 - 63 n + 68)/(n (n - 1))$ |
| $\prod_{i \le k} (1 + x_i)$ | $k$ | $2^k$ |
| $2^{n/2} \cdot 1_{\{(1, \dots, 1)\}}$ | $n$ | $2^n$ |

The ratio of $Q_n$ grows with $n$, from $\frac{7}{3}$ at $n = 3$ to $\frac{368}{33} \approx 11.15$ at $n = 12$, and it tends to $15$. It does not grow without limit. The lemma of Bonami (@lem:hypc-bonami) says that the ratio is at most $9^k$ for each $f$ of degree at most $k$, for every $n$.

@fig:hypc-spread shows the values of $Q_{12}$. The largest value is $\sqrt{66} \approx 8.12$ at the two constant points, and the value at the points with sum $0$ is about $-0.74$. Still $\lvert Q_{12} \rvert \ge \frac{1}{2}$ with probability about $0.372$, so $Q_{12}$ does not hide on a few points.

::: figure fig:hypc-spread {fig=d9-hypc-spread width=0.85}
The law of $Q_{12}$, the normed sum of the $66$ products $x_i x_j$. Each bar is the probability of one value. The bar at $8.12$ has the height $\frac{1}{2048}$. The grey band is $\lvert t \rvert < \frac{1}{2}$. The blue bars, outside the band, carry the probability $\frac{761}{2048} \approx 0.372$, far above the bound $\frac{9}{16} \cdot 9^{-2} = \frac{1}{144}$ for degree $2$.
:::

A second form of the same fact uses the noise operator $T_\rho$ of @def:nstb-noise-operator, which multiplies the part of level $k$ by $\rho^k$. Write $\lVert f \rVert_p = (\mathbb{E} \lvert f(x) \rvert^p)^{1/p}$, with $x$ uniform. The hypercontractive inequality (@thm:hypc-main) says that $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ for $1 < p \le q < \infty$ and $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$. For $q \ge p$, each $g$ has $\lVert g \rVert_p \le \lVert g \rVert_q$ by @prop:lsp-inclusions. So the inequality says more than that noise makes $f$ smaller. After the noise, even the larger norm of order $q$ is at most the norm of order $p$ of $f$.

The chapter goes in four steps. @sec:hypc-bonami proves the lemma of Bonami by induction on $n$. @sec:hypc-two-four gives the first case $p = 2$, $q = 4$ of the inequality. @sec:hypc-two-point and @sec:hypc-tensor prove the general inequality, first for one bit and then for $n$ bits. @sec:hypc-consequences to @sec:hypc-biased give the uses. They bound the norms and the tails of polynomials, and they prove the expansion of small sets and the level-$k$ inequality. They then prove the theorem of Friedgut, Kalai and Naor and treat bits that are not uniform.

::: check chk:hypc-opening

1. Compute $\mathbb{E}[f^4] / \mathbb{E}[f^2]^2$ for $f = x_1 + x_2$ on $\{-1, 1\}^2$, and compare it with $3 - 2/n$.
2. Show that $\mathbb{E}[f^4] \ge \mathbb{E}[f^2]^2$ for every real $f$, with the inequality of Cauchy and Schwarz.
3. On what fraction of the points of $\{-1, 1\}^{40}$ is $2^{20} \cdot 1_{\{(1, \dots, 1)\}}$ not $0$, and why does @lem:dsen-nonzero not forbid it?
:::
