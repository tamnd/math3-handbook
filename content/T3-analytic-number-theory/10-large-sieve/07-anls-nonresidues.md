---
title: Least nonresidues
---

For an odd prime $p$ let $n_p$ be the least positive quadratic nonresidue modulo $p$. It is a prime number, and $n_p < \sqrt p + 1$ (@prop:qres-least-nonresidue). How large can it be?

## The table

If the primes $2, 3, 5, \dots$ behave as independent coins, then $n_p$ is the $k$-th prime $p_k$ for a share $2^{-k}$ of all primes $p$. The table counts the 9591 odd primes below $10^5$.

| $n_p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Primes $p$ | 4808 | 2408 | 1202 | 602 | 306 | 152 | 65 | 32 | 9 | 6 | 1 |
| $2^{-k} \cdot 9591$ | 4795.5 | 2397.8 | 1198.9 | 599.4 | 299.7 | 149.9 | 74.9 | 37.5 | 18.7 | 9.4 | 4.7 |

The mean of $n_p$ is 3.6004. The largest value is 31, and it occurs only for $p = 31\,391$. @fig:anls-nonresidue shows the shares.

::: figure fig:anls-nonresidue {fig=t3-anls-nonresidue width=0.8}
The share of the odd primes below $10^5$ with a given least nonresidue (filled dots), and the powers $2^{-k}$ (rings on a dashed line). The vertical scale is logarithmic.
:::

For a fixed $k$ the share $2^{-k}$ is a theorem: by quadratic reciprocity the condition is a condition on the class of $p$ modulo $8 p_2 \cdots p_k$. But this says nothing about the primes with an unusually large $n_p$. It is conjectured that $n_p = O_\varepsilon(p^\varepsilon)$ for every $\varepsilon > 0$. The large sieve shows that the exceptions are very few, and this was Linnik's first use of it.

## Why the large sieve fits

Fix $y$, and let $p$ be a prime with $n_p > y$. Then all integers $n \le y$ are residues modulo $p$, and so are all products of them. So the numbers whose prime factors are all at most $y$ miss *half* of the classes modulo $p$. If there are many such $p$, then the sieve says that there are few such numbers. But we can count these numbers, and there are many.

::: lemma lem:anls-exceptions
Let $N \ge 1$ and $y \ge 1$ be real. Let $B$ be the number of odd primes $p \le N$ with $n_p > y$, and let $\Psi$ be the number of integers $n \le N^2$ that have no prime factor above $y$. Then
$$ B \le \frac{2N^2}\Psi . $$ {#eq:anls-exceptions}
:::

::: proof
Let $\mathcal Z$ be the set of the $\Psi$ integers. It lies in $(0, N^2]$. Let $p$ be one of the $B$ primes. Then $y < n_p < p$, so $p$ divides no element of $\mathcal Z$. Each element is a product of primes up to $y$, and these are residues modulo $p$. So $\mathcal Z$ misses the class 0 and the $\frac{p - 1}2$ classes of nonresidues. With $\nu(p) = \frac{p + 1}2$ we have $\frac{\nu(p)}{p - \nu(p)} = \frac{p + 1}{p - 1} > 1$. For all other primes take $\nu = 0$. We use @thm:anls-sieve with $Q = \lfloor N \rfloor$. In $L$ we keep only the terms where $q$ is one of the $B$ primes, so $L \ge B$. Hence $\Psi \cdot B \le N^2 + N^2$.
:::

For $N = 10^5$ and $y = 100$ we have $\Psi = 8\,800\,084$, and the lemma says that at most 2272 of the 9591 primes have $n_p > 100$. The true number is 0. The strength of the lemma is not in such small numbers. It lies in the case that $y$ is a small power of $N$.

## Numbers without large prime factors

::: lemma lem:anls-smooth
For every integer $k \ge 2$ there is a constant $c_k > 0$ such that for all real $x \ge 1$ at least $c_k x$ integers $n \le x$ have no prime factor above $x^{1/k}$.
:::

::: proof
Let $u = x^{1/k}$, and let $\mathcal P$ be the set of the primes $p$ with $u^{1 - 1/k} < p \le u$. By Mertens' second formula (@thm:ands-mertens) the sum of $\frac1p$ over $\mathcal P$ tends to $-\log(1 - \frac1k) > \frac1k$ for $x \to \infty$. So it is at least $\frac1{2k}$ for $x \ge x_k$.

Take $k$ primes $q_1, \dots, q_k$ from $\mathcal P$, where the order counts and repetitions are permitted. Their product is at most $u^k = x$ and greater than $u^{k - 1}$. For each positive integer $m \le \frac x{q_1 \cdots q_k}$ the number $n = m q_1 \cdots q_k$ is at most $x$. Here $m < u$, so $n$ has no prime factor above $u$. Since $\lfloor t \rfloor \ge \frac t2$ for $t \ge 1$, the number of all tuples $(m, q_1, \dots, q_k)$ is at least
$$ \sum_{q_1, \dots, q_k \in \mathcal P} \frac x{2 q_1 \cdots q_k} = \frac x2 \Big( \sum_{p \in \mathcal P} \frac1p \Big)^k \ge \frac x{2(2k)^k} . $$
How often does the same $n$ occur? An $n \le u^k$ has at most $\frac k{1 - 1/k} \le 2k$ prime factors from $\mathcal P$, counted with multiplicity. So it comes from at most $(2k)^k$ tuples. For $x \ge x_k$ there are at least $\frac x{2(2k)^{2k}}$ such $n$. For $1 \le x < x_k$ the number $n = 1$ is enough if $c_k \le \frac1{x_k}$.
:::

::: theorem thm:anls-linnik (Linnik)
For every $\varepsilon > 0$ there is a constant $C(\varepsilon)$ such that for all $N \ge 1$ at most $C(\varepsilon)$ odd primes $p \le N$ have no quadratic nonresidue up to $N^\varepsilon$.
:::

::: proof
We may assume $\varepsilon \le 1$. Let $k = \lceil \frac2\varepsilon \rceil \ge 2$ and $x = N^2$. Then $x^{1/k} \le N^\varepsilon$. By @lem:anls-smooth at least $c_k N^2$ integers up to $N^2$ have no prime factor above $N^\varepsilon$. So @lem:anls-exceptions with $y = N^\varepsilon$ gives $B \le \frac2{c_k}$.
:::

The constant $C(\varepsilon)$ is effective, because $x_k$ can be computed from Mertens' formula with an explicit error. It is very large for small $\varepsilon$. The theorem counts the primes up to $N$ against $N^\varepsilon$ and not against $p^\varepsilon$. Intervals $(\sqrt N, N]$ repair this: the number of $p \le N$ with $n_p > p^\varepsilon$ is $O_\varepsilon(\log\log N)$ for $N \ge 3$. So these exceptions form a very thin set.

::: check chk:anls-nonresidues
1. Find $n_7$, $n_{23}$ and $n_{71}$.
2. For which $p$ is $n_p > 3$? Give the classes modulo 24.
3. Where does the proof of @lem:anls-exceptions use that $\mathcal Z$ misses about half of the classes, and not only one class?
:::
