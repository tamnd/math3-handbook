---
title: Bertrand's postulate
---

In 1845 Joseph Bertrand needed, for a question about permutations, a prime $p$ with $m < p < 2m - 2$ for each $m > 3$. He checked this for every $m$ up to three million and used it as a postulate [@bertrand1845]. Chebyshev proved it in 1852 [@chebyshev1852]. Ramanujan gave a shorter proof in 1919 [@ramanujan1919]. The proof below is due to Erdős, who published it in 1932, while still a student [@erdos1932].

::: theorem thm:cheb-bertrand (Bertrand's postulate)
For every integer $n \geq 1$ there is a prime $p$ with $n < p \leq 2n$.
:::

::: lean thm:cheb-bertrand
:::

The statement is still called **Bertrand's postulate**, although it is a theorem. The proof has two parts. Small $n$ are checked with a chain of primes, and large $n$ by the central binomial coefficient.

::: proof
Small $n$. In the chain of primes
$$
2, \ 3, \ 5, \ 7, \ 13, \ 23, \ 43, \ 83, \ 163, \ 317, \ 631
$$
each term is less than twice the one before it. Let $1 \leq n < 631$, and let $q$ be the first term of the chain with $q > n$. If $q = 2$, then $n = 1$ and $p = 2$ works. Otherwise the term $q'$ before $q$ is at most $n$, and $q < 2q' \leq 2n$. So $p = q$ works.

Large $n$. Let $n \geq 512$, and suppose that no prime lies in $(n, 2n]$. Let $N = \binom{2n}{n}$. By @prop:cheb-central-primes, every prime factor $p$ of $N$ has $p \leq 2n/3$. Split them into two kinds.

- The primes $p \leq \sqrt{2n}$. There are fewer than $\sqrt{2n}$ of them, and each contributes $p^{v_p(N)} \leq 2n$.
- The primes $\sqrt{2n} < p \leq 2n/3$. Each contributes $p^{v_p(N)} \leq p$, and their product is less than $4^{2n/3}$ by @prop:cheb-primorial.

With @prop:cheb-central-bounds, this gives
$$
\frac{4^n}{2n} \leq N < (2n)^{\sqrt{2n}} \cdot 4^{2n/3}, \qquad \text{so} \qquad 4^{n/3} < (2n)^{1 + \sqrt{2n}} .
$$
Put $y = \sqrt{2n}$, so $y \geq 32$. Taking logarithms and dividing by $y$, the last inequality reads $h(y) < 0$, where
$$
h(y) = \frac{\log 2}{3}\, y - 2 \Big( 1 + \frac{1}{y} \Big) \log y .
$$
But $h(32) = 7.39\ldots - 7.14\ldots > 0$, and for $y \geq 32$,
$$
h'(y) = \frac{\log 2}{3} - \frac{2}{y} - \frac{2}{y^2} + \frac{2 \log y}{y^2} > 0.231 - 0.063 - 0.002 > 0 .
$$
So $h(y) > 0$ for all $y \geq 32$, a contradiction.
:::

The two parts overlap, since the chain covers every $n < 631$ and the inequality every $n \geq 512$. A closer computation shows that $4^{n/3} < (2n)^{1 + \sqrt{2n}}$ fails for every $n \geq 468$. @fig:cheb-bertrand-chain shows the chain.

::: figure fig:cheb-bertrand-chain {fig=t1-cheb-bertrand-chain width=0.95}
The chain of primes from 2 to 631 on a logarithmic scale, with the powers of 2 below. Each prime is less than twice the one before it, so each interval $(n, 2n]$ with $n < 631$ contains a term of the chain.
:::

## Consequences

Bertrand's postulate bounds the gaps between consecutive primes. Let $p_k$ be the $k$th prime, so $p_1 = 2$, $p_2 = 3$ and $p_3 = 5$.

::: proposition prop:cheb-gaps (Gaps after a prime)
For every $k \geq 1$, $p_{k + 1} < 2 p_k$. So $p_k \leq 2^k$, and $\pi(2^k) \geq k$.
:::

::: proof
By @thm:cheb-bertrand with $n = p_k$, some prime lies in $(p_k, 2p_k]$. It is not $2p_k$, so $p_{k + 1} < 2p_k$. Induction from $p_1 = 2$ gives $p_k \leq 2^k$. So the $k$ primes $p_1, \dots, p_k$ are at most $2^k$, and $\pi(2^k) \geq k$.
:::

The same method gives more. Ramanujan proved that $(n, 2n]$ contains at least 2, 3, 4 and 5 primes for $n \geq 6$, $9$, $15$ and $21$ [@ramanujan1919]. Only $n = 1, 2, 3, 5$ have a single prime in $(n, 2n]$. Each of the following questions is still open.

- Legendre asked whether a prime always lies between $m^2$ and $(m + 1)^2$.
- Are there infinitely many twin primes, pairs $p$, $p + 2$ that are both prime?
- Goldbach asked whether every even number $n \geq 4$ is a sum of two primes.

::: check chk:cheb-bertrand
1. Find the least prime in $(n, 2n]$ for $n = 10$, $100$ and $1000$.
2. Extend the chain past 631 by three more primes, each less than twice the one before.
3. Why does @thm:cheb-bertrand give a prime with exactly $d$ decimal digits for every $d \geq 1$?
:::
