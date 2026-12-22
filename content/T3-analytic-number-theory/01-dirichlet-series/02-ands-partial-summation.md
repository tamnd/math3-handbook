---
title: Partial summation
---

You know the sums $A(x) = \sum_{n \le x} a_n$ of a sequence, and you want the sums of $a_n f(n)$ for a smooth function $f$. For example $a_n = 1$ and $f(t) = \frac1t$ ask for a harmonic sum. Integration by parts does this for integrals. @fig:ands-partial-summation shows the same for sums.

::: figure fig:ands-partial-summation {fig=t3-ands-partial-summation width=1}
The sum $\sum_{n \le 6} \tau(n) f(n)$ for $f(t) = 4/(t + 1)$ as an area. (a) The columns with the width $\tau(n)$ and the height $f(n)$ stand side by side. (b) The same area in horizontal strips. Between the heights $f(6)$ and $f(1)$ the length of a strip at the height $f(t)$ is $A(t)$, and below $f(6)$ it is $A(6)$ (light).
:::

In (b) the light rectangle has the area $A(6) f(6)$. The rest has the area $\int A(t)\, \lvert f'(t) \rvert\, dt$, since a small step from $t$ to $t + dt$ lowers the height by $\lvert f'(t) \rvert\, dt$.

::: theorem thm:ands-partial-summation (Partial summation)
Let $m \ge 1$ be an integer, let $a_m, a_{m+1}, \dots$ be complex numbers, and let $A(t) = \sum_{m \le n \le t} a_n$. Let $x \ge m$ be real, and let $f \colon [m, x] \to \mathbb{C}$ have a continuous derivative. Then
$$ \sum_{m \le n \le x} a_n f(n) = A(x) f(x) - \int_m^x A(t) f'(t)\, dt . $$ {#eq:ands-partial-summation}
:::

::: proof
For $m \le n \le x$ we have $f(n) = f(x) - \int_n^x f'(t)\, dt$. Multiply by $a_n$ and add:
$$ \sum_{m \le n \le x} a_n f(n) = A(x) f(x) - \sum_{m \le n \le x} \int_n^x a_n f'(t)\, dt . $$
The term $n$ contributes $a_n f'(t)$ to the integrand exactly for the points $t \ge n$. So the finite sum of the integrals is one integral over $[m, x]$ with the integrand $f'(t) \sum_{m \le n \le t} a_n = A(t) f'(t)$.
:::

This is **partial summation**. For real numbers, $m = 1$ and an integer $x$ it is @prop:bv-abel-summation. Here $x$ is real, and $a_n$ and $f$ may be complex, as we need for $f(t) = t^{-s}$.

## Estimates and their signs

Let $g(x) > 0$. We write $f(x) = O(g(x))$ for $x \ge x_0$ if there is a constant $C$ with $\lvert f(x) \rvert \le C g(x)$ for all $x \ge x_0$. An equation such as $H(x) = \log x + \gamma + O(\frac1x)$ says that the difference of $H(x)$ and $\log x + \gamma$ is $O(\frac1x)$. We write $f(x) = o(g(x))$ if $f(x)/g(x) \to 0$, and $f(x) \sim g(x)$ if $f(x)/g(x) \to 1$, for $x \to \infty$. If the constant depends on a letter, the letter is an index. For example, $\log x = O_\varepsilon(x^\varepsilon)$ for $x \ge 1$ and each $\varepsilon > 0$, with the constant $\frac{1}{e\varepsilon}$.

Four rules are enough for this chapter. Each one follows from the definition.

- $O(g) + O(h) = O(g + h)$ and $O(g) \cdot O(h) = O(gh)$.
- If $f(t) = O(g(t))$ for $t \ge x_0$, then $\int_{x_0}^x f(t)\, dt = O\big( \int_{x_0}^x g(t)\, dt \big)$. The same holds for a sum.
- If $\int_{x_0}^\infty g(t)\, dt$ converges, then $\int_{x_0}^x f(t)\, dt = c + O\big( \int_x^\infty g(t)\, dt \big)$ with the constant $c = \int_{x_0}^\infty f(t)\, dt$. This is how a constant such as $\gamma$ appears.
- If $f(x) = O(g(x))$ and $g$ is bounded, then $e^{f(x)} = 1 + O(g(x))$.

::: pitfall pit:ands-exponential
You cannot take the exponential of an error that does not tend to 0. From $\log F(x) = G(x) + O(1)$ you get only that $F(x)/e^{G(x)}$ lies between two positive constants. And $f \sim g$ does not give $e^f \sim e^g$: take $f(x) = x + \log x$ and $g(x) = x$. In the same way, you cannot differentiate an estimate.
:::

## Two sums that come back

The table compares the harmonic sum $H(x) = \sum_{n \le x} \frac1n$ with $\log x + \gamma$, and the logarithm of a factorial with $x \log x - x$.

| $x$ | $H(x)$ | $\log x + \gamma$ | $\log x!$ | $x \log x - x$ |
| --- | --- | --- | --- | --- |
| $10$ | 2.92897 | 2.87980 | 15.10 | 13.03 |
| $10^2$ | 5.18738 | 5.18239 | 363.74 | 360.52 |
| $10^3$ | 7.48547 | 7.48497 | 5 912.13 | 5 907.76 |

The first error is about $\frac{1}{2x}$. The second grows by about $\frac12 \log 10$ from line to line.

::: proposition prop:ands-basic-sums (Two basic sums)
For real $x \ge 1$
$$ \sum_{n \le x} \frac1n = \log x + \gamma + O\Big( \frac1x \Big) , $$ {#eq:ands-harmonic}
and for $x \ge 2$
$$ \log \lfloor x \rfloor ! = \sum_{n \le x} \log n = x \log x - x + O(\log x) . $$ {#eq:ands-log-factorial}
In the first formula the error is at most $\frac1x$ in absolute value.
:::

::: proof
Take $a_n = 1$, so $A(t) = \lfloor t \rfloor = t - \{t\}$ with the fractional part $0 \le \{t\} < 1$. With $f(t) = \frac1t$ we get
$$ \sum_{n \le x} \frac1n = \frac{\lfloor x \rfloor}{x} + \int_1^x \frac{\lfloor t \rfloor}{t^2}\, dt = 1 - \frac{\{x\}}{x} + \log x - \int_1^x \frac{\{t\}}{t^2}\, dt . $$
By @ex:bv-harmonic, $\gamma = 1 - \int_1^\infty \frac{\{t\}}{t^2}\, dt$. So the difference of the sum and $\log x + \gamma$ is $\int_x^\infty \frac{\{t\}}{t^2}\, dt - \frac{\{x\}}{x}$. Both terms lie between 0 and $\frac1x$, so their difference is at most $\frac1x$ in absolute value.

With $f(t) = \log t$ we get
$$ \sum_{n \le x} \log n = (x - \{x\}) \log x - \int_1^x \frac{t - \{t\}}{t}\, dt = x \log x - x + 1 - \{x\} \log x + \int_1^x \frac{\{t\}}{t}\, dt . $$
The last three terms lie between $1 - \log x$ and $1 + \log x$.
:::


::: example ex:ands-theta-pi (From π to θ)
Let $a_n = 1$ when $n$ is a prime and $a_n = 0$ otherwise. Then $A(t) = \pi(t)$. With $f(t) = \log t$ and $m = 2$ we get
$$ \theta(x) = \sum_{p \le x} \log p = \pi(x) \log x - \int_2^x \frac{\pi(t)}{t}\, dt . $$ {#eq:ands-theta-pi}
By @thm:cheb-bounds $\pi(t) \le \frac{4t}{\log t}$ for $t \ge 2$. (T1 has this for integers. The function $\frac{t}{\log t}$ increases from $t = e$ on, and for $2 \le t < 3$ we have $\pi(t) = 1$.) So the integral is at most $\int_2^x \frac{4\, dt}{\log t}$. Cut it at $\sqrt x$. The first part is at most $\frac{4 \sqrt x}{\log 2}$, and the second at most $\frac{4x}{\log \sqrt x}$. So $\theta(x) = \pi(x) \log x + O\big( \frac{x}{\log x} \big)$ for $x \ge 2$. For $x = 10^6$ the two terms are $\pi(x) \log x = 1\,084\,490$ and $\theta(x) = 998\,484$, and without the integral the error is almost 9 percent.
:::

::: check chk:ands-partial-summation
1. Check @eq:ands-partial-summation by hand for $a_n = 1$, $f(t) = t^2$, $m = 1$ and $x = 3$.
2. Is $x^2 + 5x = O(x^2)$ for $x \ge 1$? Is it $x^2 + O(1)$? Is $x^2 + 5x \sim x^2$?
3. Find $\sum_{n \le x} \frac{\log n}{n}$ up to an error $O\big( \frac{\log x}{x} \big)$ and a constant that you need not compute.
:::
