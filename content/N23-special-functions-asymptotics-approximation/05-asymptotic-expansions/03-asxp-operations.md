---
title: Operations
---

## Algebra

Which calculations with convergent power series are still right for expansions? The algebraic ones are. We state them for powers of $\frac1z$ as $z \to \infty$. With $z$ in place of $\frac1z$ they hold as $z \to 0$, and with $D$ equal to a sector they hold uniformly in this sector.

::: proposition prop:asxp-algebra (Sums, products and quotients) {lean="none: Mathlib has no asymptotic expansions"}
Let $f \sim \sum_{n \ge 0} a_n z^{-n}$ and $g \sim \sum_{n \ge 0} b_n z^{-n}$ as $z \to \infty$ in $D$.

1. For $\alpha, \beta \in \mathbb{C}$, $\alpha f + \beta g \sim \sum_{n \ge 0} (\alpha a_n + \beta b_n) z^{-n}$.
2. $f g \sim \sum_{n \ge 0} c_n z^{-n}$ with $c_n = \sum_{k=0}^{n} a_k b_{n-k}$.
3. If $b_0 \ne 0$, then $g$ has no zeros near $\infty$ in $D$, and $\frac fg \sim \sum_{n \ge 0} d_n z^{-n}$, where
$$ d_0 = \frac{a_0}{b_0} , \qquad d_n = \frac{1}{b_0} \Big( a_n - \sum_{k=1}^{n} b_k d_{n-k} \Big) \quad (n \ge 1) . $$ {#eq:asxp-quotient}
:::

::: proof
Fix $N \ge 0$. Let $f_N$ and $g_N$ be the sums of the terms with $n < N$. All order symbols are for $z \to \infty$ in $D$.

*Part 1.* The error is $\alpha (f - f_N) + \beta (g - g_N) = O(z^{-N})$.

*Part 2.* We have $f g - f_N g_N = f (g - g_N) + g_N (f - f_N)$. For $N \ge 1$, $f$ and $g_N$ are bounded near $\infty$, so the right side is $O(z^{-N})$. The polynomial $f_N g_N$ in $\frac1z$ has the coefficients $c_n$ for $n < N$, and its other terms are $O(z^{-N})$. For $N = 0$ the claim is that $f g$ is bounded near $\infty$, and this is true.

*Part 3.* Since $g \to b_0 \ne 0$, there is an $r$ with $|g(z)| \ge \frac12 |b_0|$ for all $z \in D$ with $|z| > r$. Define $d_n$ by @eq:asxp-quotient, and let $q_N = \sum_{n<N} d_n z^{-n}$. The numbers $d_n$ solve $\sum_{k=0}^{n} b_k d_{n-k} = a_n$ for all $n$. So the polynomial $g_N q_N$ in $\frac1z$ has the coefficients $a_n$ for $n < N$, and $g_N q_N = f_N + O(z^{-N})$. Since $q_N$ is bounded near $\infty$,
$$ f - g q_N = (f - f_N) + (f_N - g_N q_N) - (g - g_N) q_N = O(z^{-N}) . $$
We divide by $g$, and $\frac1g$ is bounded near $\infty$. So $\frac fg - q_N = O(z^{-N})$.
:::

::: example ex:asxp-quotient (The quotient 1/S)
For $S(x) \sim 1 - x + 2x^2 - 6x^3 + 24x^4 - 120 x^5 + \cdots$ as $x \to 0+$, the rule @eq:asxp-quotient with $a_0 = 1$ and $a_n = 0$ for $n \ge 1$ gives $d_0 = 1$ and $d_n = -\sum_{k=1}^{n} (-1)^k k! \, d_{n-k}$. So
$$ d_1 = 1 , \quad d_2 = d_1 - 2 d_0 = -1 , \quad d_3 = d_2 - 2 d_1 + 6 d_0 = 3 , \quad d_4 = d_3 - 2 d_2 + 6 d_1 - 24 d_0 = -13 , $$
and in the same way $d_5 = 71$:
$$ \frac{1}{S(x)} \sim 1 + x - x^2 + 3x^3 - 13 x^4 + 71 x^5 - \cdots , \qquad x \to 0+ . $$
At $x = 0.05$ the function is $1/S(x) = 1.0478106$. The first four terms give $1.047875$, with the error $6.4 \cdot 10^{-5}$, and the next term is $-8.1 \cdot 10^{-5}$.
:::

A quotient with $b_0 = 0$ is no problem if some $b_m \ne 0$: take out the factor $z^{-m}$ first. But if all $b_n$ are 0, the expansion of $g$ does not even tell us whether $g$ has zeros.

## Integration

::: proposition prop:asxp-integration (Integration term by term) {lean="none: Mathlib has no asymptotic expansions"}
Let $f \colon [x_0, \infty) \to \mathbb{C}$ be continuous, with $x_0 > 0$, and let $f(x) \sim \sum_{n \ge 2} a_n x^{-n}$ as $x \to \infty$. Then $\int_x^\infty f(t) \, dt$ converges absolutely for $x \ge x_0$, and
$$ \int_x^\infty f(t) \, dt \sim \sum_{n=2}^{\infty} \frac{a_n}{n - 1} \, x^{1-n} , \qquad x \to \infty . $$ {#eq:asxp-integration}
:::

::: proof
The condition for the first error says that $f(t) = O(t^{-2})$, so the integral converges absolutely. Let $N \ge 2$. There are constants $C$ and $X \ge x_0$ with $\big| f(t) - \sum_{n=2}^{N-1} a_n t^{-n} \big| \le C t^{-N}$ for $t \ge X$. For $x \ge X$ we integrate over $(x, \infty)$. Since $\int_x^\infty t^{-n} \, dt = \frac{x^{1-n}}{n - 1}$ for $n \ge 2$, we get
$$ \Big| \int_x^\infty f(t) \, dt - \sum_{n=2}^{N-1} \frac{a_n}{n - 1} \, x^{1-n} \Big| \le C \int_x^\infty t^{-N} \, dt = \frac{C}{N - 1} \, x^{1-N} . $$
This is @eq:asxp-integration.
:::

The terms with $n = 0$ and $n = 1$ need another treatment. Let $f \sim \sum_{n \ge 0} a_n x^{-n}$ and $h(t) = f(t) - a_0 - \frac{a_1}{t}$. Then $\int_{x_0}^x f(t) \, dt = a_0 (x - x_0) + a_1 \ln \frac{x}{x_0} + \int_{x_0}^\infty h \, dt - \int_x^\infty h \, dt$. So the integral has an expansion with a logarithm and with a constant. The constant depends on all values of $f$, and the coefficients $a_n$ do not determine it.

## Differentiation

A function can be small while its derivative is large. Let $f(x) = e^{-x} \sin(e^x)$ for real $x$. Then $|f(x)| \le e^{-x}$, so $f \sim 0 + \frac0x + \frac{0}{x^2} + \cdots$ as $x \to \infty$. But
$$ f'(x) = \cos(e^x) - e^{-x} \sin(e^x) $$
has no limit, so it has no expansion in powers of $\frac1x$. For real functions we cannot differentiate an expansion without more information.

For holomorphic functions we can. The derivative at $z$ is an integral over a circle around $z$, so a bound for the function gives a bound for the derivative. The circle must stay in the sector, and this is why the sector becomes smaller. @fig:asxp-sectors shows the circle.

::: figure fig:asxp-sectors {fig=n23-asxp-sectors width=0.38}
The sector $\alpha < \arg z < \beta$ outside the circle $|z| = R$ (light), with $\alpha = -40^\circ$ and $\beta = 65^\circ$, and a smaller closed sector $\alpha' \le \arg z \le \beta'$ with $\alpha' = -15^\circ$ and $\beta' = 40^\circ$ (dark). The circle around a point $z$ on the border of the smaller sector has the radius $\varepsilon |z|$ with $\varepsilon = \frac12 \sin 25^\circ = 0.21$, and it stays in the larger sector.
:::

::: theorem thm:asxp-differentiation (Differentiation in a sector) {lean="none: Mathlib has no asymptotic expansions"}
Let $\alpha < \beta \le \alpha + 2\pi$ and $R \ge 0$, and let $f$ be holomorphic for $|z| > R$, $\alpha < \arg z < \beta$. Suppose that $f(z) \sim \sum_{n \ge 0} a_n z^{-n}$ as $z \to \infty$, uniformly in this sector. Then
$$ f'(z) \sim - \sum_{n=1}^{\infty} n \, a_n z^{-n-1} , \qquad z \to \infty , $$ {#eq:asxp-differentiation}
uniformly in each smaller closed sector $\alpha' \le \arg z \le \beta'$ with $\alpha < \alpha' \le \beta' < \beta$.
:::

::: proof
Let $\gamma = \min(\alpha' - \alpha, \, \beta - \beta', \, \frac\pi2)$ and $\varepsilon = \frac12 \sin \gamma$, so $0 < \varepsilon \le \frac12$. Let $z$ be in the smaller sector with $|z| > 2R$. Each $\zeta$ with $|\zeta - z| \le \varepsilon |z|$ satisfies $|\zeta| \ge \frac12 |z| > R$. The directions of $\zeta$ and $z$ differ by at most $\arcsin \varepsilon$, and $\arcsin \varepsilon < \gamma$ because $\varepsilon < \sin \gamma$ and $\gamma \le \frac\pi2$. So the closed disc $|\zeta - z| \le \varepsilon |z|$ lies in the larger sector.

Let $N \ge 0$ and $r_N(z) = f(z) - \sum_{n<N} a_n z^{-n}$. This function is holomorphic in the larger sector, and there are constants $C$ and $R_1 \ge R$ with $|r_N(\zeta)| \le C |\zeta|^{-N}$ for all $\zeta$ in it with $|\zeta| > R_1$. For $|z| > 2R_1$ we have $|r_N(\zeta)| \le 2^N C |z|^{-N}$ on the disc. Cauchy's estimate (@thm:cif-estimates) on the disc gives
$$ |r_N'(z)| \le \frac{2^N C |z|^{-N}}{\varepsilon |z|} = \frac{2^N C}{\varepsilon} \, |z|^{-N-1} . $$
Since $r_N'(z) = f'(z) + \sum_{n=1}^{N-1} n \, a_n z^{-n-1}$, this is the condition for the error of @eq:asxp-differentiation before the power $z^{-N-1}$. The constant is the same in the whole smaller sector.
:::

The same proof works as $z \to 0$. If $f$ is holomorphic for $0 < |z| < r$ and $\alpha < \arg z < \beta$, with $f(z) \sim \sum a_n z^n$ uniformly in this sector, then $f'(z) \sim \sum_{n \ge 1} n a_n z^{n-1}$, uniformly in each smaller closed sector. In particular we may differentiate an expansion on the real axis if it holds in some sector around the axis.

## All directions

A sector cannot be the whole neighborhood of infinity, if the series diverges.

::: proposition prop:asxp-convergent (All directions) {lean="none: Mathlib has no asymptotic expansions"}
Let $f$ be holomorphic for $|z| > R$, with $R \ge 0$, and let $f(z) \sim \sum_{n \ge 0} a_n z^{-n}$ as $z \to \infty$, uniformly in all directions. Then the series converges to $f(z)$ for each $z$ with $|z| > R$.
:::

::: proof
The function $h(w) = f(1/w)$ is holomorphic for $0 < |w| < \frac1R$, or for all $w \ne 0$ if $R = 0$. The condition for $N = 0$ says that $h$ is bounded near 0. So 0 is a removable singularity (@thm:laur-riemann-removable). After we define $h(0)$ correctly, $h$ is the sum of its Taylor series $\sum c_n w^n$ for $|w| < \frac1R$. A convergent power series is an expansion as $w \to 0$, so $f(z) \sim \sum c_n z^{-n}$. By @prop:asxp-unique, $a_n = c_n$ for all $n$.
:::

The contrapositive form is the useful one. If the series diverges for all $z$, then no function that is holomorphic for all large $|z|$ has it as an expansion in all directions. So a function with a divergent expansion has a cut, or the expansion fails in some direction. @sec:asxp-stokes shows this for the function $S$.

::: check chk:asxp-operations
1. Find the first three terms of the expansion of $S(x)^2$ as $x \to 0+$.
2. Let $f(x) = \frac{1}{x^2 + 1}$. Use @prop:asxp-integration to expand $\int_x^\infty f(t) \, dt = \frac\pi2 - \arctan x$.
3. The function $e^{-z}$ has the expansion with all coefficients 0 as $z \to \infty$ in $|\arg z| \le \frac\pi2 - \delta$. Why does this not contradict @prop:asxp-convergent?
:::
