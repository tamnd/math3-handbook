---
title: "The numbers e and pi as limits"
---

In S18 we met the number $e$ as the one number that lies in all the intervals between $a_n = \left(1 + \frac1n\right)^n$ and $b_n = \left(1 + \frac1n\right)^{n+1}$. In S19 we met $\pi$ as half the length of the unit circle. Now we can say both facts in the language of limits, measure how fast the sequences approach their limits, and prove that $e$ is not a fraction.

## The limit that defines e

::: proposition prop:sql-e-limit (Compound interest tends to e)
$$ \lim_{n \to \infty} \left(1 + \frac1n\right)^n = e \qquad \text{and} \qquad \lim_{n \to \infty} \left(1 + \frac1n\right)^{n+1} = e. $$
:::

::: proof
By @def:enum-e, $a_n \le e \le b_n$ for every $n$. Also $b_n - a_n = a_n\left(1 + \frac1n - 1\right) = \frac{a_n}{n}$, and $a_n < 3$ by @prop:enum-between. So
$$ 0 \le e - a_n \le b_n - a_n < \frac{3}{n}, \qquad 0 \le b_n - e \le b_n - a_n < \frac3n. $$
Both bounds tend to 0, and the squeeze @thm:sql-squeeze gives the two limits.
:::

The same intervals give a limit with a minus sign. For $n \ge 2$, put $m = n - 1$. Then
$$ \left(1 - \frac1n\right)^n = \left(\frac{n - 1}{n}\right)^n = \frac{1}{\left(\frac{m + 1}{m}\right)^{m+1}} = \frac{1}{b_m}. $$
As $n$ grows, so does $m$, and $b_m \to e$. By the quotient rule, $\left(1 - \frac1n\right)^n \to \frac1e = 0.367\,879\ldots$ A loan that loses a fraction $\frac1n$ of its value $n$ times keeps about 37 % of it when $n$ is large.

::: pitfall pit:sql-one-power (One to the power infinity)
"The base $1 + \frac1n$ tends to 1, and every power of 1 is 1, so $\left(1 + \frac1n\right)^n \to 1$." This is wrong, because the exponent grows at the same time as the base shrinks towards 1. The rules of @thm:sql-rules handle a product of a fixed number of factors, and here the number of factors grows with $n$. A calculator can make the same mistake. For $n = 10^{16}$ it stores $1 + 10^{-16}$ as 1, and it shows $\left(1 + \frac1n\right)^n = 1$.
:::

## How fast

The bound $e - a_n < \frac3n$ is honest about the speed: the error of $a_n$ shrinks like $\frac1n$, and not faster.

| $n$ | 1 | 10 | 100 | 1000 |
|---|---|---|---|---|
| $a_n$ | 2 | 2.593\,742 | 2.704\,814 | 2.716\,924 |
| $e - a_n$ | 0.718 | 0.124\,5 | 0.013\,47 | 0.001\,358 |
| $n(e - a_n)$ | 0.718 | 1.245 | 1.347 | 1.358 |

The last row seems to approach $1.359 = \frac{e}{2}$, so $e - a_n$ is about $\frac{e}{2n}$. Each new correct digit costs ten times as many compoundings. The sums of S18 are far better. Let $s_n = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{n!}$. By @thm:enum-series,
$$ 0 < e - s_n \le \frac{1}{n! \cdot n}, $$
so $s_n \to e$ by the squeeze, and with an error that shrinks faster than $b^{-n}$ for every $b > 1$, by @prop:sql-ladder. Already $s_{10} = 2.718\,281\,801$ has seven correct decimals. @fig:sql-e-speed compares the two errors.

::: figure fig:sql-e-speed {fig=s24-sql-e-speed width=0.9}
The errors $e - \left(1 + \frac1n\right)^n$ and $e - s_n$ on a logarithmic scale. The first falls slowly, like $\frac{e}{2n}$. The second falls faster than every geometric sequence and is below $10^{-9}$ at $n = 12$.
:::

## The number e is irrational

The fast series does more than compute $e$. Its error is so small that $e$ cannot be a fraction.

::: theorem thm:sql-e-irrational (e is irrational)
The number $e$ is not a quotient $\frac{p}{q}$ of two whole numbers.
:::

::: proof
Suppose that $e = \frac{p}{q}$ with whole numbers $p$ and $q \ge 1$. Since $2 < e < 3$, $e$ is not a whole number, so $q \ge 2$. Take $j = q$ in @thm:enum-series:
$$ s_q < e \le s_q + \frac{1}{q! \cdot q}. $$
Multiply by $q!$. The number $M = q!\,s_q = q! + q! + \frac{q!}{2!} + \dots + \frac{q!}{q!}$ is whole, since each $\frac{q!}{k!}$ with $k \le q$ is whole. The number $q!\,e = (q - 1)!\,p$ is whole too. But
$$ M < q!\,e \le M + \frac{1}{q} \le M + \frac12, $$
and no whole number lies strictly above $M$ and at most $M + \frac12$. So $e$ is not a fraction.
:::

The proof works because the series converges fast. For the slow sequence $a_n$ the same idea fails: its error $\frac{e}{2n}$ is too large to trap a whole number.

## Pi as a limit of polygons

Archimedes computed $\pi$ from regular polygons inside and around a circle. Inside the unit circle, a regular polygon with $n$ sides has $n$ equal sides, and each faces the angle $\frac{2\pi}{n}$ at the centre. Half of such a side is $\sin\frac{\pi}{n}$, so half the perimeter is
$$ p_n = n\sin\frac{\pi}{n}. $$
The hexagon gives $p_6 = 6 \cdot \frac12 = 3$, and the polygon with 12 sides gives $p_{12} = 3.105\,8\ldots$ (@fig:sql-polygon).

::: figure fig:sql-polygon {fig=s24-sql-polygon width=0.8}
Regular polygons with 6 and 12 sides inside the unit circle. Half the perimeter is $p_n = n\sin\frac{\pi}{n}$, and the polygons fill the circle more and more closely.
:::

::: proposition prop:sql-pi (Polygons tend to the circle)
For every whole number $n \ge 3$,
$$ \pi - \frac{\pi^3}{2n^2} \le n\sin\frac{\pi}{n} < \pi, \qquad \text{so} \qquad \lim_{n \to \infty} n\sin\frac{\pi}{n} = \pi. $$
:::

::: proof
Let $x = \frac{\pi}{n}$, so $0 < x < \frac{\pi}{2}$. By @thm:nfo-sinc, $\cos x < \frac{\sin x}{x} < 1$. Multiply by $\pi = nx$: $\pi\cos x < n\sin x < \pi$. By the double-angle formula and $|\sin u| \le |u|$,
$$ 1 - \cos x = 2\sin^2\frac{x}{2} \le 2 \cdot \frac{x^2}{4} = \frac{x^2}{2}. $$
So $\pi\cos x \ge \pi - \frac{\pi x^2}{2} = \pi - \frac{\pi^3}{2n^2}$. Both bounds tend to $\pi$, and the squeeze gives the limit.
:::

Archimedes doubled the number of sides from 6 to 12, 24, 48 and 96. The inscribed polygon with 96 sides gives $p_{96} = 3.141\,03\ldots$, and the polygon around the circle gave him the upper bound. He found that $\pi$ lies between $3\frac{10}{71}$ and $3\frac17$. The bound of the proposition shows why doubling helps: each doubling divides the error bound by 4.

::: check chk:sql-e
1. Find $\lim_{n \to \infty} \left(1 + \frac{1}{2n}\right)^{2n}$ and $\lim_{n \to \infty} \left(1 + \frac1n\right)^{n+5}$.
2. Use the table to estimate how large $n$ must be for $\left(1 + \frac1n\right)^n$ to give $e$ to four decimal places.
3. How many terms $s_n$ of the series are enough for the error bound $\frac{1}{n! \cdot n}$ to be below $10^{-6}$?
4. Compute $p_4 = 4\sin\frac{\pi}{4}$ and $p_8$, and check them against the bound of @prop:sql-pi.
:::
