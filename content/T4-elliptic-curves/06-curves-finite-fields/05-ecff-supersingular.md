---
title: Supersingular and ordinary curves
---

The tables of @sec:ecff-counting showed two curves with exactly $p + 1$ points at half of the primes. These are the first examples of a class of curves that behaves differently in characteristic $p$.

## The definition

::: definition def:ecff-supersingular (Supersingular and ordinary curves)
Let $E$ be an elliptic curve over $\mathbb{F}_q$, $q = p^k$, with trace of Frobenius $a$. Then $E$ is a **supersingular elliptic curve** when $p \mid a$, and an **ordinary elliptic curve** otherwise.
:::

For a prime $q = p \ge 5$, Hasse's bound gives $|a_p| \le 2\sqrt{p} < p$, since $p > 4$. So $p \mid a_p$ only when $a_p = 0$: the curve is supersingular exactly when $\#E(\mathbb{F}_p) = p + 1$. For $p = 2$ and $p = 3$ the values $a_p = \pm p$ are also allowed. The curve $y^2 + y = x^3 - x$ has $a_3 = -3$, so it is supersingular at 3, though its count $7$ differs from $4$.

There are other descriptions. Write $E[p]$ for the group of points $P \in E(\overline{\mathbb{F}}_q)$ with $pP = O$. Then $E$ is supersingular exactly when $E[p] = \{O\}$, and ordinary exactly when $E[p] \cong \mathbb{Z}/p$ [@silverman2009, Theorem V.3.1 and Exercise 5.10]. Chapter 9 shows that the endomorphisms of a supersingular curve can form a noncommutative ring.

## Two families

::: proposition prop:ecff-x3-minus-x (The curve $y^2 = x^3 - x$ at $p \equiv 3 \pmod 4$)
Let $p$ be a prime with $p \equiv 3 \pmod 4$, and $E$ the curve $y^2 = x^3 - x$ over $\mathbb{F}_p$. Then $\#E(\mathbb{F}_p) = p + 1$, so $a_p = 0$ and $E$ is supersingular.
:::

::: proof
The discriminant is 64, so $E$ is an elliptic curve over $\mathbb{F}_p$ for odd $p$. Put $f(x) = x^3 - x$ and $S = \sum_{x \in \mathbb{F}_p} \left(\frac{f(x)}{p}\right)$. As $x$ runs over $\mathbb{F}_p$, so does $-x$, so $S = \sum_x \left(\frac{f(-x)}{p}\right)$. Now $f(-x) = -f(x)$, and $\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2} = -1$ by @thm:qres-supplements, since $(p - 1)/2$ is odd. By @prop:qres-multiplicative,
$$ S = \sum_x \left(\frac{-1}{p}\right)\left(\frac{f(x)}{p}\right) = -S . $$
So $S = 0$, and @prop:ecff-legendre-count gives $\#E(\mathbb{F}_p) = p + 1$.
:::

::: proposition prop:ecff-x3-plus-1 (The curve $y^2 = x^3 + 1$ at $p \equiv 2 \pmod 3$)
Let $p$ be a prime with $p \equiv 2 \pmod 3$ and $p \ge 5$, and $E$ the curve $y^2 = x^3 + 1$ over $\mathbb{F}_p$. Then $\#E(\mathbb{F}_p) = p + 1$, so $a_p = 0$ and $E$ is supersingular.
:::

::: proof
The discriminant is $-432 = -2^4 \cdot 3^3$, so $E$ is an elliptic curve over $\mathbb{F}_p$ for $p \ge 5$. Since $p - 1 \equiv 1 \pmod 3$, the numbers 3 and $p - 1$ are coprime. So $x \mapsto x^3$ is one to one on the cyclic group $\mathbb{F}_p^\times$ of order $p - 1$, and with $0 \mapsto 0$ it is a bijection of $\mathbb{F}_p$. Hence $u = x^3 + 1$ runs over $\mathbb{F}_p$ exactly once as $x$ does, and
$$ \sum_x \left(\frac{x^3 + 1}{p}\right) = \sum_{u \in \mathbb{F}_p} \left(\frac{u}{p}\right) = \frac{p - 1}{2} - \frac{p - 1}{2} = 0 , $$
by @prop:qres-half. @prop:ecff-legendre-count gives $\#E(\mathbb{F}_p) = p + 1$.
:::

At the other primes both curves are ordinary. For $y^2 = x^3 - x$ and $p \equiv 1 \pmod 4$, write $p = A^2 + B^2$ with $B$ even and $A + B \equiv 1 \pmod 4$. Then $a_p = 2A$, a formula that goes back to Gauss [@irelandrosen1990, Chapter 18]. Since $p$ is not a square, $A \ne 0$ and $a_p \ne 0$. For $p = 13 = 3^2 + 2^2$ we get $A = 3$ and $a_{13} = 6$, as in the table. @fig:ecff-supersingular shows the two kinds of primes.

::: figure fig:ecff-supersingular {fig=t4-ecff-supersingular width=0.9}
The trace $a_p = p + 1 - \#E(\mathbb{F}_p)$ of $y^2 = x^3 - x$ for the 45 odd primes $p < 200$. The 24 primes with $p \equiv 3 \pmod 4$ give $a_p = 0$, on the axis. The 21 primes with $p \equiv 1 \pmod 4$ give nonzero values between the curves $\pm 2\sqrt{p}$.
:::

## Every value occurs

Hasse's bound leaves room for $2\lfloor 2\sqrt{p} \rfloor + 1$ counts over $\mathbb{F}_p$. Deuring showed that the bound is the only restriction.

::: theorem thm:ecff-deuring (Deuring's theorem)
Let $p$ be a prime and $m$ an integer with $|m| \le 2\sqrt{p}$. Then some elliptic curve over $\mathbb{F}_p$ has exactly $p + 1 - m$ points, that is, $a_p = m$.
:::

Deuring proved it by lifting curves to characteristic 0 and counting curves with complex multiplication [@deuring1941]. We do not prove it. For $p = 101$ the interval is $[82, 122]$, and the curves $y^2 = x^3 + ax + b$ with $a, b \in \mathbb{F}_{101}$ give all 41 counts (@fig:ecff-hasse-interval). The two ends occur least often, 25 times each, and the middle count 102 most often. William Waterhouse found in 1969 which traces occur over $\mathbb{F}_q$ for every prime power $q$.

Over $\mathbb{F}_5$ the bound allows the nine counts $2, \dots, 10$. The 20 pairs $(a, b) \in \mathbb{F}_5^2$ with $4a^3 + 27b^2 \ne 0$ give all of them.

| $\#E(\mathbb{F}_5)$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| $a_5$ | 4 | 3 | 2 | 1 | 0 | $-1$ | $-2$ | $-3$ | $-4$ |
| pairs $(a, b)$ | 1 | 2 | 3 | 2 | 4 | 2 | 3 | 2 | 1 |
| $f(x)$ for a curve $y^2 = f(x)$ | $x^3 + 2x$ | $x^3 + 4x + 2$ | $x^3 + x$ | $x^3 + 3x + 2$ | $x^3 + 1$ | $x^3 + 2x + 1$ | $x^3 + 4x$ | $x^3 + x + 1$ | $x^3 + 3x$ |

The counts $N$ and $12 - N$ occur equally often. The reason works for every $p \ge 5$, and pairs $N$ with $2p + 2 - N$. Fix a nonsquare $d \in \mathbb{F}_p$, and let $f(x) = x^3 + ax + b$ and $f_d(x) = x^3 + d^2 a x + d^3 b$. Then $f_d(dx) = d^3 f(x)$, and $d^3$ is a nonsquare. So $\left(\frac{f_d(dx)}{p}\right) = -\left(\frac{f(x)}{p}\right)$. As $x$ runs over $\mathbb{F}_p$ so does $dx$, and @eq:ecff-legendre-count turns the trace $a_p$ of $y^2 = f(x)$ into $-a_p$ for $y^2 = f_d(x)$. Since $4(d^2a)^3 + 27(d^3b)^2 = d^6(4a^3 + 27b^2)$, the map $(a, b) \mapsto (d^2 a, d^3 b)$ is a bijection of the pairs with $4a^3 + 27b^2 \neq 0$. Over $\mathbb{F}_5$ with $d = 2$ the curve $y^2 = x^3 + 2x$ becomes $y^2 = x^3 + 3x$.

::: figure fig:ecff-hasse-interval {fig=t4-ecff-hasse-interval width=0.9}
For each of the 41 integers $N$ in the Hasse interval $[82, 122]$ for $p = 101$, the number of pairs $(a, b) \in \mathbb{F}_{101}^2$ with $4a^3 + 27b^2 \ne 0$ for which $y^2 = x^3 + ax + b$ has $N$ points. Every bar is positive. The 10 100 pairs give 700 curves with 102 points, the supersingular ones.
:::

::: check chk:ecff-supersingular
1. Is $y^2 = x^3 + 1$ supersingular over $\mathbb{F}_{11}$? Over $\mathbb{F}_{13}$?
2. Which counts $\#E(\mathbb{F}_3)$ belong to supersingular curves over $\mathbb{F}_3$?
3. Find $a_{17}$ for $y^2 = x^3 - x$ from $17 = A^2 + B^2$, and compare it with the table.
:::
