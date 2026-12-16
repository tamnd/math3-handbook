---
title: "Partial sums that do not settle"
---

A series can be divergent even when its partial sums stay between two numbers. This section shows such a series, warns about brackets in an endless sum, and gives a test that finds many divergent series at once.

## One, zero, one, zero

The series
$$ 1 - 1 + 1 - 1 + 1 - \dots $$
has the terms $a_k = (-1)^{k+1}$. Its partial sums are $1, 0, 1, 0, \dots$: $S_n = 1$ for odd $n$ and $S_n = 0$ for even $n$. They do not grow beyond every number, since they stay between 0 and 1. But they never settle, because they jump between two values forever (@fig:inf-zigzag).

::: proposition prop:inf-jump (A series that jumps)
The series $1 - 1 + 1 - 1 + \dots$ is divergent.
:::

::: proof
Suppose that a number $S$ is its sum. Take the tolerance $\varepsilon = \frac12$. There is an $N$ such that $|S_n - S| < \frac12$ for every $n \ge N$. Choose an odd $n \ge N$. Then $S_n = 1$ and $S_{n+1} = 0$, so $|1 - S| < \frac12$ and $|0 - S| < \frac12$. The first inequality gives $S > \frac12$, and the second gives $S < \frac12$. This is impossible, so the series has no sum.
:::

::: figure fig:inf-zigzag {fig=s20-inf-zigzag width=0.7}
The partial sums of $1 - 1 + 1 - 1 + \dots$ jump between 1 and 0. A band of width 1 around a number $S$ cannot hold the dots at 1 and the dots at 0 together. The band shown is the one around $S = \frac12$, and all the dots lie on its edges, not inside.
:::

::: pitfall pit:inf-brackets (Brackets in an endless sum)
Kenji puts brackets in two ways:
$$ (1 - 1) + (1 - 1) + \dots = 0 + 0 + \dots = 0, \qquad 1 + (-1 + 1) + (-1 + 1) + \dots = 1 + 0 + 0 + \dots = 1. $$
He concludes that $0 = 1$. The error is that brackets change the series. The first bracketed series has the partial sums $S_2, S_4, S_6, \dots$ of the old series, and the second has $S_1, S_3, S_5, \dots$. Each new series has a sum, but the old one has none. When a series has a sum $S$, brackets cannot change it. The partial sums of the new series are some of the old partial sums, in order, so they also settle near $S$. In a divergent series, brackets can give any of several answers.
:::

## The terms of a series with a sum

If a series has a sum, its partial sums come close to each other. Two neighbour partial sums differ by one term, since $a_n = S_n - S_{n-1}$. So the terms must get small.

::: theorem thm:inf-term-test (The terms of a series with a sum)
If the series $a_1 + a_2 + \dots$ has a sum, then its terms settle near 0: for every $\varepsilon > 0$ there is an $N$ such that $|a_n| < \varepsilon$ for every $n \ge N$.
:::

::: proof
Let $S$ be the sum, and let $\varepsilon > 0$. There is an $M$ such that $|S_n - S| < \frac\varepsilon2$ for every $n \ge M$. Let $N = M + 1$. For $n \ge N$, both $n$ and $n - 1$ are at least $M$. So
$$ |a_n| = |S_n - S_{n-1}| = |(S_n - S) - (S_{n-1} - S)| \le |S_n - S| + |S_{n-1} - S| < \frac\varepsilon2 + \frac\varepsilon2 = \varepsilon. $$
:::

We use the theorem in the other direction. If the terms do not settle near 0, the series has no sum.

::: example ex:inf-term-test (Divergent at once)
The terms of $1 - 1 + 1 - \dots$ are $1$ or $-1$, so $|a_n| = 1$ for every $n$, and they do not settle near 0. The series is divergent. The same test is a second proof of @prop:inf-jump.

The series $\frac12 + \frac23 + \frac34 + \dots = \sum_{k=1}^{\infty} \frac{k}{k + 1}$ has the terms $1 - \frac1{k + 1}$, which settle near 1. So it is divergent. Every arithmetic series except $0 + 0 + \dots$ fails the test too, which gives a second proof of @ex:inf-arith.
:::

::: pitfall pit:inf-converse (Small terms are not enough)
Sara says: "The terms $\frac1n$ settle near 0, so the harmonic series has a sum." This uses @thm:inf-term-test in the wrong direction. The theorem says that terms which settle near 0 are needed for a sum. It does not say that they are enough. The harmonic series has terms that settle near 0, and by @thm:inf-harmonic it has no sum. The test can prove that a series is divergent. It can never prove that a series has a sum.
:::

So far we have three kinds of behaviour. The partial sums can settle near a number, they can grow beyond every number, or they can do neither, as in @fig:inf-zigzag. The next section shows that the third kind cannot happen when all the terms are positive.

::: check chk:inf-no-sum
1. Write the first six partial sums of $2 - 3 + 2 - 3 + \dots$, where the terms are $2$ and $-3$ in turn. Does the series have a sum?
2. Use @thm:inf-term-test to show that $\sum_{k=1}^{\infty} \frac{2k}{k + 3}$ is divergent.
3. Mai says: "The terms of $\sum_{k=1}^{\infty} \frac1{k^2}$ settle near 0, so this series has a sum." Is her reason correct?
4. Put brackets in $1 - 1 + 1 - 1 + \dots$ to get the sum $1 + 0 + 0 + \dots$, and say which partial sums the new series keeps.
:::
