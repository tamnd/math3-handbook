---
title: "Positive terms and comparison"
---

When all the terms of a series are positive, the partial sums only go up. Then there are only two cases: the partial sums grow beyond every number, or they stay below some bound. This section shows that in the second case the series has a sum. Then it compares series with each other.

## Bounded partial sums

If $a_k \ge 0$ for every $k$, then $S_{n+1} = S_n + a_{n+1} \ge S_n$. So the partial sums never go down: they form a nondecreasing sequence. This is weaker than an increasing sequence in the sense of @def:npt-monotone, because a term $a_{n+1} = 0$ gives $S_{n+1} = S_n$. The partial sums cannot jump as in @sec:inf-no-sum.

::: theorem thm:inf-bounded (Bounded partial sums)
Let $a_k \ge 0$ for every $k$. If there is a number $M$ such that $S_n \le M$ for every $n$, then the series $a_1 + a_2 + \dots$ has a sum $S$, and $S \le M$.
:::

::: proof
We build closed intervals $[L_0, R_0]$, $[L_1, R_1]$, $\dots$, each inside the one before it and half as wide. Each interval has two properties: some partial sum is at least its left end, and no partial sum is larger than its right end. The first interval is $[S_1, M]$. If $[L, R]$ is built, let $c = \frac{L + R}{2}$ be its midpoint. If some partial sum is at least $c$, the next interval is $[c, R]$. If not, it is $[L, c]$. In both cases the two properties still hold.

The widths are $\frac{M - S_1}{2^j}$, and they go down to 0. By @rem:rexp-complete, exactly one real number $S$ lies in all the intervals. It is in $[S_1, M]$, so $S \le M$.

Now let $\varepsilon > 0$. Choose $j$ so that the width of $[L_j, R_j]$ is less than $\varepsilon$. Some partial sum $S_N$ is at least $L_j$. The partial sums never go down, so $S_n \ge L_j$ for every $n \ge N$. Also $S_n \le R_j$. So $S_n$ and $S$ both lie in $[L_j, R_j]$, and $|S_n - S| < \varepsilon$ for every $n \ge N$.
:::

The proof rests on @rem:rexp-complete, which S18 took on trust. Without it, the theorem fails: in a world of fractions only, a series of fractions with bounded partial sums can have no sum that is a fraction. The decimals of $\sqrt2$ give one: $1 + 0.4 + 0.01 + 0.004 + \dots$

## Squares in the denominator

::: example ex:inf-squares (A bound for the squares)
Take the series $1 + \frac14 + \frac19 + \frac1{16} + \dots = \sum_{k=1}^{\infty} \frac1{k^2}$. For $k \ge 2$, $k^2 > k(k - 1)$, so
$$ \frac1{k^2} < \frac1{k(k - 1)} = \frac1{k - 1} - \frac1k. $$
The right side is a difference of neighbours, so its sum telescopes by @thm:sig-telescope. @fig:inf-squares compares the two kinds of terms. For $n \ge 2$,
$$ S_n = 1 + \sum_{k=2}^{n} \frac1{k^2} < 1 + \sum_{k=2}^{n} \left(\frac1{k - 1} - \frac1k\right) = 1 + 1 - \frac1n = 2 - \frac1n < 2. $$
The terms are positive, so by @thm:inf-bounded the series has a sum, and the sum is at most 2.
:::

::: figure fig:inf-squares {fig=s20-inf-squares width=0.7}
The bars $\frac1{k^2}$ for $k = 2, \dots, 10$, drawn dark, inside the light bars $\frac1{k(k - 1)}$. The light bars add up to less than 1, so the dark bars do too.
:::

The proof gives a bound, but not the sum. Finding the sum was a famous problem, now called the Basel problem. Jacob, Johann and Daniel Bernoulli tried it without success. Leonhard Euler solved it in 1735 [@oconnor1998e]:
$$ 1 + \frac14 + \frac19 + \frac1{16} + \dots = \frac{\pi^2}{6} \approx 1.6449. $$

| $n$ | 1 | 2 | 5 | 10 | 100 | 1000 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $S_n$ | $1$ | $1.25$ | $1.4636$ | $1.5498$ | $1.6350$ | $1.6439$ |
| $2 - \frac1n$ | $1$ | $1.5$ | $1.8$ | $1.9$ | $1.99$ | $1.999$ |

@fig:inf-basel shows the partial sums and the bounds for the first 20 values of $n$.

::: figure fig:inf-basel {fig=s20-inf-basel width=0.65}
The partial sums of $\sum \frac1{k^2}$ for $n = 1, \dots, 20$ (dark dots) and the bounds $2 - \frac1n$ (hollow dots). The dark dots rise towards the dashed line at $\frac{\pi^2}{6} \approx 1.645$, and the bounds rise towards 2.
:::

## The series of e

S18 met another series with positive terms. Let $s_j = 1 + 1 + \frac1{2!} + \dots + \frac1{j!}$. By @thm:enum-series, $s_j < e \le s_j + \frac{1}{j! \cdot j}$. So $|s_j - e| \le \frac1{j! \cdot j} \le \frac1j$, and the partial sums settle near $e$:
$$ 1 + 1 + \frac1{2!} + \frac1{3!} + \frac1{4!} + \dots = e. $$
The partial sums settle fast. Eleven terms, up to $\frac1{10!}$, give $e$ to seven decimals, $2.7182818$.

## The comparison test

The bound for the squares compared one series with another, term by term. The same idea works in general.

::: theorem thm:inf-compare (The comparison test)
Let $0 \le a_k \le b_k$ for every $k$.

1. If $\sum b_k$ has a sum, then $\sum a_k$ has a sum.
2. If $\sum a_k$ is divergent, then $\sum b_k$ is divergent.
:::

::: proof
Let $S_n$ and $T_n$ be the partial sums of $\sum a_k$ and $\sum b_k$. Then $S_n \le T_n$ for every $n$.

1. Let $B$ be the sum of $\sum b_k$. First, $T_m \le B$ for every $m$. If $T_m > B$ for some $m$, then $T_n \ge T_m$ for $n \ge m$, since the $T_n$ never go down. So the tolerance $T_m - B$ fails for every $N$, which is impossible. So $S_n \le T_n \le B$ for every $n$, and @thm:inf-bounded gives a sum for $\sum a_k$.
2. If $\sum b_k$ had a sum, part 1 would give a sum for $\sum a_k$.
:::

::: example ex:inf-compare (Two comparisons)
For every $k \ge 1$, $\sqrt{k} \le k$, so $\frac1{\sqrt k} \ge \frac1k$. The harmonic series is divergent, so by part 2 the series $\sum \frac1{\sqrt k}$ is divergent too. Its partial sum $S_{100}$ is about $18.59$.

For every $k \ge 1$, $\frac1{2^k + 1} < \frac1{2^k}$. Zeno's series has a sum, so by part 1 the series $\sum \frac1{2^k + 1}$ has a sum too, and the sum is less than 1.
:::

::: pitfall pit:inf-wrong-way (A comparison in the wrong direction)
Minh says: "$\frac1{k^2} \le \frac1k$, and the harmonic series is divergent, so $\sum \frac1{k^2}$ is divergent." The comparison test says nothing here. A series below a divergent series can have a sum, as @ex:inf-squares shows. To prove divergence, put the divergent series below. To prove a sum, put the series with a sum above.
:::

::: check chk:inf-compare
1. Show that the partial sums of $\sum_{k=1}^{\infty} \frac1{k^3}$ are less than 2. Does the series have a sum?
2. Does $\sum_{k=1}^{\infty} \frac{1}{10^k + k}$ have a sum? Compare it with a series whose sum you know.
3. Does $\sum_{k=1}^{\infty} \frac{2}{k}$ have a sum? Give a reason.
4. Compute $s_4 = 1 + 1 + \frac1{2!} + \frac1{3!} + \frac1{4!}$ as a fraction, and give the interval for $e$ from @thm:enum-series.
:::
