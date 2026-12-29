---
title: Bounded functions with small tails
---

Chapter 10 puts Gaussian variables into the multilinear form of a function $f$ on the cube with values in $[0, 1]$. By @eq:gsip-multilinear this keeps the noise stability, but the values can leave $[0, 1]$. For the majority of three bits, $\frac{1}{2}(G_1 + G_2 + G_3) - \frac{1}{2} G_1 G_2 G_3$ takes every real value. This section shows that the values stay near the interval in mean square, after a little noise and if the influences are small. A little noise makes the part of high degree small, so that the factor $9^k$ stays under control. A Gaussian smoothing as in @sec:gsip-tests repairs the test function, the square of the distance to the interval, whose second derivative jumps.

## The square of the distance

Let $a < b$ and put $\zeta(s) = \operatorname{dist}(s, [a, b])^2 = (s - b)_+^2 + (a - s)_+^2$, where $v_+ = \max(v, 0)$. The function $\zeta$ is convex and $0$ on $[a, b]$, and $\zeta'(s) = 2 (s - b)_+ - 2 (a - s)_+$ is Lipschitz with the constant $2$. So for all $s$ and $h$,
$$ 0 \le \zeta(s + h) - \zeta(s) - \zeta'(s) \, h = \int_0^h \big( \zeta'(s + v) - \zeta'(s) \big) \, dv \le h^2 . $$ {#eq:gsip-zeta-taylor}
The distance to $[a, b]$ changes by at most $\lvert h \rvert$ when $s$ moves by $h$. Squaring and $2 v w \le v^2 + w^2$ give
$$ \zeta(s + h) \le 2 \zeta(s) + 2 h^2 . $$ {#eq:gsip-zeta-split}
If $s \in [a, b]$, then also $\zeta(s + h) \le h^2$.

For $\eta > 0$ and a standard normal $Z$ let $\zeta_\eta(s) = \mathbb{E}[\zeta(s + \eta Z)]$. By convexity and Jensen's inequality $\zeta_\eta(s) \ge \zeta(s + \eta \, \mathbb{E}[Z]) = \zeta(s)$. The mean of @eq:gsip-zeta-taylor with $h = \eta Z$ gives $\zeta_\eta(s) \le \zeta(s) + \eta^2$, since $\mathbb{E}[\zeta'(s) \eta Z] = 0$. So
$$ \zeta \le \zeta_\eta \le \zeta + \eta^2 . $$ {#eq:gsip-zeta-sandwich}
@fig:gsip-clip shows the three functions for $[a, b] = [-1, 1]$.

::: figure fig:gsip-clip {fig=d9-gsip-clip width=0.75}
The square $\zeta$ of the distance to $[-1, 1]$, its smooth version $\zeta_\eta$ for $\eta = \frac{1}{2}$, and $\zeta + \eta^2$ (dashed). The smooth version lies between the other two.
:::

The derivatives of $\zeta_\eta$ are explicit. Let $0 < \lvert h \rvert \le 1$ and $v = s + \eta Z$. Since $\lvert \zeta'(w) \rvert \le 2 (\lvert w \rvert + \lvert a \rvert + \lvert b \rvert)$, the difference quotient of $\zeta$ at $v$ is at most $2 (\lvert v \rvert + 1 + \lvert a \rvert + \lvert b \rvert)$, which has a finite mean. The difference quotient of $\zeta'$ at $v$ is at most $2$. As $h \to 0$ they converge to $\zeta'(v)$ and, for $v \notin \{a, b\}$, to $2 \cdot \mathbf{1}\{v > b\} + 2 \cdot \mathbf{1}\{v < a\}$. So dominated convergence (@thm:mct-dominated) lets us differentiate under the mean twice:
$$ \zeta_\eta'(s) = \mathbb{E}[\zeta'(s + \eta Z)] , \qquad \zeta_\eta''(s) = 2 \Phi\Big( \frac{s - b}{\eta} \Big) + 2 \Phi\Big( \frac{a - s}{\eta} \Big) . $$
The right side is smooth. Since $\Phi'' (z) = -z \Phi'(z)$,
$$ \zeta_\eta''''(s) = -\frac{2}{\eta^2} \big( z_1 \Phi'(z_1) + z_2 \Phi'(z_2) \big) , \qquad z_1 = \frac{s - b}{\eta} , \quad z_2 = \frac{a - s}{\eta} . $$
The function $z \Phi'(z)$ has the derivative $(1 - z^2) \Phi'(z)$, so its largest absolute value is $\Phi'(1) = 0.24197$. Hence $\zeta_\eta'''$ is Lipschitz with the constant $4 \Phi'(1)/\eta^2$.

## The proposition

For $f$ on the cube and $t \in [n]$ we use the part of the influence that comes from the levels up to $k$: $\sum_{S \ni t , \, \lvert S \rvert \le k} \hat{f}(S)^2$. This is $\operatorname{Inf}_t[f^{\le k}]$, with $f^{\le k}$ as in @sec:wcub-parseval, and it is at most $\operatorname{Inf}_t[f]$. Chapter 10 calls it a low-degree influence.

::: proposition prop:gsip-bounded (Bounded functions stay near their interval) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $a < b$ with $b - a \le 2$, and let $f : \{-1, 1\}^n \to [a, b]$. Let $0 < \gamma \le \frac{1}{2}$ and $0 < \varepsilon < 1$, and put $k = \lfloor \ln(1/\varepsilon)/\ln 81 \rfloor$. Assume that $\operatorname{Inf}_t[f^{\le k}] \le \varepsilon$ for all $t \in [n]$. Let $F = T_{1 - \gamma} f = \sum_S (1 - \gamma)^{\lvert S \rvert} \hat{f}(S) \, x^S$, and let $G$ have the law $\gamma_n$. Then
$$ \mathbb{E}\big[ \operatorname{dist}(F(G), [a, b])^2 \big] \le 5 \, \varepsilon^{\gamma/3} . $$ {#eq:gsip-bounded}
So $F(G)$ differs from its nearest point in $[a, b]$ by at most $\sqrt{5} \, \varepsilon^{\gamma/6}$ in the norm of $L^2(\gamma_n)$.
:::

::: proof
Write $F = F^{\le k} + F^{> k}$, where $F^{\le k}$ has the terms with $\lvert S \rvert \le k$. Let $x$ be uniform on the cube.

Step 1, the tail. By orthonormality of the products $x^S$, both for signs and for Gaussian variables (part 1 of @lem:gsip-bonami),
$$ \mathbb{E}\big[ F^{> k}(G)^2 \big] = \mathbb{E}\big[ F^{> k}(x)^2 \big] = \sum_{\lvert S \rvert > k} (1 - \gamma)^{2 \lvert S \rvert} \hat{f}(S)^2 \le (1 - \gamma)^{2k + 2} \operatorname{Var}(f) . $$
Also $\operatorname{Var}(f) \le \mathbb{E}[(f - \frac{a + b}{2})^2] \le (\frac{b - a}{2})^2 \le 1$. So both means are at most $\theta = (1 - \gamma)^{2k + 2}$.

Step 2, the cube. By @def:nstb-noise-operator, $F(x) = \mathbb{E}[f(y)]$ for $y$ that is $(1 - \gamma)$-correlated with $x$. This is a mean of values in $[a, b]$, so $F(x) \in [a, b]$. Then $F^{\le k}(x) = F(x) - F^{> k}(x)$, and the remark after @eq:gsip-zeta-split gives $\zeta(F^{\le k}(x)) \le F^{> k}(x)^2$. By Step 1, $\mathbb{E}[\zeta(F^{\le k}(x))] \le \theta$.

Step 3, the replacement. The polynomial $F^{\le k}$ has degree at most $k$, and its influences are $\operatorname{Inf}_t[F^{\le k}] = \sum_{S \ni t, \, \lvert S \rvert \le k} (1 - \gamma)^{2 \lvert S \rvert} \hat{f}(S)^2 \le \varepsilon$. By part 4 of @lem:gsip-bonami, $\sum_t \operatorname{Inf}_t[F^{\le k}] \le k \operatorname{Var}(F^{\le k}(x)) \le k$. So $\sum_t \operatorname{Inf}_t[F^{\le k}]^2 \le \varepsilon k$. Now apply @thm:gsip-invariance to $\zeta_\eta$, with $M = 4 \Phi'(1)/\eta^2$, uniform signs $x$ and Gaussian $G$. With @eq:gsip-zeta-sandwich on both sides,
$$ \begin{aligned} \mathbb{E}[\zeta(F^{\le k}(G))] & \le \mathbb{E}[\zeta_\eta(F^{\le k}(G))] \le \mathbb{E}[\zeta_\eta(F^{\le k}(x))] + \frac{\Phi'(1)}{3 \eta^2} \, 9^k \varepsilon k \\ & \le \theta + \eta^2 + \frac{\Phi'(1)}{3 \eta^2} \, 9^k \varepsilon k . \end{aligned} $$
For $k = 0$ let $\eta \to 0$. For $k \ge 1$ the least value of $\eta^2 + B \eta^{-2}$ is $2 \sqrt{B}$, so
$$ \mathbb{E}[\zeta(F^{\le k}(G))] \le \theta + c_1 \, 3^k \sqrt{\varepsilon k} , \qquad c_1 = 2 \sqrt{\Phi'(1)/3} = 0.56800 . $$

Step 4, the sum. By @eq:gsip-zeta-split with $s = F^{\le k}(G)$ and $h = F^{> k}(G)$, and by Steps 1 and 3,
$$ \mathbb{E}[\zeta(F(G))] \le 2 \, \mathbb{E}[\zeta(F^{\le k}(G))] + 2 \, \mathbb{E}\big[ F^{> k}(G)^2 \big] \le 4 \theta + c_2 \, 3^k \sqrt{\varepsilon k} , \qquad c_2 = 2 c_1 . $$ {#eq:gsip-bounded-k}

Step 5, the choice of $k$. Let $\ell = \ln(1/\varepsilon) > 0$. Since $k \le \ell/\ln 81$, we have $9^k = 81^{k/2} \le \varepsilon^{-1/2}$, so $3^k \le \varepsilon^{-1/4}$. Then
$$ \begin{aligned} c_2 \, 3^k \sqrt{\varepsilon k} & \le \frac{c_2}{\sqrt{\ln 81}} \, \varepsilon^{1/4} \sqrt{\ell} = 0.54191 \, \varepsilon^{1/6} \, e^{-\ell/12} \sqrt{\ell} \\ & \le 0.54191 \cdot \sqrt{6} \, e^{-1/2} \, \varepsilon^{1/6} \le 0.806 \, \varepsilon^{1/6} . \end{aligned} $$
Here $e^{-\ell/12} \sqrt{\ell}$ has its largest value at $\ell = 6$. Since $\gamma \le \frac{1}{2}$ and $\varepsilon < 1$, $\varepsilon^{1/6} \le \varepsilon^{\gamma/3}$. For the tail, $k + 1 > \ell/\ln 81$ and $1 - \gamma \le e^{-\gamma}$ give
$$ \theta = (1 - \gamma)^{2(k + 1)} < e^{-2 \gamma \ell/\ln 81} = \varepsilon^{\gamma/(2 \ln 3)} \le \varepsilon^{\gamma/3} , $$
since $2 \ln 3 = 2.197 < 3$. So the right side of @eq:gsip-bounded-k is below $4.806 \, \varepsilon^{\gamma/3}$. The last claim is the square root of @eq:gsip-bounded.
:::

The choice of $k$ balances the tail $\theta$ against the factor $3^k$. The hypothesis concerns only the levels up to $k$, so it holds when all influences are at most $\varepsilon$, and Chapter 10 uses both forms. For $k = 0$ the hypothesis is empty and the bound $4 (1 - \gamma)^2$ is correct but useless.

@fig:gsip-tail shows what the noise does to the weights of a majority.

::: figure fig:gsip-tail {fig=d9-gsip-tail width=0.75}
The Fourier weights $W^k[\mathrm{Maj}_{101}]$ at the odd levels $k$, and the weights $(0.9)^{2k} \, W^k[\mathrm{Maj}_{101}]$ of $T_{0.9} \mathrm{Maj}_{101}$, on a logarithmic scale. The even levels have weight $0$.
:::

::: example ex:gsip-majority-tail (The majority of 101 bits)
Let $f = \mathrm{Maj}_{101}$, with values in $[-1, 1]$. Each influence is $\binom{100}{50} 2^{-100} = 0.0796$, and $W^1[f] = 0.6398$. With $\varepsilon = 0.0796$ we get $\ln(1/\varepsilon)/\ln 81 = 0.58$, so $k = 0$. The proof gives $4 (1 - \gamma)^2$, which is $3.24$ for $\gamma = 0.1$, and @eq:gsip-bounded gives $5 \varepsilon^{0.1/3} = 4.60$. Both say nothing. For $\gamma = 0.1$ the bound $5 \varepsilon^{\gamma/3}$ drops below $1$ only for $\varepsilon < 5^{-30} \approx 1.07 \cdot 10^{-21}$.

The truth is much better. Our test machine put $100\,000$ samples of $G$, with the seed $1$, into the multilinear form of $T_{1 - \gamma} f$, through the elementary symmetric polynomials of $G$.

| $\gamma$ | $\mathbb{E}[F(G)^2]$ | $\Pr[\lvert F(G) \rvert > 1]$ | $\mathbb{E}[\operatorname{dist}(F(G), [-1, 1])^2]$ |
| --- | --- | --- | --- |
| $0.1$ | $0.6055$ | $0.234$ | $0.0012$ |
| $0.2$ | $0.4448$ | $0.064$ | $0.000018$ |

The second column is the exact value $\sum_k (1 - \gamma)^{2k} W^k[f]$, and the others are sample values. For $\gamma = 0.1$ almost a quarter of the values leave $[-1, 1]$, but only by a little.
:::

The proposition is the last tool that Chapter 10 needs from this chapter. There $f$ has values in $[0, 1]$, and the error $\sqrt{5} \, \varepsilon^{\gamma/6}$ is paid once for each function whose Gaussian version is moved into $[0, 1]$. What we do not know yet is the largest value of $\operatorname{Stab}_\rho$ in Gaussian space among functions with values in $[0, 1]$ and a given mean. Chapter 10 finds it.

::: check chk:gsip-bounded

1. Compute $\zeta_\eta''(a)$ when $b - a$ is large compared with $\eta$.
2. Step 2 uses $\lvert 1 - \gamma \rvert \le 1$. What goes wrong for $T_\rho x_1$ with $\rho = \frac{3}{2}$?
3. For $\varepsilon = 10^{-12}$, compute $k$ and the factor $3^k$.
:::
