---
title: Answers and solutions
---

## Check yourself

::: answer chk:oly-orders
1. The powers of 3 modulo 7 are $3, 2, 6, 4, 5, 1$, so the order is 6, and $7 \mid 3^n - 1$ exactly when $6 \mid n$.
2. $2^7 - 1 = 127$ is prime, and $127 = 18 \cdot 7 + 1$. In general a prime $p \mid 2^7 - 1$ has $2$ of order 7, so $7 \mid p - 1$.
3. If $p \mid 3^{16} + 1$, then $3^{16} \equiv -1$ and $3^{32} \equiv 1$, so 3 has order 32 and $32 \mid p - 1$. Indeed $3^{16} + 1 = 2 \cdot 21523361$ with $21523361 \equiv 1 \pmod{32}$.
:::

::: answer chk:oly-lte
1. $v_7(8^{49} - 1) = v_7(7) + v_7(49) = 3$ and $v_5(6^{100} - 1) = v_5(5) + v_5(100) = 3$.
2. $v_2(5^{12} - 1) = 2 + 1 + 2 - 1 = 4$, and $244140624 = 16 \cdot 15258789$ with the second factor odd.
3. $6^3 - 3^3 = 189 = 3^3 \cdot 7$, so $v_3 = 3$, but the formula would give $v_3(3) + v_3(3) = 2$. The proof needs $p \nmid b$ for the terms $a^{n-1-i} b^i \equiv b^{n-1}$ to be units.
:::

::: answer chk:oly-vieta
1. $27^2 + 240^2 = 58329 = 9 \cdot 6481$ and $27 \cdot 240 + 1 = 6481$, so $k = 9$. The jumps give $(240, 27) \to (3, 27) \to (0, 3)$.
2. $(5, 433, 6466)$ and $(29, 433, 37666)$, since $3 \cdot 5 \cdot 433 - 29 = 6466$ and $3 \cdot 29 \cdot 433 - 5 = 37666$.
3. A jump replaces $z$ by $z' = 3xy - z$, and $\gcd(x, z') = \gcd(x, z)$, $\gcd(y, z') = \gcd(y, z)$. So the three pairwise gcds do not change along the tree. They are 1 at $(1, 1, 1)$, and by @thm:oly-markov-tree every triple is in the tree.
:::

::: answer chk:oly-zsigmondy
1. $2^{10} - 1 = 3 \cdot 11 \cdot 31$, where 3 divides $2^2 - 1$ and 31 divides $2^5 - 1$. Only 11 is primitive. $3^4 - 1 = 2^4 \cdot 5$, and 5 is primitive.
2. If $a$ is odd, then $2 \mid a - 1$. If $a$ is even, then $a^n - 1$ is odd.
3. $5^2 - 3^2 = 16$, and $2 \mid 5 - 3$. Here $a + b = 8$ is a power of 2.
:::

::: answer chk:oly-moduli
1. Modulo 7 the left side is in $\{0, \pm 1, \pm 2\}$, never 3.
2. Squares modulo 8 are 0, 1, 4, and no three of them add up to 7 modulo 8.
3. If $y = 0$, then $x = 1$. If $y \geq 1$, then $2^x \equiv 1 \pmod 3$, so $x = 2t$ and $(2^t - 1)(2^t + 1) = 3^y$. Two powers of 3 that differ by 2 are 1 and 3, so $t = 1$. The answer is $(1, 0)$ and $(2, 1)$.
:::

## Exercises

::: solution exr:oly-valuations
$v_3(10^{27} - 1) = v_3(9) + v_3(27) = 5$. Since $2^{42} - 1 = 8^{14} - 1$, $v_7 = v_7(7) + v_7(14) = 2$. Finally $v_2(5^{1024} - 1) = v_2(4) + v_2(6) + v_2(1024) - 1 = 2 + 1 + 10 - 1 = 12$.
:::

::: solution exr:oly-power-residues
The cubes modulo 13 are $0, \pm 1, \pm 5$, and the fourth powers modulo 5 are 0 and 1. So $x^4 + y^4 \in \{0, 1, 2\} \pmod 5$, never 3.
:::

::: solution exr:oly-order-13
The order of 3 modulo 13 is 3, which is odd. If $3^n \equiv -1$, then $3^{2n} \equiv 1$, so $3 \mid 2n$, $3 \mid n$, and $3^n \equiv 1 \neq -1$. The order of 2 is 12 and $2^6 = 64 \equiv -1$, so $13 \mid 2^n + 1$ exactly when $n \equiv 6 \pmod{12}$.
:::

::: solution exr:oly-markov-descend
$(13, 34, 1325) \to (1, 13, 34) \to (1, 5, 13) \to (1, 2, 5) \to (1, 1, 2) \to (1, 1, 1)$, since $3 \cdot 13 \cdot 34 - 1325 = 1$, $3 \cdot 1 \cdot 13 - 34 = 5$, and so on.
:::

::: solution exr:oly-2n-3n
For odd $n$, $v_2(3^n - 1) = 1$, so only $n = 1$ works. For even $n$, $v_2(3^n - 1) = 1 + 2 + v_2(n) - 1 = 2 + v_2(n)$. We need $2 + v_2(n) \geq n$, which holds for $n = 2$ and $n = 4$ and fails for $n \geq 6$, since $v_2(n) \leq \log_2 n$. The answer is $n = 1, 2, 4$.
:::

::: solution exr:oly-n2n1
Let $p \mid n^2 + n + 1$. Then $p \mid n^3 - 1$. If $p \mid n - 1$, then $n^2 + n + 1 \equiv 3$, so $p = 3$. Otherwise $n$ has order 3 modulo $p$, and $3 \mid p - 1$. Given primes $p_1, \dots, p_k \equiv 1 \pmod 3$, let $n = 3 p_1 \cdots p_k$. Then $n^2 + n + 1 \equiv 1 \pmod 3$ is coprime to 3 and to each $p_i$, so its prime factors are new primes $\equiv 1 \pmod 3$.
:::

::: solution exr:oly-n-divides-2n-plus-2
$2^6 + 2 = 66 = 6 \cdot 11$. For 66, $2^{66} + 2$ is $0$ modulo 2, $1 + 2 \equiv 0$ modulo 3, and $2^{66} = 2^{60} \cdot 2^6 \equiv 64 \equiv -2$ modulo 11. Now let $n > 1$ be odd with $n \mid 2^n + 2$, so $2^{n-1} \equiv -1 \pmod n$. Let $s = v_2(n - 1) \geq 1$. For a prime $p \mid n$, the order $d$ of 2 modulo $p$ divides $2(n - 1)$ but not $n - 1$, so $v_2(d) = s + 1$. As $d \mid p - 1$, $p \equiv 1 \pmod{2^{s+1}}$. Then the product $n$ of such primes is $\equiv 1 \pmod{2^{s+1}}$, against $v_2(n - 1) = s$.
:::

::: solution exr:oly-2n-plus-1
$n = 1$ gives $k = 1$. Let $n \geq 2$. If $2n \neq 6$, then $2^{2n} - 1$ has a primitive prime divisor $p$. It does not divide $2^n - 1$, so $p \mid 2^n + 1$, and $p \equiv 1 \pmod{2n}$, so $p \neq 3$. That is impossible. For $n = 3$, $2^3 + 1 = 9 = 3^2$. The answer is $(1, 1)$ and $(3, 2)$.
:::

::: solution exr:oly-fifth-powers
The exponents are 2 and 5, so try $p = 11$, with $10 = 2 \cdot 5$. Fifth powers modulo 11 are $0, \pm 1$, so $x^5 - 4 \in \{6, 7, 8\}$. The squares modulo 11 are $0, 1, 3, 4, 5, 9$, and none of 6, 7, 8 is among them.
:::

::: solution exr:oly-vieta-fib
For fixed $y$, $x$ is a root of $t^2 - 3yt + y^2 + 1 = 0$. The other root is $x' = 3y - x = (y^2 + 1)/x$, a positive integer. If $x > y \geq 2$, then $x' < y$, since $x' = (y^2 + 1)/x \leq (y^2 + 1)/(y + 1) < y$. So every solution descends to one with $y = 1$, and then $x \in \{1, 2\}$. The jumps up from $(1, 1)$ give $(2, 1), (5, 2), (13, 5), (34, 13), \dots$, the pairs $(F_{2j+1}, F_{2j-1})$. The discriminant $9y^2 - 4(y^2 + 1) = 5y^2 - 4$ is a square because the roots are integers.
:::

::: solution exr:oly-vieta-k4
The pairs are $(2, 0), (8, 2), (30, 8), (112, 30), (418, 112), (1560, 418)$. A jump sends $(x, y)$ with $x > y > 0$ to $(y, 4y - x)$, and the proof of @prop:oly-imo1988 shows that $4y - x < y$, so every pair descends to one with entry 0, which must be $(2, 0)$. The next pair after $(x, y)$ is $(4x - y, x)$.
:::

::: solution exr:oly-markov-primes
The pairwise gcds are 1 by the answer to @chk:oly-vieta. Let $p$ be an odd prime factor of $z$. Then $x^2 + y^2 \equiv 0 \pmod p$ and $p \nmid x$, so $(y x^{-1})^2 \equiv -1 \pmod p$. Thus $-1$ is a square modulo $p$, and $p \equiv 1 \pmod 4$.
:::

::: solution exr:oly-lte-two
Let $n = 2^s m$ with $s \geq 1$ and $m$ odd. Then
$$
a^n - b^n = (a^m - b^m)(a^m + b^m)(a^{2m} + b^{2m}) \cdots (a^{2^{s-1} m} + b^{2^{s-1} m}) .
$$
By the odd case, $v_2(a^m - b^m) = v_2(a - b)$. Since $a^m + b^m = (a + b)(a^{m-1} - \dots + b^{m-1})$ with $m$ odd terms in the second factor, $v_2(a^m + b^m) = v_2(a + b)$. Each of the last $s - 1$ factors is a sum of two odd squares, hence $2 \pmod 4$, and adds 1. The total is $v_2(a - b) + v_2(a + b) + s - 1$.
:::

::: solution exr:oly-imo1990
By @sec:oly-orders, $n$ is odd with least prime factor 3. By @thm:oly-lte, $v_3(2^n + 1) = 1 + v_3(n)$, and this must be at least $2 v_3(n)$, so $v_3(n) = 1$. Write $n = 3m$ with $3 \nmid m$, and suppose $m > 1$ with least prime factor $q \geq 5$. The order of 2 modulo $q$ divides $2n$ and $q - 1$. The prime factors of $\gcd(2n, q - 1)$ are 2 and 3, each to the first power, so the order divides 6, and $q \mid 2^6 - 1 = 63$. So $q = 7$, but $2^n \not\equiv -1 \pmod 7$ by @ex:oly-imo1964. Hence $n = 3$, and $9 \mid 2^3 + 1$.
:::

::: solution exr:oly-imo2007
Let $M = 4ab - 1$. Since $4ab \equiv 1$, $4b(4a^2 - 1) = 4a \cdot 4ab - 4b \equiv 4(a - b) \pmod M$. As $\gcd(M, 4b) = 1$, $M \mid (4a^2 - 1)^2$ gives $M \mid 16(a - b)^2$, so $M \mid (a - b)^2$. Suppose $(a - b)^2 = k(4ab - 1)$ with $k \geq 1$, and choose such a pair with $a > b$ and $a + b$ least. Then $a$ is a root of $t^2 - (2b + 4kb)t + b^2 + k = 0$. The other root $a' = (b^2 + k)/a$ is a positive integer. Since $k < (a - b)^2 \leq a^2 - b^2$, we get $a' < a$. Also $a' \neq b$, since $k > 0$. So $\{a', b\}$ is a smaller pair, a contradiction. Hence $k = 0$ and $a = b$.
:::

::: solution exr:oly-pq
The answer is $(2, 2)$, $(2, 3)$ and $(3, 2)$. If $p = 2$ and $q$ is odd, then $2^q \equiv 2 \pmod q$, so $q \mid 4 + 2 = 6$ and $q = 3$. If $p = q$ is odd, then $p^2 \mid 2^{p+1}$ is impossible. Let $p \neq q$ be odd. Modulo $q$, $2^p + 2 \equiv 0$, so $2^{p-1} \equiv -1$. As in @exr:oly-n-divides-2n-plus-2, the order of 2 modulo $q$ shows $v_2(q - 1) > v_2(p - 1)$. In the same way $v_2(p - 1) > v_2(q - 1)$, a contradiction.
:::

::: solution exr:oly-zsigmondy-source
Write $2^d - 1 = 2^d (1 - 2^{-d})$. Since $\sum_{d \mid n} \mu(n/d)\, d = \varphi(n)$,
$$
\Phi_n(2) = 2^{\varphi(n)} \prod_{d \mid n} (1 - 2^{-d})^{\mu(n/d)} .
$$
The factors with $\mu(n/d) = -1$ are more than 1. The others are at least $\prod_{d \geq 1} (1 - 2^{-d}) > 0.28$ together. So $\Phi_n(2) > 0.28 \cdot 2^{\varphi(n)}$. If $2^n - 1$ has no primitive prime divisor, then $\Phi_n(2) \mid P$ by @prop:oly-zsigmondy-weak, so $2^{\varphi(n)} < 3.6 P$. With $\varphi(n) \geq P - 1$ this gives $P \leq 5$, then $\varphi(n) \leq 4$, so $n \in \{3, 4, 5, 6, 8, 10, 12\}$. The values $\Phi_n(2)$ are $7, 5, 31, 3, 17, 11, 13$, and only $\Phi_6(2) = 3$ divides $P$. Zsigmondy's paper treats all $b$ [@zsigmondy1892].
:::

::: solution exr:oly-markov-source
For $p/q$ near $\sqrt 2$, $p^2 - 2q^2$ is a nonzero integer, so
$$
\left| \sqrt 2 - \frac pq \right| = \frac{|p^2 - 2q^2|}{q^2 (\sqrt 2 + p/q)} \geq \frac{1}{q^2 (\sqrt 2 + p/q)} .
$$
When $q$ is large and the fraction is close, $\sqrt 2 + p/q$ is less than $\sqrt 8 + \epsilon$. The constants are $\sqrt{9 - 4/m^2}$, which grow with $m$ and tend to 3.
:::

::: solution exr:oly-booker-source
$x^3 + y^3 = (x + y)(x^2 - xy + y^2) = 33 - z^3$, so $d = x + y$ divides $33 - z^3$. Since $x^2 - xy + y^2 = d^2 - 3xy$, we get $xy = (d^2 - (33 - z^3)/d)/3$. Then $x$ and $y$ are the roots of $t^2 - dt + xy = 0$. The search tries each $z$ and each divisor $d$, and tests if the discriminant is a square.
:::

::: solution exr:oly-compute-primitive
There is exactly one for 34 values of $n \leq 60$: $n = 2, 3, 4, 5, 7, 8, 9, 10, 12$ to $22$ except $11$, and $24, 26, 27, 30, 31, 32, 33, 34, 38, 40, 42, 46, 49, 54, 56$. There is none for $n = 6$. For odd $n$, $2 \equiv (2^{(n+1)/2})^2$ is a square modulo $p$, so the order $n$ divides $(p - 1)/2$, and $p \equiv 1 \pmod{2n}$. For example $2^{49} - 1$ has the single primitive prime $4432676798593 = 1 + 98 \cdot 45231395904$.
:::
