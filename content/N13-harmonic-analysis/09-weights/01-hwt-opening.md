---
title: Which measures?
---

Let $w > 0$ be a locally integrable function on $\mathbb{R}^n$, and let $1 < p < \infty$. We ask if there is a constant $C$ with
$$ \int (Mf)^p \, w \, dx \le C \int |f|^p \, w \, dx \qquad \text{for all measurable } f . $$ {#eq:hwt-question}
A constant multiple of $w$ has the same answer, so the size of $w$ plays no role. The proportions of $w$ do.

## Two test functions

Let $n = 1$, $p = 2$ and $w(x) = |x|^a$. One function shows that $a$ cannot be too small, and one that $a$ cannot be too large.

::: example ex:hwt-test (Both limits for $p = 2$ on the line)
*Too singular at $0$.* Let $a \le -1$ and $f = 1_{[1, 2]}$. For $|x| < 1$ the ball $(x - 3, x + 3)$ contains $[1, 2]$, so $Mf(x) \ge \frac16$. The right side of @eq:hwt-question is at most $C$, because $|x|^a \le 1$ on $[1, 2]$. The left side is at least $\frac{1}{36} \int_{-1}^1 |x|^a \, dx = \infty$. The function $Mf$ is positive near $0$, where the weight is too heavy.

*Too small at $0$.* Let $a \ge 1$, and let $f(x) = \frac{1}{|x| \log (1/|x|)}$ for $|x| < \frac12$ and $f = 0$ elsewhere. As $|x|^{a - 2} \le |x|^{-1}$ there,
$$ \int |f|^2 \, |x|^a \, dx \le 2 \int_0^{1/2} \frac{dx}{x \log^2 (1/x)} = \frac{2}{\log 2} . $$
But $\int_0^{1/2} f \, dx = \infty$, because $-\log \log \frac1x$ is an antiderivative of $f$ on $(0, \frac12)$. So $Mf(x) = \infty$ for each $x$, and $Mf$ is not in $L^2(|x|^a \, dx)$. The weight is so small at $0$ that a function in $L^2(|x|^a \, dx)$ need not be locally integrable.
:::

The case $a = 1$ is the weight $|x|$. For general $p$ and $n$ the answer has the same form.

::: proposition prop:hwt-power (Power weights) {lean="none: Mathlib has the integral of a power of the norm, but no weighted bound of a maximal function"}
Let $1 < p < \infty$ and $a \in \mathbb{R}$. The operator $M$ is bounded on $L^p(\mathbb{R}^n)$ with the measure $|x|^a \, dx$ if and only if $-n < a < n(p - 1)$.
:::

The two examples prove the necessity for $p = 2$ and $n = 1$. @exr:hwt-power has the rest, with @thm:hwt-muckenhoupt for the sufficiency.

## What the test functions have in common

Let @eq:hwt-question hold for some $w$. Let $Q$ be a cube and let $f \ge 0$ vanish outside $Q$. For $x \in Q$ the ball with the center $x$ and the radius $\sqrt n \, \ell(Q)$ contains $Q$ up to a null set. So
$$ Mf(x) \ge \frac{1}{\omega_n n^{n/2}} \, f_Q \qquad (x \in Q) . $$ {#eq:hwt-lower}
Let $w(E) = \int_E w \, dx$ be the measure of a set $E$. By @eq:hwt-question
$$ (f_Q)^p \, w(Q) \le C \, (\omega_n n^{n/2})^p \int_Q f^p \, w \, dx . $$ {#eq:hwt-test-cube}
Which $f$ makes this inequality hardest? If $f$ is large where $w$ is small, then $f_Q$ is large and the right side is small. We choose $f$ such that $f^p w = f$ on $Q$, that is, $f = w^{-1/(p - 1)}$. Then the integral on the right is $|Q| f_Q$. If $f_Q$ is finite, we divide and get
$$ \Big( \frac{1}{|Q|} \int_Q w \, dx \Big) \Big( \frac{1}{|Q|} \int_Q w^{-1/(p - 1)} \, dx \Big)^{p - 1} \le C \, (\omega_n n^{n/2})^p . $$ {#eq:hwt-necessary}
So a bound for $M$ gives one bound for these products over all cubes. For $w = |x|^a$ on $[0, 1]$ the first factor is infinite for $a \le -1$, and the second for $a \ge p - 1$. These are the two limits of the proposition. The next sections show that nothing else can go wrong.

::: definition def:hwt-weight (Weight) {lean="none: Mathlib uses measures with a density and has no name for these functions"}
A **weight function**, or weight, is a locally integrable function $w$ on $\mathbb{R}^n$ with $0 < w(x) < \infty$ for almost every $x$. $L^p(w)$ is the space $L^p$ of the measure $w \, dx$, with $\lVert f \rVert_{L^p(w)} = \big( \int |f|^p \, w \, dx \big)^{1/p}$.
:::

The measure $w \, dx$ is a Radon measure, and it has the same null sets as $dx$. In particular $L^\infty(w) = L^\infty$, and "almost everywhere" has one meaning.

::: check chk:hwt-opening
1. For which $a$ is $M$ bounded on $L^3(\mathbb{R}^2)$ with the measure $|x|^a \, dx$?
2. Let $w = 1$ on $[0, 1]$ and $w = 0$ elsewhere. Why does @eq:hwt-question fail for this $w$?
3. Where does @eq:hwt-necessary use that $f_Q$ is finite, and what can we do if it is not known?
:::
