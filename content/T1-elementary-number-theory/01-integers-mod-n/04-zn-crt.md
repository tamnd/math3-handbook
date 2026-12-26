---
title: The Chinese remainder theorem as a map
---

F1 proved that a system $x \equiv a \pmod m$, $x \equiv b \pmod n$ with $\gcd(m, n) = 1$ has exactly one solution modulo $mn$ (@thm:chinese-remainder). Here we read the theorem as a map between two sets of classes, and we see that the map keeps sums, products and units. This turns every question modulo $n$ into questions modulo the prime powers of $n$.

## The map

Let $m, n \geq 2$. Send a class $x$ modulo $mn$ to the pair of its classes modulo $m$ and modulo $n$:
$$ \rho(x) = (x \bmod m, \; x \bmod n) . $$
The map is well defined: if $x \equiv x' \pmod{mn}$, then $x \equiv x'$ modulo $m$ and modulo $n$. We add and multiply pairs one entry at a time, so that $\mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$ is a ring too.

::: theorem thm:zn-crt-map (The Chinese remainder map)
Let $m, n \geq 2$ with $\gcd(m, n) = 1$. The map $\rho$ from $\mathbb{Z}/mn\mathbb{Z}$ to $\mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$ is a bijection, and $\rho(x + y) = \rho(x) + \rho(y)$, $\rho(xy) = \rho(x) \rho(y)$ and $\rho(1) = (1, 1)$. A class $x$ is a unit modulo $mn$ if and only if both entries of $\rho(x)$ are units.
:::

::: proof
The map is onto, since each pair $(a, b)$ is $\rho(x)$ for a solution $x$ of the system of @thm:chinese-remainder. Both sets have $mn$ elements, so an onto map is a bijection. The rules for sums and products hold because reduction modulo $m$ and modulo $n$ keeps sums and products (@prop:pc-congruence-arithmetic).

For the units, let $x y \equiv 1 \pmod{mn}$. Then $\rho(x) \rho(y) = \rho(1) = (1, 1)$, so both entries of $\rho(x)$ are units. Conversely, let $\rho(x) = (a, b)$ with units $a$ and $b$. Take $y$ with $\rho(y) = (a^{-1}, b^{-1})$, which exists since $\rho$ is onto. Then $\rho(xy) = (1, 1) = \rho(1)$, and $xy = 1$ because $\rho$ is one to one.
:::

::: lean thm:zn-crt-map
:::

@fig:zn-crt-units draws the map for $15 = 3 \cdot 5$. The classes modulo 15 sit in a 3 by 5 grid, the row given by the class modulo 3 and the column by the class modulo 5. The units fill the rows of the units modulo 3 and the columns of the units modulo 5, so there are $2 \cdot 4 = 8$ of them.

::: figure fig:zn-crt-units {fig=t1-zn-crt-units width=0.55}
The classes modulo 15 placed by their remainders modulo 3 (rows) and modulo 5 (columns). Each cell holds one class, so the map $\rho$ is a bijection. The eight units (blue) are the cells whose row is 1 or 2 and whose column is 1, 2, 3 or 4.
:::

Counting the units on both sides gives again that Euler's function is multiplicative (@prop:pc-phi-multiplicative): $\varphi(mn) = \varphi(m) \varphi(n)$ when $\gcd(m, n) = 1$. With more than two moduli, the same proof gives a bijection from $\mathbb{Z}/n\mathbb{Z}$ onto the product of the $\mathbb{Z}/p^k\mathbb{Z}$ over the prime powers $p^k$ in $n$ (@cor:pc-crt-many).

## Counting solutions

Let $f$ be a polynomial with integer coefficients. Then $f(x) \equiv 0 \pmod{mn}$ exactly when $f(x) \equiv 0$ modulo $m$ and modulo $n$, since $\rho$ keeps sums and products. So the bijection $\rho$ matches the roots of $f$ modulo $mn$ with the pairs of roots modulo $m$ and modulo $n$.

::: proposition prop:zn-root-count (Counting roots with the CRT)
Let $f$ be a polynomial with integer coefficients, and let $N(n)$ be the number of $x$ in $\mathbb{Z}/n\mathbb{Z}$ with $f(x) = 0$. If $\gcd(m, n) = 1$, then $N(mn) = N(m) N(n)$. So for $n = p_1^{k_1} \cdots p_r^{k_r}$,
$$ N(n) = N(p_1^{k_1}) \cdots N(p_r^{k_r}) . $$
:::

For example, $x^2 \equiv 1$ has the two roots $\pm 1$ modulo 3 and modulo 5. So it has four roots modulo 15, namely 1, 4, 11 and 14. @fig:zn-root-counts shows $N(n)$ for this congruence and $n \leq 100$. The next two sections find $N(p^k)$.

## Moduli that are not coprime

If $\gcd(m, n) > 1$, the map $\rho$ is not one to one. From $\mathbb{Z}/12\mathbb{Z}$ to $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ it sends both 0 and 6 to $(0, 0)$. A system may then have no solution, as @pit:pc-crt-coprime warned, but the failure is easy to detect.

::: proposition prop:zn-crt-general (Systems with any moduli)
Let $m, n \geq 1$, $g = \gcd(m, n)$ and $L = \operatorname{lcm}(m, n)$. The system $x \equiv a \pmod m$, $x \equiv b \pmod n$ has a solution if and only if $a \equiv b \pmod g$. Then its solutions form one class modulo $L$.
:::

::: proof
If $x$ is a solution, then $g$ divides $x - a$ and $x - b$, so $g \mid a - b$. Conversely, let $g \mid a - b$. We need $x = a + mt$ with $a + mt \equiv b \pmod n$, that is, $mt \equiv b - a \pmod n$. By @thm:zn-linear-congruence this has a solution $t$, since $g \mid b - a$. If $x$ and $x'$ are two solutions, then $m$ and $n$ divide $x - x'$. A common multiple of $m$ and $n$ has, for each prime, at least the larger of the two exponents (@prop:pc-divisors), so $L$ divides $x - x'$. And each $x'$ with $L \mid x - x'$ is again a solution.
:::

::: example ex:zn-crt-nonprime (Moduli 4 and 6)
For $x \equiv 3 \pmod 4$ and $x \equiv 5 \pmod 6$, $g = 2$ divides $5 - 3$. Write $x = 3 + 4t$; then $4t \equiv 2 \pmod 6$, so $2t \equiv 1 \pmod 3$ and $t \equiv 2$. So $x = 11$, and the solutions are the class of 11 modulo $L = 12$. The system $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$ has no solution: $x$ would be odd and even.
:::

::: check chk:zn-crt
1. Find $\rho(7)$ and $\rho^{-1}(2, 3)$ for $\rho$ from $\mathbb{Z}/15\mathbb{Z}$ to $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$.
2. How many roots has $x^2 \equiv 1 \pmod{105}$?
3. Solve $x \equiv 2 \pmod 9$, $x \equiv 5 \pmod{12}$.
:::
