---
title: Exercises
---

::: exercise exr:zn-inverses {level=1}
Find the inverse, or show that there is none: $7$ modulo 31, $11$ modulo 26, $9$ modulo 40, and $12$ modulo 30.
:::

::: exercise exr:zn-solve-linear {level=1}
1. Solve $5x \equiv 3 \pmod{17}$, $12x \equiv 18 \pmod{30}$ and $14x \equiv 9 \pmod{21}$.
2. Show that $ab \equiv ac \pmod n$ holds if and only if $b \equiv c \pmod{n/\gcd(a, n)}$.
:::

::: exercise exr:zn-small-tables {level=1}
Write the multiplication tables of $\mathbb{Z}/5\mathbb{Z}$ and $\mathbb{Z}/6\mathbb{Z}$. Mark the units and the zero divisors, and give the inverse of each unit.
:::

::: exercise exr:zn-residue-systems {level=1}
Which of these sets are complete residue systems modulo 7? Give a reason for each.

1. $\{0, 8, 16, 24, 32, 40, 48\}$.
2. $\{1^2, 2^2, 3^2, 4^2, 5^2, 6^2, 7^2\}$.
3. $\{-3, -2, -1, 0, 1, 2, 3\}$.
:::

::: exercise exr:zn-crt-noncoprime {level=2}
Solve each system, or show that it has no solution.

1. $x \equiv 5 \pmod{12}$, $x \equiv 11 \pmod{18}$.
2. $x \equiv 3 \pmod{10}$, $x \equiv 8 \pmod{15}$.
3. $x \equiv 1 \pmod 6$, $x \equiv 2 \pmod 4$.
:::

::: exercise exr:zn-square-roots-of-one {level=2}
Let $N(n)$ be the number of roots of $x^2 \equiv 1 \pmod n$.

1. Show that $N(p^k) = 2$ for an odd prime $p$ and $k \geq 1$.
2. Show that $N(2) = 1$, $N(4) = 2$ and $N(2^k) = 4$ for $k \geq 3$.
3. Give a formula for $N(n)$, and check it against @fig:zn-root-counts.
:::

::: exercise exr:zn-wilson-13 {level=2}
Without a computer, find $10! \bmod 11$, $12! \bmod 13$ and $11! \bmod 13$. Use the pairs of @fig:zn-wilson-pairs for the last two.
:::

::: exercise exr:zn-half-factorial {level=2}
Let $p$ be an odd prime and $h = (p - 1)/2$. Pair $k$ with $p - k$ in $(p - 1)!$ to show $(h!)^2 \equiv (-1)^{(p+1)/2} \pmod p$. Deduce that $x^2 \equiv -1 \pmod p$ has a root when $p \equiv 1 \pmod 4$, and find one for $p = 13$.
:::

::: exercise exr:zn-many-roots {level=2}
1. Show that $x^2 \equiv x \pmod 6$ has four roots, although the degree is 2.
2. Find a polynomial of degree 2 that has a root at every class modulo 4. Why does this not contradict @thm:zn-lagrange?
:::

::: exercise exr:zn-idempotents {level=2}
A class $e$ is idempotent if $e^2 = e$. Find all idempotents modulo 10, 12 and 30. Show with @prop:zn-root-count that there are $2^r$ of them when $n$ has $r$ different prime factors.
:::

::: exercise exr:zn-power-chain {level=2}
1. Count the squarings and multiplications of @alg:zn-power-mod for $e = 23$ and $e = 1000$.
2. Compute $x^{23}$ with six products by a chain of exponents.
3. Compute $3^{2002} \bmod 100$ by hand, first with Euler's theorem and then by repeated squaring.
:::

::: exercise exr:zn-hensel-singular {level=3}
Find all roots of $x^3 \equiv 1$ modulo 3, 9 and 27. Explain with the derivative why the root modulo 3 does not lift to exactly one root modulo 9, as @thm:zn-hensel would give for a simple root.
:::

::: exercise exr:zn-wolstenholme {level=3}
Let $p \geq 5$ be a prime. Show that the numerator of
$$ 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{p - 1} $$
is divisible by $p^2$. This is Wolstenholme's theorem.
:::

::: exercise exr:zn-product-of-units {level=3}
Let $n \geq 3$. Show that the product of all units modulo $n$ is congruent to the product of the roots of $x^2 \equiv 1 \pmod n$. Compute both for $n = 15$ and $n = 18$.
:::

::: exercise exr:zn-gauss-product {level=4 source=gauss1801}
Gauss proved in the *Disquisitiones* that the product of all units modulo $n \geq 3$ is $-1$ if $n$ is 4, $p^k$ or $2p^k$ for an odd prime $p$, and $+1$ otherwise. Prove this with @exr:zn-product-of-units and @exr:zn-square-roots-of-one.
:::

::: exercise exr:zn-wilson-history {level=4 source=weil1984}
Edward Waring published Wilson's theorem in 1770 without a proof, and Lagrange proved it in 1771. Lagrange's proof compared the coefficients of $(x + 1)(x + 2) \cdots (x + p - 1)$ with those of $x^{p-1} - 1$. Show that the elementary symmetric sums $e_j$ of $1, 2, \dots, p - 1$ satisfy $e_j \equiv 0 \pmod p$ for $1 \leq j \leq p - 2$, and deduce Wilson's theorem from $e_{p-1} = (p - 1)!$.
:::

::: exercise exr:zn-roots-compute {level=2 compute=true}
Write a program that counts the roots of $x^2 \equiv a \pmod n$ for all $n \leq 200$ and all $a$. Use @prop:zn-root-count to compute each count from the counts modulo prime powers, and compare with a direct count. For which $n$ has $x^2 \equiv 1$ the most roots? Which pair $(n, a)$ gives the most roots?
:::
