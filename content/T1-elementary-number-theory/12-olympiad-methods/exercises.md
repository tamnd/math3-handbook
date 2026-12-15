---
title: Exercises
---

::: exercise exr:oly-valuations {level=1}
Use @thm:oly-lte and @thm:oly-lte-two to find $v_3(10^{27} - 1)$, $v_7(2^{42} - 1)$ and $v_2(5^{1024} - 1)$.
:::

::: exercise exr:oly-power-residues {level=1}
List the cubes modulo 13 and the fourth powers modulo 5. Which modulus from this list shows that $x^4 + y^4 = 5z + 3$ has no integer solutions?
:::

::: exercise exr:oly-order-13 {level=1}
Show that $13 \nmid 3^n + 1$ for every $n \geq 1$. Find all $n$ with $13 \mid 2^n + 1$.
:::

::: exercise exr:oly-markov-descend {level=1}
Start from the Markov triple $(13, 34, 1325)$ and replace the largest entry by its Vieta jump until you reach $(1, 1, 1)$. List the triples on the way.
:::

::: exercise exr:oly-2n-3n {level=2}
Find all $n \geq 1$ with $2^n \mid 3^n - 1$.
:::

::: exercise exr:oly-n2n1 {level=2}
Show that every prime factor of $n^2 + n + 1$ is 3 or is $\equiv 1 \pmod 3$. Deduce that there are infinitely many primes $\equiv 1 \pmod 3$.
:::

::: exercise exr:oly-n-divides-2n-plus-2 {level=2}
Check that $n = 6$ and $n = 66$ satisfy $n \mid 2^n + 2$. Then show that no odd $n > 1$ does. For the second part, let $s = v_2(n - 1)$ and compare $v_2$ of the order of 2 modulo each prime factor of $n$ with $s$.
:::

::: exercise exr:oly-2n-plus-1 {level=2}
Use @thm:oly-zsigmondy to find all $n, k \geq 1$ with $2^n + 1 = 3^k$.
:::

::: exercise exr:oly-fifth-powers {level=2}
Show that $y^2 = x^5 - 4$ has no integer solutions. Choose the modulus with the rule of @sec:oly-moduli.
:::

::: exercise exr:oly-vieta-fib {level=2}
Find all positive integers $x, y$ with $x^2 + y^2 + 1 = 3xy$. Show that they are consecutive terms of $F_1, F_3, F_5, \dots$, and that $5y^2 - 4$ is then a square.
:::

::: exercise exr:oly-vieta-k4 {level=2}
List the pairs $x \geq y \geq 0$ with $x^2 + y^2 = 4(xy + 1)$ and $x \leq 2000$. Show that they form one chain, and give the next pair after $(x, y)$.
:::

::: exercise exr:oly-markov-primes {level=2}
Let $(x, y, z)$ be a Markov triple. Show that the entries are pairwise coprime, and that every odd prime factor of $z$ is $\equiv 1 \pmod 4$.
:::

::: exercise exr:oly-lte-two {level=3}
Prove the even case of @thm:oly-lte-two. Write $n = 2^s m$ with $m$ odd, and factor $a^n - b^n$ as $a^m - b^m$ times $s$ factors $a^{2^j m} + b^{2^j m}$.
:::

::: exercise exr:oly-imo1990 {level=3}
Finish IMO 1990 Problem 3 [@imo1990]: find all $n > 1$ with $n^2 \mid 2^n + 1$. Use @sec:oly-orders for $p = 3$, then @thm:oly-lte for $v_3(n)$, then the order argument again for the least prime factor of $n/3^k$.
:::

::: exercise exr:oly-imo2007 {level=3}
Let $a$ and $b$ be positive integers with $4ab - 1 \mid (4a^2 - 1)^2$. Show that $a = b$ [@imo2007]. Show first that $4ab - 1 \mid (a - b)^2$, then apply Vieta jumping.
:::

::: exercise exr:oly-pq {level=3}
Find all primes $p, q$ with $pq \mid 2^p + 2^q$.
:::

::: exercise exr:oly-zsigmondy-source {level=4 source=zsigmondy1892}
Prove @thm:oly-zsigmondy for $b = 1$ and $a = 2$. By @prop:oly-zsigmondy-weak, it is enough to show that $\Phi_n(2) > P$ for $n \geq 7$, where $P$ is the largest prime factor of $n$. Use $\Phi_n(2) = \prod_{d \mid n} (2^d - 1)^{\mu(n/d)}$.
:::

::: exercise exr:oly-markov-source {level=4 source=markov1880}
Markov proved that the constants in Hurwitz's theorem (@prop:cfr-hurwitz) that come after $\sqrt 5$ are $\sqrt{9m^2 - 4}/m$ for the Markov numbers $m$ [@aigner2013]. For $m = 2$, show that every fraction $p/q$ has $|\sqrt 2 - p/q| > 1/((\sqrt 8 + \epsilon) q^2)$ when $q$ is large, for each $\epsilon > 0$. Show that these constants increase to 3.
:::

::: exercise exr:oly-booker-source {level=4 source=booker2019}
Booker found $33$ as a sum of three cubes $x^3 + y^3 + z^3$ with a search over $z$ and over the divisors $d$ of $33 - z^3$. Explain why $d = x + y$ divides $33 - z^3$, and how $x$ and $y$ follow from $d$ and $z$ by a quadratic equation.
:::

::: exercise exr:oly-compute-primitive {level=2 compute=true}
Use the Go function of @alg:oly-zsigmondy to list the primitive prime divisors of $2^n - 1$ for $n \leq 60$. For which $n$ is there exactly one? Check that each one is $\equiv 1 \pmod n$, and that it is $\equiv 1 \pmod{2n}$ when $n$ is odd.
:::
