---
title: "Sums that grow without bound"
---

Some series have no sum, because their partial sums grow beyond every number. This section names such series and finds them among the arithmetic series. Then it turns to the harmonic series, whose terms get small but whose partial sums still grow without bound.

## Partial sums that pass every number

The series $1 + 1 + 1 + \dots$ has the partial sums $S_n = n$. Suppose that some number $S$ is its sum. Take the tolerance $\varepsilon = 1$. For every $n > S + 1$, the partial sum $S_n = n$ is more than $S + 1$, so it is outside the band from $S - 1$ to $S + 1$. So no $N$ works, and $S$ is not the sum.

::: definition def:inf-divergent (Divergent series)
A series that has no sum is a **divergent series**. We also say that the series diverges.
:::

The argument for $1 + 1 + 1 + \dots$ works for every series whose partial sums grow beyond every number.

::: proposition prop:inf-beyond (Partial sums without a bound)
Suppose that for every number $M$ there is an $N$ such that $S_n > M$ for every $n \ge N$. Then the series is divergent.
:::

::: proof
Let $S$ be a number, and take $M = S + 1$. There is an $N$ such that $S_n > S + 1$ for every $n \ge N$. So with the tolerance $\varepsilon = 1$, the partial sums from $N$ on lie outside the band around $S$. No partial sum after $N$ is in it, so $S$ is not the sum of the series. This is true for every number $S$, so the series has no sum.
:::

If the partial sums go below every number in the same way, the series is also divergent. The proof is the same, with $M = S - 1$.

::: example ex:inf-arith (Arithmetic series)
Let $a_1, a_2, \dots$ be arithmetic with the step $d > 0$. By @prop:ari-unbounded, there is a $K$ such that $a_k > 1$ for every $k \ge K$. So for $n \ge K$ the partial sum $S_n$ is at least $S_{K-1} + (n - K + 1)$, and this grows beyond every number. By @prop:inf-beyond, the series is divergent. For example, the partial sums of $3 + 7 + 11 + \dots$ are $S_n = n(2n + 1)$ by @thm:gau-sum. If $d < 0$, the partial sums go below every number. If $d = 0$, then $S_n = n a_1$. So the only arithmetic series with a sum is $0 + 0 + 0 + \dots$
:::

## The harmonic series

The series
$$ 1 + \frac12 + \frac13 + \frac14 + \dots = \sum_{k=1}^{\infty} \frac1k $$
is the harmonic series. Its terms get small, and its partial sums $H_n$ grow slowly.

| $n$ | 1 | 2 | 4 | 8 | 10 | 100 | 1000 | $10^6$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $H_n$ | $1$ | $1.5$ | $2.083$ | $2.718$ | $2.929$ | $5.187$ | $7.485$ | $14.393$ |

The table seems to say that the partial sums settle. From $n = 1000$ to $n = 1\,000\,000$ they grow by less than 7. But they pass every number, as Nicole Oresme proved in about 1350 [@mazet2003, pages 70 to 71]. His idea is to put the terms in groups, each with a sum of at least $\frac12$, as in @fig:inf-oresme:
$$ 1 + \frac12 + \underbrace{\frac13 + \frac14}_{\ge\, 2 \cdot \frac14} + \underbrace{\frac15 + \frac16 + \frac17 + \frac18}_{\ge\, 4 \cdot \frac18} + \underbrace{\frac19 + \dots + \frac1{16}}_{\ge\, 8 \cdot \frac1{16}} + \dots $$

::: figure fig:inf-oresme {fig=s20-inf-oresme width=0.8}
The terms $\frac1k$ for $k = 1, \dots, 16$ as bars. Each group of bars from $2^{m} + 1$ to $2^{m+1}$ is shaded in turn. The dashed line in each group is at the height of its last bar. Every bar of the group reaches this line, so the group adds at least $\frac12$.
:::

::: theorem thm:inf-oresme (The grouping of Oresme)
For every whole number $m \ge 0$,
$$ H_{2^m} = 1 + \frac12 + \dots + \frac1{2^m} \ge 1 + \frac m2. $$
:::

::: proof
We use induction on $m$. Base case: for $m = 0$, $H_1 = 1 = 1 + \frac02$.

Induction step. Assume $H_{2^m} \ge 1 + \frac m2$ for some $m \ge 0$. The partial sum $H_{2^{m+1}}$ adds to $H_{2^m}$ the terms from $\frac1{2^m + 1}$ to $\frac1{2^{m+1}}$. There are $2^{m+1} - 2^m = 2^m$ of these terms, and each is at least the last one, $\frac1{2^{m+1}}$. So they add at least $2^m \cdot \frac1{2^{m+1}} = \frac12$, and
$$ H_{2^{m+1}} \ge 1 + \frac m2 + \frac12 = 1 + \frac{m + 1}2. $$
By induction, the inequality holds for every $m \ge 0$.
:::

::: theorem thm:inf-harmonic (The harmonic series diverges)
The harmonic series $1 + \frac12 + \frac13 + \dots$ is divergent.
:::

::: proof
The terms are positive, so the partial sums increase: $H_{n+1} = H_n + \frac1{n+1} > H_n$. Let $M$ be a number, and choose a whole number $m > 2M$. Then $H_{2^m} \ge 1 + \frac m2 > M$ by @thm:inf-oresme. For every $n \ge 2^m$, $H_n \ge H_{2^m} > M$. By @prop:inf-beyond, the series is divergent.
:::

## How slowly the harmonic series grows

The theorem says that $H_n \ge 10$ from $n = 2^{18} = 262\,144$ on, since $1 + \frac{18}{2} = 10$. In fact $H_n$ first passes 10 at $n = 12\,367$. To pass 100, more than $10^{43}$ terms are needed. Grouping in the other direction gives an upper bound: $H_{2^m} \le 1 + m$ (@exr:inf-upper). So $H_{2^m}$ lies between $1 + \frac m2$ and $1 + m$, and the partial sums grow like the exponent $m$, not like $2^m$.

There is a sharper statement. Leonhard Euler showed in a paper written in 1734 that the difference $H_n - \ln n$ settles near a constant, and he computed it to five decimals [@euler1740]. Today we write
$$ H_n \approx \ln n + 0.5772. $$

| $n$ | 10 | 100 | 1000 | $10^6$ |
|:-:|:-:|:-:|:-:|:-:|
| $H_n - \ln n$ | $0.6264$ | $0.5822$ | $0.5777$ | $0.5772$ |

@fig:inf-harmonic-log compares the partial sums with the curve $y = \ln x + 0.5772$.

::: figure fig:inf-harmonic-log {fig=s20-inf-harmonic-log width=0.65}
The partial sums $H_n$ of the harmonic series for $n = 1, \dots, 40$, as dots, and the curve $y = \ln x + 0.5772$. The dots climb slowly but never stop, and they come close to the curve.
:::

We do not prove this here. The logarithm grows beyond every number, but slowly: $\ln n > 100$ needs $n > e^{100}$. The harmonic series is a warning that a table of partial sums cannot show whether a series has a sum.

::: check chk:inf-without-bound
1. Write the partial sums of $2 + 2 + 2 + \dots$. Explain with @prop:inf-beyond why the series has no sum.
2. Find a formula for the partial sums of $5 + 8 + 11 + \dots$. From which $n$ on are they more than 1000?
3. Use @thm:inf-oresme to give a whole number $n$ with $H_n > 6$.
4. Ana says: "The terms of the harmonic series go to 0, so the series has a sum." Is she right? Give a reason.
:::
