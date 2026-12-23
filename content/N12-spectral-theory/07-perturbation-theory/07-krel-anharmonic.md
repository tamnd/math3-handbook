---
title: The anharmonic oscillator
---

Let $H_{osc}$ be the oscillator of @ex:sadj-oscillator. For $\beta \ge 0$ let
$$ H(\beta) = H_{osc} \dotplus \beta x^4 , $$ {#eq:krel-anharmonic}
the form sum of @exr:qfrm-form-sum, with the form $\lVert u' \rVert^2 + \lVert x u \rVert^2 + \beta \lVert x^2 u \rVert^2$. It is self-adjoint and $H(\beta) \ge 1$. Chapter 8 shows that $H(\beta)$ has compact resolvent, so its lowest eigenvalue $E(\beta)$ is isolated. It is simple, since two $L^2$ solutions of $-u'' + (x^2 + \beta x^4) u = E u$ have a constant Wronskian, which tends to $0$.

Physicists computed the series of $E(\beta)$ as a model of a field theory. But $x^4$ is too big for @sec:krel-analytic. The function $u = (1 + x^2)^{-3/2}$ has $u'' \in L^2$ and $x^2 u \in L^2$, so $u \in D(H_{osc})$ (take $\chi \in C_c^\infty(\mathbb{R})$ with $\chi = 1$ on $[-1, 1]$: the functions $\chi(x/k) u$ are in $C_c^\infty(\mathbb{R})$ and converge to $u$ in the graph norm), but $x^4 u \notin L^2$. So $H_{osc} + \beta x^4$ is not defined on $D(H_{osc})$: the family is not of type (A) at $\beta = 0$, and @thm:krel-rellich does not apply there.

A second sign of trouble is an argument of Dyson. For $\beta < 0$ the potential $x^2 + \beta x^4$ tends to $-\infty$, and the form is not bounded below (@exr:krel-divergence). So one cannot expect $E(\beta)$ to be analytic on a disk around $0$.

## The series

Still, the Rayleigh-Schrödinger coefficients can be computed. The first is the expected value of $x^4$ in the Gaussian $g_0 = \pi^{-1/4} e^{-x^2/2}$:
$$ E_1 = \langle g_0, x^4 g_0 \rangle = \frac{1}{\sqrt\pi} \int_{\mathbb{R}} x^4 e^{-x^2} \, dx = \frac34 . $$
Bender and Wu found a recursion for all of them (@alg:krel-bender-wu), with exact rational values:
$$ E(\beta) \sim 1 + \frac34 \beta - \frac{21}{16} \beta^2 + \frac{333}{64} \beta^3 - \frac{30885}{1024} \beta^4 + \frac{916731}{4096} \beta^5 - \cdots . $$ {#eq:krel-anharmonic-series}
The coefficients alternate in sign and grow like factorials. Bender and Wu found [@benderwu1969]
$$ E_k \approx (-1)^{k+1} \sqrt{\frac{24}{\pi^3}} \, \Big( \frac32 \Big)^k \, \Gamma\big( k + \tfrac12 \big) \qquad (k \to \infty) , $$ {#eq:krel-bender-wu}
so $|E_{k+1} / E_k| \approx \frac32 k$, and the series has radius of convergence $0$. We state this without proof; @exr:krel-divergence checks the ratios. At $k = 30$ the ratio of $E_k$ to the right side is about $0.954$.

Simon proved that @eq:krel-anharmonic-series is an *asymptotic series* [@reedsimon1978, Chapter XII]: for every $K$ there is a $C_K$ with
$$ \Big| E(\beta) - \sum_{k=0}^{K} E_k \beta^k \Big| \le C_K \beta^{K+1} \qquad (0 \le \beta \le 1) . $$
For small $\beta$ the terms decrease and then grow (@fig:krel-anharmonic); the best partial sum stops near the smallest term, and the least error is of the size of the smallest term. The ratio of two terms is about $\frac32 k \beta$, so the smallest term is near $k = 2/(3\beta)$. For $\beta = 0.01$ the partial sum of order $8$ is already within $3 \cdot 10^{-12}$ of $E(\beta)$. For $\beta = 0.1$ the error is never below $9.8 \cdot 10^{-4}$, about the value at order $6$. For $\beta = 1$ the error grows from order $1$ on (@sec:krel-computing). For larger $\beta$ one uses Padé approximants, rational functions whose Taylor series agree with @eq:krel-anharmonic-series to a given order. For this series they converge to $E(\beta)$ for every $\beta > 0$ [@simon1991].

::: figure fig:krel-anharmonic {fig=n12-krel-anharmonic width=0.95}
(a) The exact ground state $E(\beta)$ of @eq:krel-anharmonic, computed as in @sec:krel-computing, and the partial sums of @eq:krel-anharmonic-series of orders $1$ to $4$, for $0 \le \beta \le 0.5$. The later partial sums leave $E(\beta)$ sooner. (b) The error $|E(\beta) - \sum_{k \le K} E_k \beta^k|$ against $K$, on a log scale, for $\beta = 0.01$ and $\beta = 0.1$. For $\beta = 0.1$ it is least at $K = 6$ and then grows.
:::

## The Stark effect

The worst case is hydrogen in a constant electric field, $-\Delta - \frac{1}{|x|} + \beta x_3$. Schrödinger's first terms of its series in 1926 agreed with the measured line shifts. But for $\beta \ne 0$ the potential tends to $-\infty$ in one direction, the spectrum is all of $\mathbb{R}$, and there are no eigenvalues [@reedsimon1978, Chapter XII]. The series is asymptotic, but describes a decaying state, not an eigenvalue.

::: check chk:krel-anharmonic
1. With $\langle g_0, x^2 g_0 \rangle = \frac12$ and $\langle g_0, x^4 g_0 \rangle = \frac34$, compute the energy of the trial vector $g_0$ for $H(\beta)$, and compare it with $1 + \frac34 \beta$.
2. For $\beta = 0.1$, use @eq:krel-anharmonic-series to find the smallest of the terms $|E_k| \beta^k$ with $1 \le k \le 5$, and say why the terms grow again for large $k$.
:::
