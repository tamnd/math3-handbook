---
title: "Growing without end, and increasing sequences"
---

Some sequences have no limit because they grow past every bound, like the presses of the square button from 1.1. They still go somewhere, and we can say where. Then we compare growing sequences by speed, and we prove the theorem that settles the calculator game: an increasing sequence that stays below a bound has a limit.

## Tending to infinity

::: definition def:sql-infinity (Tending to infinity)
A sequence $a_n$ **tends to infinity** if for every level $M$ there is a whole number $N$ such that
$$ a_n > M \quad \text{for every } n \ge N. $$
We write $a_n \to \infty$ or $\lim_{n \to \infty} a_n = \infty$. In the same way, $a_n \to -\infty$ if for every $M$ the terms are less than $M$ from some index on.
:::

A sequence that tends to infinity is still divergent: $\infty$ is not a number, and the definition of @sec:sql-tends does not apply to it. The game is the same as before, with a level in place of a band. One player names a level $M$, as high as she likes, and the other must answer with an $N$ from which all terms are above it.

::: example ex:sql-sqrt-infinity (Roots, powers and logarithms grow without end)
For $a_n = \sqrt n$ and a level $M > 0$, $\sqrt n > M$ exactly when $n > M^2$. So $N = M^2 + 1$ works when $M$ is whole, as in @fig:sql-infinity. For $a_n = \log_2 n$, $\log_2 n > M$ exactly when $n > 2^M$, so the logarithm tends to infinity too, though it reaches $M = 30$ only after a billion terms. For $b > 1$, @thm:gsq-size of S20 says that $b^n \to \infty$.
:::

::: figure fig:sql-infinity {fig=s24-sql-infinity width=0.9}
The terms $\sqrt{n}$ and the level $M = 5$. Every term from $N = 26$ on is above the level. The level $M = 10$ needs $N = 101$.
:::

::: proposition prop:sql-reciprocal (Large and small)
Let $a_n > 0$ for every $n$. Then $a_n \to \infty$ exactly when $\frac{1}{a_n} \to 0$.
:::

::: proof
For $M > 0$ and $\varepsilon = \frac1M$, the inequalities $a_n > M$ and $\frac{1}{a_n} < \varepsilon$ say the same thing. So an $N$ that works for one works for the other.
:::

::: pitfall pit:sql-unbounded (Unbounded is not the same as tending to infinity)
The sequence $0, 2, 0, 4, 0, 6, \dots$, with $a_n = n$ for even $n$ and $a_n = 0$ for odd $n$, has no upper bound. But it does not tend to infinity, since it keeps coming back to 0. The definition asks that all terms from some index on are above the level, not some of them.
:::

## The ladder of growth

The sequences $\log_2 n$, $n^2$, $2^n$ and $n!$ all tend to infinity, but at different speeds. At $n = 20$ they are about 4.3, 400, a million and $2.4 \cdot 10^{18}$. We say that $b_n$ *grows faster than* $a_n$ when $\frac{a_n}{b_n} \to 0$. To prove such statements we use the quotient of two neighbouring terms.

::: proposition prop:sql-ratio (The ratio test for sequences)
Let $a_n > 0$ for every $n$, and suppose that $\frac{a_{n+1}}{a_n} \to \rho$ with $\rho < 1$. Then $a_n \to 0$.
:::

::: proof
Let $q = \frac{1 + \rho}{2}$, so that $\rho < q < 1$. With the tolerance $q - \rho$, there is an $m$ such that $\frac{a_{n+1}}{a_n} < q$ for every $n \ge m$. Then $a_{m+1} < q\,a_m$, $a_{m+2} < q^2 a_m$, and by induction $0 < a_n < a_m q^{n-m}$ for $n > m$. The right side is a constant times $q^n$, which tends to 0. The squeeze @thm:sql-squeeze gives $a_n \to 0$.
:::

The test compares the sequence with a geometric one. It says nothing when $\rho = 1$: the ratios of $\frac1n$ and of $1$ both tend to 1, and only the first tends to 0.

::: proposition prop:sql-ladder (The ladder of growth)
Let $k \ge 1$ be a whole number and $b > 1$. Then
$$ \frac{\log_2 n}{n} \to 0, \qquad \frac{n^k}{b^n} \to 0, \qquad \frac{b^n}{n!} \to 0, \qquad \frac{n!}{n^n} \to 0. $$
So each of $\log_2 n$, $n^k$, $b^n$, $n!$ and $n^n$ grows faster than the one before.
:::

::: proof
For $a_n = \frac{n^k}{b^n}$ the ratio is $\frac{a_{n+1}}{a_n} = \frac{1}{b}\left(1 + \frac1n\right)^k$. By the rules, $\left(1 + \frac1n\right)^k \to 1$, so the ratio tends to $\frac1b < 1$, and @prop:sql-ratio applies.

For $a_n = \frac{b^n}{n!}$ the ratio is $\frac{b}{n + 1}$, which tends to $0 < 1$.

For $a_n = \frac{n!}{n^n}$ the ratio is
$$ \frac{(n + 1)!}{(n + 1)^{n+1}} \cdot \frac{n^n}{n!} = \frac{n^n}{(n + 1)^n} = \frac{1}{\left(1 + \frac1n\right)^n} \le \frac12, $$
since $\left(1 + \frac1n\right)^n \ge 1 + n \cdot \frac1n = 2$ by @prop:dbl-bernoulli. So $a_{n+1} \le \frac12 a_n$, and $0 < a_n \le \left(\frac12\right)^{n-1} a_1$ tends to 0.

For the logarithm, let $k$ be the whole number with $2^k \le n < 2^{k+1}$. Then $k \le \log_2 n < k + 1$, so
$$ 0 \le \frac{\log_2 n}{n} < \frac{k + 1}{2^k} = 2 \cdot \frac{k + 1}{2^{k+1}}. $$
By the second limit with $b = 2$, the right side is less than any given $\varepsilon$ once $k$ is large enough, say $k \ge K$. Every $n \ge 2^K$ has $k \ge K$, so $\frac{\log_2 n}{n} < \varepsilon$ for these $n$.
:::

@fig:sql-growth shows the ladder for $n \le 20$. The order holds only from some index on: $n^{10}$ is larger than $2^n$ for every $n$ from 2 to 58, and $2^n$ passes it for good only at $n = 59$. This is the pitfall of @pit:sql-table again. The sequence $\frac{1000^n}{n!}$ of that pitfall tends to 0 by the ratio $\frac{1000}{n + 1}$, but its ratio falls below 1 only at $n = 1000$.

::: figure fig:sql-growth {fig=s24-sql-growth width=0.9}
The ladder of growth on a logarithmic scale, for $n = 1, \dots, 20$. A geometric sequence such as $2^n$ is a straight line on this scale. The powers of $n$ bend down below it, and $n!$ bends up above it.
:::

## Increasing sequences with a bound

Many sequences come with no formula for their limit. For them we need a way to prove that a limit exists without naming it. The following theorem is the most useful one. A sequence is *increasing* if $a_n \le a_{n+1}$ for every $n$, as in S20, and it is *bounded above* if there is a number $B$ with $a_n \le B$ for every $n$.

::: theorem thm:sql-monotone (Increasing and bounded)
An increasing sequence that is bounded above has a limit. A decreasing sequence that is bounded below has a limit.
:::

::: proof
Let $a_n$ be increasing with $a_n \le B$ for every $n$. We build closed intervals by halving, as in @fig:sql-bisection. Start with $[l_0, u_0] = [a_1, B]$. Each interval will have two properties: some term is at least its left end, and no term is larger than its right end. The first interval has them, because of $a_1$ and $B$.

Given $[l_k, u_k]$, let $m$ be its midpoint. If some term is at least $m$, take $[l_{k+1}, u_{k+1}] = [m, u_k]$. If not, take $[l_k, m]$. In both cases the new interval keeps the two properties. Each interval lies inside the one before, and the $k$-th has the width $\frac{B - a_1}{2^k}$, which tends to 0. By the completeness of the real numbers, @rem:rexp-complete, exactly one number $L$ lies in all of them.

We prove that $a_n \to L$. Let $\varepsilon > 0$, and choose $k$ with $\frac{B - a_1}{2^k} < \varepsilon$. Some term $a_M$ is at least $l_k$. Since the sequence increases, $a_n \ge a_M \ge l_k$ for every $n \ge M$, and $a_n \le u_k$ by the second property. So both $a_n$ and $L$ lie in $[l_k, u_k]$, and $|a_n - L| \le u_k - l_k < \varepsilon$ for $n \ge M$.

If $a_n$ is decreasing and bounded below, then $-a_n$ is increasing and bounded above. It has a limit, and by part 2 of @thm:sql-rules so does $a_n$.
:::

::: figure fig:sql-bisection {fig=s24-sql-bisection width=0.9}
The proof for $a_n = 2 - \frac1n$ with the bound $B = 3$. No term reaches 2, so the kept intervals are $[1, 3]$, $[1, 2]$, $[1.5, 2]$, $[1.75, 2]$ and $[1.875, 2]$. They close in on the limit 2.
:::

The theorem takes the completeness of the real numbers on trust, as S18 did. In the rational numbers it fails: the terms of Heron's rule are fractions, they decrease from $x_1$ on, and they stay above 1, but no fraction is their limit.

## The calculator game, solved

::: proposition prop:sql-cos (The cosine button)
Let $x_0$ be any real number and $x_{n+1} = \cos x_n$. Then the sequence tends to the one number $L$ with $\cos L = L$, and $L = 0.739\,085\ldots$
:::

::: proof
For $a$ and $b$ in $[0, 1]$, the proof of @prop:sql-inside gives
$$ |\cos a - \cos b| = 2\left|\sin\frac{a + b}{2}\right|\left|\sin\frac{a - b}{2}\right| \le \sin 1 \cdot |a - b|, $$
since $\frac{a + b}{2}$ lies in $[0, 1]$, where the sine increases and is at most $\sin 1 = 0.841\ldots$ Also, the cosine falls on $[0, 1]$ and maps it into $[\cos 1, 1] = [0.540\ldots, 1]$.

First let $x_0 = 1$. Then all terms lie in $[0, 1]$. Since $x_2 = 0.857\ldots < x_0$, the cosine gives $x_3 > x_1$, and once more $x_4 < x_2$. By induction the terms with even index decrease and those with odd index increase. By @thm:sql-monotone they have limits $A$ and $B$. By @prop:sql-inside, $B = \cos A$ and $A = \cos B$. Then $|A - B| \le \sin 1 \cdot |A - B|$ with $\sin 1 < 1$, so $A = B$. Call it $L$. Then $\cos L = L$, and all terms tend to $L$.

Now let $x_0$ be any number. Then $x_1$ lies in $[-1, 1]$ and $x_2 = \cos x_1$ in $[\cos 1, 1]$. From $n = 2$ on, all terms lie in $[0, 1]$, and
$$ |x_{n+1} - L| = |\cos x_n - \cos L| \le \sin 1 \cdot |x_n - L|. $$
So $|x_n - L| \le (\sin 1)^{n-2}\,|x_2 - L|$, which tends to 0. If also $\cos L' = L'$, the start $x_0 = L'$ gives the constant sequence $L'$, which must tend to $L$, so $L' = L$.
:::

The proof also explains the speed of the calculator. Near $L$ the error shrinks by about the factor $\sin L = 0.67$ at each press, so ten presses gain only about two digits. Heron's rule, where the digits double, is much faster.

::: check chk:sql-growth
1. For $a_n = n^2 - 10n$, find an $N$ such that $a_n > 1000$ for every $n \ge N$.
2. Use the ratio test to show that $\frac{n^3}{3^n} \to 0$.
3. Which grows faster, $n^{100}$ or $1.01^n$? Which is larger at $n = 100$?
4. The sequence $a_1 = 1$, $a_{n+1} = \sqrt{2 + a_n}$ increases and stays below 2. What does @thm:sql-monotone say about it, and what is the limit?
:::
