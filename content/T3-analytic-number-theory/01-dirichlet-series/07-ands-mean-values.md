---
title: Mean values
---

If $h = f * g$, then $\sum_{n \le x} h(n)$ is the sum of $f(a) g(b)$ over the lattice points $(a, b)$ with $ab \le x$. T1 counted such points for $f = g = \mathbf{1}$, with one cut at $\sqrt x$ (@prop:arf-hyperbola). We need two functions and a cut that we can choose.

::: lemma lem:ands-hyperbola (Hyperbola method)
Let $f$ and $g$ be arithmetic functions with the sums $F(x) = \sum_{n \le x} f(n)$ and $G(x) = \sum_{n \le x} g(n)$. Let $y, z \ge 1$ be real numbers and $x = yz$. Then
$$ \sum_{n \le x} (f * g)(n) = \sum_{a \le y} f(a)\, G\Big( \frac xa \Big) + \sum_{b \le z} g(b)\, F\Big( \frac xb \Big) - F(y)\, G(z) . $$ {#eq:ands-hyperbola}
:::

::: proof
The left side is the sum of $f(a) g(b)$ over the pairs of positive integers with $ab \le x$. Such a pair has $a \le y$ or $b \le z$, since otherwise $ab > yz = x$. The pairs with $a \le y$ give the first sum, because $b$ runs up to $\frac xa$. The pairs with $b \le z$ give the second sum. A pair with both $a \le y$ and $b \le z$ has $ab \le x$, and it is counted twice. These pairs have the sum $F(y) G(z)$.
:::

::: figure fig:ands-hyperbola {fig=t3-ands-hyperbola width=0.8}
The lattice points with $ab \le 30$. The first sum of the lemma, here with $y = 5$, takes the points in the vertical strip $a \le 5$. The second takes the points in the horizontal strip $b \le 6$. The points in the rectangle (dark) are in both.
:::

@fig:ands-hyperbola shows the two strips for $x = 30$. A computer needs only the sums $F$ and $G$ at about $y + z$ points. With $y = z = 10^3$ it finds $D(10^6) = 13\,970\,034$ from 2000 terms. A free cut is useful when we know more about one of the sums, as in Chapters 3 and 9.

## The mean value of a function

If $\frac1x \sum_{n \le x} f(n)$ has a limit for $x \to \infty$, the limit is the **mean value of an arithmetic function** $f$. What is the mean value of $\mu(n)^2$, that is, which part of the integers is squarefree? One quarter of the integers is divisible by 4, one ninth by 9, and so on. If these conditions were independent, the answer would be $\prod_p (1 - \frac{1}{p^2}) = \frac{1}{\zeta(2)} = 0.6079$. The next theorem proves it.

::: theorem thm:ands-mean-value (Mean value of a convolution)
Let $f = \mathbf{1} * g$ with $\sum_{n = 1}^\infty \frac{\lvert g(n) \rvert}{n} < \infty$. Then $f$ has the mean value $\sum_{n = 1}^\infty \frac{g(n)}{n}$.
:::

::: proof
We have $f(n) = \sum_{d \mid n} g(d)$, and there are $\lfloor \frac xd \rfloor$ multiples of $d$ up to $x$. So
$$ \sum_{n \le x} f(n) = \sum_{d \le x} g(d) \Big\lfloor \frac xd \Big\rfloor = x \sum_{d \le x} \frac{g(d)}{d} + O\Big( \sum_{d \le x} \lvert g(d) \rvert \Big) . $$ {#eq:ands-mean-sum}
Divide by $x$. The first term tends to $\sum \frac{g(d)}{d}$. For the error term cut the sum at $\sqrt x$. We have $\frac1x \le \frac{1}{\sqrt x} \cdot \frac1d$ for $d \le \sqrt x$, and $\frac1x \le \frac1d$ for $\sqrt x < d \le x$. So the error is at most $\frac{1}{\sqrt x} \sum_d \frac{\lvert g(d) \rvert}{d} + \sum_{d > \sqrt x} \frac{\lvert g(d) \rvert}{d}$, and both parts tend to 0.
:::

In terms of functions, $\sum f(n) n^{-s} = \zeta(s)\, G(s)$, where $G$ is the series of $g$, and the mean value is $G(1)$. For $f(n) = \mu(n)^2$ the table of @sec:ands-euler-product gives $G(s) = \frac{1}{\zeta(2s)}$.

::: corollary cor:ands-squarefree (Squarefree numbers)
For $x \ge 1$
$$ \sum_{n \le x} \mu(n)^2 = \frac{6}{\pi^2}\, x + O(\sqrt x) . $$
:::

::: proof
From $\frac{1}{\zeta(2s)} = \sum \mu(d) d^{-2s}$ we read $g(d^2) = \mu(d)$, and $g(n) = 0$ if $n$ is not a square. By uniqueness $\mu^2 = \mathbf{1} * g$. So
$$ \sum_{n \le x} \mu(n)^2 = \sum_{d \le \sqrt x} \mu(d) \Big\lfloor \frac{x}{d^2} \Big\rfloor = x \sum_{d \le \sqrt x} \frac{\mu(d)}{d^2} + O(\sqrt x) . $$ {#eq:ands-squarefree-count}
The sum over all $d$ is $\frac{6}{\pi^2}$, by @prop:ands-first-series. The missing part is at most $\frac1x + \int_{\sqrt x}^\infty \frac{du}{u^2} = \frac1x + \frac{1}{\sqrt x}$. Multiplied by $x$ this is $O(\sqrt x)$.
:::

| $x$ | squarefree $n \le x$ | $\frac{6}{\pi^2} x$ | error |
| --- | --- | --- | --- |
| $10^2$ | 61 | 60.79 | 0.21 |
| $10^4$ | 6 083 | 6 079.27 | 3.73 |
| $10^6$ | 607 926 | 607 927.10 | $-1.10$ |

The errors are much smaller than $\sqrt x$.

## The divisor problem

For $\tau = \mathbf{1} * \mathbf{1}$ the theorem does not apply, since $\sum \frac1n$ diverges. The mean of $\tau$ has no limit. If we use only the sum $\sum_{a \le x} \lfloor \frac xa \rfloor$, we make an error $O(1)$ for each $a$, which is $O(x)$ in all. With the cut at $\sqrt x$ there are only $2 \sqrt x$ such errors.

::: theorem thm:ands-divisor (Dirichlet's divisor theorem)
For $x \ge 1$
$$ D(x) = \sum_{n \le x} \tau(n) = x \log x + (2\gamma - 1)\, x + O(\sqrt x) . $$ {#eq:ands-divisor}
:::

::: proof
Take $f = g = \mathbf{1}$ and $y = z = \sqrt x$ in @lem:ands-hyperbola. Then $F(u) = G(u) = \lfloor u \rfloor$, and
$$ D(x) = 2 \sum_{a \le \sqrt x} \Big\lfloor \frac xa \Big\rfloor - \lfloor \sqrt x \rfloor^2 . $$
In the first sum we drop the integer parts and make an error of at most 1 for each $a$. In the second term $\lfloor \sqrt x \rfloor = \sqrt x + O(1)$, so its square is $x + O(\sqrt x)$. With @eq:ands-harmonic at the point $\sqrt x$
$$ D(x) = 2x \Big( \log \sqrt x + \gamma + O\Big( \frac{1}{\sqrt x} \Big) \Big) - x + O(\sqrt x) = x \log x + (2\gamma - 1)\, x + O(\sqrt x) . $$
:::

| $x$ | $D(x)$ | main terms | error | error divided by $\sqrt x$ |
| --- | --- | --- | --- | --- |
| $10^2$ | 482 | 475.96 | 6.04 | 0.604 |
| $10^4$ | 93 668 | 93 647.72 | 20.28 | 0.203 |
| $10^6$ | 13 970 034 | 13 969 941.89 | 92.11 | 0.092 |

The last column gets smaller, so the exponent $\frac12$ is probably too large. Which exponents $\theta$ are possible in $O(x^\theta)$? This is the **Dirichlet divisor problem**. The error is not $O(x^\theta)$ for any $\theta < \frac14$, and it is an open conjecture that every $\theta > \frac14$ is possible [@titchmarsh1986, Chapter 12]. In Chapter 9 we prove $O(x^{1/3} \log x)$ with exponential sums.

## The circle problem

How many pairs of integers $(a, b)$ have $a^2 + b^2 \le x$? The number is $\sum_{0 \le n \le x} r_2(n)$, where $r_2(n)$ is the number of pairs with $a^2 + b^2 = n$. The sum starts at $n = 0$ here, and $r_2(0) = 1$ counts the origin.

| $x$ | pairs | $\pi x$ | error |
| --- | --- | --- | --- |
| $10^2$ | 317 | 314.16 | 2.84 |
| $10^4$ | 31 417 | 31 415.93 | 1.07 |
| $10^6$ | 3 141 549 | 3 141 592.65 | $-43.65$ |

::: proposition prop:ands-circle (Lattice points in a disc)
For $x \ge 1$
$$ \sum_{0 \le n \le x} r_2(n) = \pi x + O(\sqrt x) . $$
The estimate is also true for the sum from $n = 1$.
:::

The idea is in @fig:ands-circle. Put a square of side 1 around each lattice point of the disc. The total area of the squares is the number that we want. Their union is almost the disc of radius $\sqrt x$. @exr:ands-circle asks you to complete the proof.

::: figure fig:ands-circle {fig=t3-ands-circle width=0.6}
The unit squares around the 69 lattice points with $a^2 + b^2 \le 20$. They cover the inner circle with the radius $\sqrt{20} - \frac{\sqrt2}{2}$, and they lie in the outer circle with the radius $\sqrt{20} + \frac{\sqrt2}{2}$. The middle circle has the radius $\sqrt{20}$.
:::

The **Gauss circle problem** asks for the best exponent in this error term. Again $\frac14$ is the conjecture. The two problems are close relatives.

::: example ex:ands-two-squares (The circle by the hyperbola method)
By @prop:sqs-r2, $r_2(n) = 4 \sum_{d \mid n} \chi(d)$ for $n \ge 1$. Here $\chi(d)$ is $1$ for $d = 4k + 1$, it is $-1$ for $d = 4k + 3$, and it is 0 for even $d$. So $r_2 = 4\, (\mathbf{1} * \chi)$, and the sums of $\chi$ are only 0 and 1. In the lemma with $f = \mathbf{1}$, $g = \chi$ and $y = z = \sqrt x$ the first sum and the product are $O(\sqrt x)$. So
$$ \sum_{1 \le n \le x} \frac{r_2(n)}{4} = \sum_{b \le \sqrt x} \chi(b) \Big\lfloor \frac xb \Big\rfloor + O(\sqrt x) = x \sum_{b \le \sqrt x} \frac{\chi(b)}{b} + O(\sqrt x) . $$
The series $1 - \frac13 + \frac15 - \cdots$ has the sum $\frac\pi4$ (@prop:leibniz-pi), and what is missing after $\sqrt x$ is at most $\frac{1}{\sqrt x}$. So we get $\frac{\pi x}{4} + O(\sqrt x)$ again.
:::

::: check chk:ands-mean-values
1. Use @lem:ands-hyperbola with $y = 2$ and $z = 5$ to find $D(10)$.
2. Let $g(1) = 1$, $g(2) = -1$ and $g(n) = 0$ otherwise. Which $f$ is $\mathbf{1} * g$, and what is its mean value?
3. The function $\log n$ has no mean value. Does $\Lambda(n)$ have one? What do Chebyshev's bounds tell you?
:::
