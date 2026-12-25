---
title: Incomplete gamma functions and the error function
---

## Definition and series

Many integrals of probability and physics are integrals of $e^{-t} t^{a-1}$ over a part of the half-line.

::: definition def:gmfn-incomplete (Incomplete gamma functions) {lean="none: Mathlib has Complex.partialGamma for the lower function and no name for the upper one"}
Let $x > 0$. The lower and the upper **incomplete gamma function** are
$$ \gamma(a, x) = \int_0^x e^{-t} t^{a-1} \, dt \quad (\operatorname{Re} a > 0) , \qquad \Gamma(a, x) = \int_x^\infty e^{-t} t^{a-1} \, dt \quad (a \in \mathbb{C}) . $$ {#eq:gmfn-incomplete}
:::

The letter $\gamma$ with two arguments is a function, and $\gamma$ without arguments is still Euler's constant. For $\operatorname{Re} a > 0$ we have
$$ \gamma(a, x) + \Gamma(a, x) = \Gamma(a) . $$ {#eq:gmfn-incomplete-sum}
Since $-e^{-t} t^a$ has the derivative $e^{-t} t^a - a e^{-t} t^{a-1}$, an integration gives the two recurrences
$$ \gamma(a + 1, x) = a \, \gamma(a, x) - x^a e^{-x} , \qquad \Gamma(a + 1, x) = a \, \Gamma(a, x) + x^a e^{-x} . $$ {#eq:gmfn-incomplete-recurrence}

For $a \in \mathbb{C}$ and an integer $n \ge 0$ the **Pochhammer symbol** is
$$ (a)_n = a (a + 1) \cdots (a + n - 1) , \qquad (a)_0 = 1 . $$ {#eq:gmfn-pochhammer}
So $(1)_n = n!$, and $(a)_n = \Gamma(a + n)/\Gamma(a)$ if $a$ is not in $\{0, -1, -2, \dots\}$. This is the rising product. Other volumes of the handbook write it in another way, and some books use the same symbol for the product $a (a - 1) \cdots (a - n + 1)$.

::: proposition prop:gmfn-incomplete-series (Series for the lower function) {lean="none: Mathlib has the recurrence as Complex.partialGamma_add_one and no series"}
For $\operatorname{Re} a > 0$ and $x > 0$,
$$ \gamma(a, x) = x^a e^{-x} \sum_{n=0}^{\infty} \frac{x^n}{(a)_{n+1}} . $$ {#eq:gmfn-incomplete-series}
:::

::: proof
The first recurrence says $\gamma(a, x) = \frac1a \big( x^a e^{-x} + \gamma(a + 1, x) \big)$. We use it $N$ times:
$$ \gamma(a, x) = x^a e^{-x} \sum_{n=0}^{N-1} \frac{x^n}{(a)_{n+1}} + \frac{\gamma(a + N, x)}{(a)_N} . $$
Let $\alpha = \operatorname{Re} a > 0$. Then $|\gamma(a + N, x)| \le \int_0^x t^{\alpha + N - 1} \, dt = \frac{x^{\alpha + N}}{\alpha + N}$, and $|(a)_N| \ge (\alpha)_N$, because $|a + k| \ge \alpha + k$. So the last term is at most $x^{\alpha + N} / (\alpha)_{N+1}$. This tends to 0, since the quotient of two consecutive terms is $\frac{x}{\alpha + N + 1} \to 0$.
:::

For an integer $a = n \ge 1$ the upper function is elementary. From $\Gamma(1, x) = e^{-x}$ and the second recurrence, induction gives
$$ \Gamma(n, x) = (n - 1)! \, e^{-x} \sum_{k=0}^{n-1} \frac{x^k}{k!} . $$ {#eq:gmfn-incomplete-integer}

::: example ex:gmfn-incomplete-numbers (Two ways to one number)
For $n = 3$ and $x = 2$, @eq:gmfn-incomplete-integer gives $\Gamma(3, 2) = 2 e^{-2} (1 + 2 + 2) = 10 e^{-2} = 1.3533528$. So $\gamma(3, 2) = 2 - 10 e^{-2} = 0.6466472$. The series @eq:gmfn-incomplete-series gives $8 e^{-2} \big( \frac13 + \frac{2}{12} + \frac{4}{60} + \frac{8}{360} + \cdots \big)$. With these four terms it is $0.6375796$, and with ten terms it is $0.6466468$.
:::

## The error function

::: definition def:gmfn-erf (Error function) {lean="none: Mathlib has the Gaussian integrals and no name for this function"}
For $x \in \mathbb{R}$ the **error function** and the complementary error function are
$$ \operatorname{erf}(x) = \frac{2}{\sqrt\pi} \int_0^x e^{-t^2} \, dt , \qquad \operatorname{erfc}(x) = 1 - \operatorname{erf}(x) = \frac{2}{\sqrt\pi} \int_x^\infty e^{-t^2} \, dt . $$ {#eq:gmfn-erf}
:::

The two expressions for $\operatorname{erfc}$ agree by @thm:gaussian-integral. The function $\operatorname{erf}$ is odd and increases from $-1$ to $1$. For $x > 0$ the substitution $s = t^2$ gives
$$ \operatorname{erf}(x) = \frac{1}{\sqrt\pi} \, \gamma \big( \tfrac12, x^2 \big) , \qquad \operatorname{erfc}(x) = \frac{1}{\sqrt\pi} \, \Gamma \big( \tfrac12, x^2 \big) . $$ {#eq:gmfn-erf-gamma}
We put this into @eq:gmfn-incomplete-series, with $(\frac12)_{n+1} = \frac{1 \cdot 3 \cdots (2n + 1)}{2^{n+1}}$:
$$ \operatorname{erf}(x) = \frac{2}{\sqrt\pi} \, e^{-x^2} \sum_{n=0}^{\infty} \frac{2^n \, x^{2n+1}}{1 \cdot 3 \cdots (2n + 1)} , \qquad x \in \mathbb{R} . $$ {#eq:gmfn-erf-series}
All terms have the same sign, so nothing cancels. The power series of the integrand gives a second series, $\operatorname{erf}(x) = \frac{2}{\sqrt\pi} \sum_{n \ge 0} \frac{(-1)^n x^{2n+1}}{n! \, (2n + 1)}$. Its terms change the sign, and for $x = 5$ the largest term is above $6 \cdot 10^8$, while the sum is less than 1.

For large $x$ the number $\operatorname{erfc}(x)$ is so small that $1 - \operatorname{erf}(x)$ loses its digits. Two simple functions enclose it.

::: proposition prop:gmfn-erfc-bounds (Bounds for the complementary error function) {lean="none: Mathlib has no error function; the proof needs only derivatives and limits"}
For all $x > 0$,
$$ \frac{x \, e^{-x^2}}{\sqrt\pi \, (x^2 + \frac12)} < \operatorname{erfc}(x) < \frac{e^{-x^2}}{x \sqrt\pi} . $$ {#eq:gmfn-erfc-bounds}
:::

::: proof
All three functions tend to 0 as $x \to \infty$. We show that the two differences are strictly decreasing on $(0, \infty)$. A strictly decreasing function with the limit 0 is positive.

Let $V(x)$ be the right side. Then $V'(x) = -\frac{e^{-x^2}}{\sqrt\pi} \big( 2 + \frac{1}{x^2} \big)$, and $\operatorname{erfc}'(x) = -\frac{2 e^{-x^2}}{\sqrt\pi}$. So $(V - \operatorname{erfc})'(x) = -\frac{e^{-x^2}}{\sqrt\pi \, x^2} < 0$.

Let $W(x)$ be the left side. Its derivative is
$$ W'(x) = \frac{e^{-x^2}}{\sqrt\pi} \Big( \frac{\frac12 - x^2}{(x^2 + \frac12)^2} - \frac{2x^2}{x^2 + \frac12} \Big) = \frac{e^{-x^2}}{\sqrt\pi} \Big( \frac{1}{(x^2 + \frac12)^2} - 2 \Big) . $$
For the second equality we write $\frac{2x^2}{x^2 + 1/2} = 2 - \frac{1}{x^2 + 1/2}$. So $(\operatorname{erfc} - W)'(x) = -\frac{e^{-x^2}}{\sqrt\pi \, (x^2 + \frac12)^2} < 0$.
:::

The upper bound divided by the lower bound is $1 + \frac{1}{2x^2}$. So the relative error of each bound is less than $\frac{1}{2x^2}$. @fig:gmfn-erfc shows this on a logarithmic scale.

::: figure fig:gmfn-erfc {fig=n23-gmfn-erfc width=0.92}
Left: $\log_{10}$ of $\operatorname{erfc}(x)$ (solid) and of its two bounds (dashed) for $0.3 \le x \le 4$. Right: the quotients of the two bounds by $\operatorname{erfc}(x)$. They approach 1 from the two sides.
:::

::: example ex:gmfn-erfc-three (The value at 3)
For $x = 3$ we have $e^{-9} = 1.2340980 \cdot 10^{-4}$. The bounds are $2.19873 \cdot 10^{-5}$ and $2.32088 \cdot 10^{-5}$, and the value is $\operatorname{erfc}(3) = 2.20905 \cdot 10^{-5}$. The lower bound is below it by $0.47\%$, and the upper bound is above it by $5.1\%$.
:::

::: check chk:gmfn-incomplete
1. Compute $(\frac12)_3$ and $(-2)_4$.
2. Express $\int_0^\infty e^{-t^2} \, dt$ and $\int_x^\infty e^{-t^2/2} \, dt$ with $\operatorname{erfc}$.
3. Why is $\Gamma(0, x)$ defined, although $\Gamma$ has a pole at 0? What happens as $x \to 0^+$?
:::
