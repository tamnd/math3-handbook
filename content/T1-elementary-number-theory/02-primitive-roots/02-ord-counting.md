---
title: Counting by orders
---

Modulo a prime $p$, how many units have each order? The answer comes from a counting identity of Gauss and from Lagrange's bound on the roots of a polynomial.

::: theorem thm:ord-sum-phi (The sum of phi over the divisors)
For every $n \geq 1$,
$$
\sum_{d \mid n} \varphi(d) = n,
$$
where the sum runs over the positive divisors $d$ of $n$.
:::

::: proof
Write each of the $n$ fractions $\frac{1}{n}, \frac{2}{n}, \dots, \frac{n}{n}$ in lowest terms as $\frac{j}{d}$. Its denominator $d$ divides $n$, and $1 \leq j \leq d$ with $\gcd(j, d) = 1$. Conversely, each such pair $(d, j)$ comes from exactly one fraction, namely $\frac{k}{n}$ with $k = jn/d$. So the $n$ fractions are counted again when we count, for each divisor $d$ of $n$, the $\varphi(d)$ numbers $j$ coprime to $d$.
:::

::: lean thm:ord-sum-phi
:::

@fig:ord-sum-phi shows the proof for $n = 12$: $1 + 1 + 2 + 2 + 2 + 4 = 12$.

::: figure fig:ord-sum-phi {fig=t1-ord-sum-phi width=0.95}
The twelve fractions $\frac{k}{12}$ in lowest terms, sorted by their denominator $d$. The column of $d$ holds the $\varphi(d)$ fractions $\frac{j}{d}$ with $\gcd(j, d) = 1$, and the six columns hold $1 + 1 + 2 + 2 + 2 + 4 = 12$ fractions.
:::

Now we count the units of a given order modulo a prime.

::: proposition prop:ord-count-of-order-d (Units of each order modulo p)
Let $p$ be a prime and $d$ a divisor of $p - 1$. Then exactly $\varphi(d)$ units modulo $p$ have the order $d$.
:::

::: proof
Let $N(d)$ be the number of units of order $d$. Each unit has an order that divides $p - 1$, by @prop:ord-divides, so
$$
\sum_{d \mid p - 1} N(d) = p - 1.
$$
We show $N(d) \leq \varphi(d)$ for each $d$. If $N(d) = 0$, this is clear. Otherwise let $a$ have order $d$. The $d$ units $1, a, \dots, a^{d-1}$ are different, and each is a root of $x^d - 1$, since $(a^i)^d = (a^d)^i \equiv 1$. By @thm:zn-lagrange, $x^d - 1$ has at most $d$ roots modulo $p$, so these are all its roots. A unit of order $d$ is a root, so it is a power $a^k$ with $0 \leq k < d$. By @prop:ord-order-of-power, $a^k$ has order $d$ exactly when $\gcd(k, d) = 1$. So $N(d) = \varphi(d)$ in this case.

Now $N(d) \leq \varphi(d)$ for each $d$, and by @thm:ord-sum-phi both sums over the divisors of $p - 1$ equal $p - 1$. So $N(d) = \varphi(d)$ for every $d$.
:::

Modulo 13 the divisors of 12 are 1, 2, 3, 4, 6 and 12. The row of 13 in @fig:ord-orders-table has one unit of order 1 and one of order 2 (the unit 12). It has two of order 3 (3 and 9), two of order 4 (5 and 8), two of order 6 (4 and 10) and four of order 12 (2, 6, 7 and 11). These counts are $\varphi(1), \varphi(2), \varphi(3), \varphi(4), \varphi(6)$ and $\varphi(12)$.

::: pitfall pit:ord-composite-count (The count needs a prime)
The proof used Lagrange's bound, which holds only modulo a prime. Modulo 8 the bound fails: $x^2 \equiv 1$ has the four roots 1, 3, 5, 7. So three units have order 2, not $\varphi(2) = 1$, and no unit has order $4 = \varphi(8)$. Modulo a composite $n$, the count of units of order $d$ depends on the factorization of $n$, and @sec:ord-which-n works it out.
:::

::: check chk:ord-counting
1. Check @thm:ord-sum-phi for $n = 20$.
2. How many units modulo 31 have order 5? Order 6? Order 7?
3. List the units of order 2 modulo 15, and compare their number with $\varphi(2)$.
:::
