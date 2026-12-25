---
title: Exercises
---

::: exercise exr:dbak-three-fifths {level=1}
Find $h(\frac35)$ from the places of $\mathbb{Q}$ and from the minimal polynomial.
:::

::: exercise exr:dbak-root-two {level=1}
Find $h(\sqrt2)$ in two ways.
:::

::: exercise exr:dbak-height-zero {level=1}
Show that $h(\alpha) = 0$ if and only if $\alpha$ is $0$ or a root of unity.
:::

::: exercise exr:dbak-mahler-quadratic {level=1}
Find the Mahler measure of $x^2 - 4x + 1$ and the height of its roots.
:::

::: exercise exr:dbak-height-inverse {level=2 lean=true}
Show that $h(1/\alpha) = h(\alpha)$ for $\alpha \neq 0$, from the polynomial.
:::

::: exercise exr:dbak-largest-coefficient {level=2}
Let $P \in \mathbb{C}[x]$ have degree $d$. Let $H(P)$ be the largest absolute value of its coefficients and $L(P)$ the sum of the absolute values.

1. Show that $H(P) \leq \binom{d}{\lfloor d/2\rfloor}M(P)$, and that equality is possible for each $d$.
2. Show that the mean of $\log\lvert z - a\rvert$ over the unit circle is $0$ for $\lvert a\rvert = 1$. Deduce that $M(P) \leq L(P)$.
:::

::: exercise exr:dbak-height-sum {level=2}
Show that $h(\alpha_1 + \dots + \alpha_k) \leq h(\alpha_1) + \dots + h(\alpha_k) + \log k$. Can $\log k$ be replaced by a smaller number?
:::

::: exercise exr:dbak-degree-one {level=2}
How many algebraic numbers of degree $1$ have a height of at most $\log10$?
:::

::: exercise exr:dbak-trivial {level=2}
Let $a, b \geq 1$ be integers. Show that $\lvert a\log2 - b\log3\rvert > \frac12 3^{-b}$.
:::

::: exercise exr:dbak-integral {level=2}
Show that $\int_0^1\frac{dx}{1 + x^3}$ is transcendental.
:::

::: exercise exr:dbak-pi-log-two {level=2}
Show that $\pi + \log2$ is transcendental.
:::

::: exercise exr:dbak-reduction-fails {level=2}
Let $\nu = a + b\tau$ with integers $a, b$ and $\lvert b\rvert \leq M$. Show that $\varepsilon \leq 0$ in @lem:dbak-reduction for every $q$. Why is this no surprise if $-M \leq b \leq 0$?
:::

::: exercise exr:dbak-powers-diverge {level=2}
Deduce from @thm:dbak-quantitative (stated) that $\lvert2^a - 3^b\rvert \to \infty$ for $\max(a, b) \to \infty$.
:::

::: exercise exr:dbak-constant-shape {level=2}
Fix $K$ and $\alpha_1, \dots, \alpha_{n-1}$ in @thm:dbak-matveev (stated), and let only $\alpha_n$ and the $b_i$ change. Show that $\log\lvert\Gamma\rvert > -C\max(1, h(\alpha_n))(1 + \log B)$ with a number $C$ that does not depend on $\alpha_n$ and the $b_i$. A factor $\alpha^k$ can be read as $\alpha_n = \alpha^k$, $b_n = 1$ or as $\alpha_n = \alpha$, $b_n = k$. Which one is better for large $k$?
:::

::: exercise exr:dbak-nonreciprocal {level=3}
Let $P \in \mathbb{Z}[x]$ have degree $d \geq 1$, with $P(0) \neq 0$ and $P^* \neq \pm P$ for $P^*(x) = x^dP(1/x)$. Show that $M(P) \geq \frac{\sqrt5}2$. Hint: for $P(0) = \pm1$ and leading coefficient $1$ write $P(0)P/P^*$ as a power series, and as a quotient of two functions of absolute value $1$ on the unit circle.
:::

::: exercise exr:dbak-alternating {level=3}
Find all Fibonacci numbers with at least two digits whose digits are $abab\dots$ with $a \neq b$.
:::

::: exercise exr:dbak-two-logs {level=4}
Let $\alpha_1, \alpha_2 > 0$ be real algebraic numbers that are multiplicatively independent. Show with the method of this chapter that there is a computable number $C > 0$ with
$$ \lvert b_1\log\alpha_1 - b_2\log\alpha_2\rvert > e^{-C(\log B)^9} $$
for all integers $b_1, b_2$ that are not both $0$ and satisfy $\lvert b_i\rvert \leq B$, where $B \geq 3$.
:::

::: exercise exr:dbak-near-powers {level=3 compute=true}
Use @thm:dbak-two-logs (stated) and the continued fraction of $\frac{\log3}{\log2}$ to find all integers $a, b \geq 0$ with $0 < \lvert2^a - 3^b\rvert < 100$.
:::
