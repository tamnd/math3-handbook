---
title: A collection of problems
---

This section solves nine problems from the International Mathematical Olympiad. With IMO 1988 Problem 6 from @sec:oly-vieta and IMO 1990 Problem 3 and IMO 2007 Problem 5 from the exercises, they make twelve. @fig:oly-method-map shows which methods each one uses. Try each problem before you read the solution.

::: figure fig:oly-method-map {fig=t1-oly-method-map width=0.9}
The twelve olympiad problems of the chapter (rows) against the methods that their solutions in this book use (columns). Orders are used most often, in five problems. Ten of the twelve problems need two methods or more.
:::

::: example ex:oly-imo1964 (IMO 1964, Problem 1)
Find all positive integers $n$ with $7 \mid 2^n - 1$, and show that $7 \nmid 2^n + 1$ for every $n$ [@imo1964].

The order of 2 modulo 7 is 3, so $7 \mid 2^n - 1$ exactly when $3 \mid n$ (@prop:ord-divides). The powers $2^n$ modulo 7 are $1, 2, 4$ in turn, and none of them is $-1$.
:::

::: example ex:oly-imo1978 (IMO 1978, Problem 1)
The last three digits of $1978^m$ and $1978^n$ are equal, with $1 \leq m < n$. Find $m$ and $n$ with $m + n$ as small as possible [@imo1978].

We need $1000 \mid 1978^m (1978^k - 1)$ with $k = n - m$. The second factor is odd, so $8 \mid 1978^m$, which means $m \geq 3$. And $125 \mid 1978^k - 1$. Modulo 5, $1978 \equiv 3$ has order 4, so $4 \mid k$. By @thm:oly-lte, $v_5(1978^{4j} - 1) = v_5(1978^4 - 1) + v_5(j) = 1 + v_5(j)$. So $25 \mid j$ and $100 \mid k$. The least $m + n = 2m + k$ is $6 + 100$, at $m = 3$ and $n = 103$.
:::

::: example ex:oly-imo1981 (IMO 1981, Problem 3)
Find the maximum of $m^3 + n^3$ for integers $m, n \in \{1, 2, \dots, 1981\}$ with $(n^2 - mn - m^2)^2 = 1$ [@imo1981].

If $n < m$, then $|n^2 - mn - m^2| \geq m^2 > 1$, and $m = n$ forces $m = n = 1$. For $n > m$, the map $(m, n) \mapsto (n - m, m)$ changes the sign of $n^2 - mn - m^2$ and makes the pair smaller. So every solution descends to $(1, 1)$, and the solutions are the pairs of consecutive Fibonacci numbers. The largest with $n \leq 1981$ is $(987, 1597)$, and the maximum is $987^3 + 1597^3 = 5034507976$.
:::

::: example ex:oly-imo1986 (IMO 1986, Problem 1)
Let $d$ be a positive integer other than 2, 5 and 13. Show that $ab - 1$ is not a square for some distinct $a, b \in \{2, 5, 13, d\}$ [@imo1986].

Suppose $2d - 1$, $5d - 1$ and $13d - 1$ are all squares. The odd square $2d - 1$ is $1 \pmod 8$, so $d$ is odd. Then $5d - 1$ and $13d - 1$ are even squares $4u^2$ and $4w^2$. Their difference $8d$ gives $w^2 - u^2 = 2d \equiv 2 \pmod 4$. But a difference of two squares is never $2 \pmod 4$.
:::

::: example ex:oly-imo1999 (IMO 1999, Problem 4)
Find all pairs $(n, p)$ with $p$ prime, $1 \leq n \leq 2p$ and $n^{p-1} \mid (p - 1)^n + 1$ [@imo1999].

The pairs $(1, p)$ work. For $p = 2$ we get also $n = 2$. Let $p$ be odd and $n > 1$. Then $(p - 1)^n + 1$ is odd, so $n$ is odd. Let $q$ be the least prime factor of $n$. The order of $p - 1$ modulo $q$ divides $2n$ and $q - 1$, so it divides $\gcd(2n, q - 1) = 2$. Then $(p - 1)^n \equiv p - 1$, so $p \equiv 0 \pmod q$ and $q = p$. So $p \mid n$, and $n = p$ as $n \leq 2p$ is odd. By @thm:oly-lte, $v_p((p - 1)^p + 1) = 2$, so $p - 1 \leq 2$. The answer is $(1, p)$, $(2, 2)$ and $(3, 3)$.
:::

::: example ex:oly-imo2000 (IMO 2000, Problem 5)
Is there an $N$ with exactly 2000 distinct prime factors and $N \mid 2^N + 1$ [@imo2000]?

Yes. By @thm:oly-lte, $v_3(2^{3^k} + 1) = 1 + k$, so $n = 9$ has $n \mid 2^n + 1$. Let $n \geq 9$ be odd with $n \mid 2^n + 1$. By @thm:oly-zsigmondy, $2^{2n} - 1$ has a primitive prime divisor $p$. It does not divide $2^n - 1$, so $p \mid 2^n + 1$, and $p \equiv 1 \pmod{2n}$, so $p \nmid n$. Both $n$ and $p$ divide $2^n + 1$, which divides $2^{np} + 1$. So $np$ has one more prime factor and $np \mid 2^{np} + 1$. Start from $9$ and repeat 1999 times. The first step gives $p = 19$ and $171 \mid 2^{171} + 1$.
:::

::: example ex:oly-imo2003 (IMO 2003, Problem 6)
Show that for each prime $p$ there is a prime $q$ such that $q \nmid n^p - p$ for every integer $n$ [@imo2003].

The number $S = 1 + p + \dots + p^{p-1} = (p^p - 1)/(p - 1)$ is $1 + p \pmod{p^2}$. So some prime factor $q$ of $S$ has $q \not\equiv 1 \pmod{p^2}$. Suppose $n^p \equiv p \pmod q$. Then $n^{p^2} \equiv p^p \equiv 1 \pmod q$, and $n^{q-1} \equiv 1$ by Fermat's theorem. The order of $n$ divides $\gcd(p^2, q - 1)$, which divides $p$. So $p \equiv n^p \equiv 1 \pmod q$, and then $S \equiv p \equiv 1 \pmod q$, a contradiction.
:::

::: example ex:oly-imo2005 (IMO 2005, Problem 4)
Find all positive integers coprime to every term of $a_n = 2^n + 3^n + 6^n - 1$, $n \geq 1$ [@imo2005].

Only 1. The term $a_2 = 48$ is divisible by 2 and 3. For a prime $p \geq 5$, Fermat's theorem gives
$$
6 a_{p-2} = 3 \cdot 2^{p-1} + 2 \cdot 3^{p-1} + 6^{p-1} - 6 \equiv 3 + 2 + 1 - 6 = 0 \pmod p ,
$$
so $p \mid a_{p-2}$. Every prime divides some term.
:::

::: example ex:oly-imo2006 (IMO 2006, Problem 4)
Find all integer pairs $(x, y)$ with $1 + 2^x + 2^{2x+1} = y^2$ [@imo2006].

For $x < 0$ the left side is not a square integer, and $x = 0$ gives $y = \pm 2$. The cases $x = 1, 2$ give 11 and 37. Let $x \geq 3$ and $y > 0$. Then $(y - 1)(y + 1) = 2^x(1 + 2^{x+1})$, and one of the even factors is $2 \pmod 4$. So $y = 2^{x-1} m + \epsilon$ with $m$ odd and $\epsilon = \pm 1$. Put this in and divide by $2^x$:
$$
1 - \epsilon m = 2^{x-2} (m^2 - 8) .
$$
For $\epsilon = 1$ the two sides have opposite signs. For $\epsilon = -1$, $1 + m \geq 2(m^2 - 8)$ forces $m = 3$, then $x = 4$ and $y = 23$. The answer is $(0, \pm 2)$ and $(4, \pm 23)$.
:::
