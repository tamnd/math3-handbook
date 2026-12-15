---
title: Solutions
---

## Check yourself

::: answer chk:zn-residues
1. Yes. The remainders modulo 7 are $1, 3, 5, 0, 2, 4, 6$, each class once.
2. The zero divisors are 3, 5, 6, 9, 10 and 12, the classes that share a factor with 15. From $6b \equiv 0$ we get $5 \mid 2b$, so $5 \mid b$, and $b = 5$ or $b = 10$.
3. Yes for $5r + 2$, by @prop:zn-shift-scale, since $\gcd(5, 12) = 1$. No for $4r + 2$: its values are only 2, 6 and 10 modulo 12.
:::

::: answer chk:zn-units
1. The units modulo 18 are 1, 5, 7, 11, 13 and 17. The pairs are $5 \cdot 11 = 55 \equiv 1$ and $7 \cdot 13 = 91 \equiv 1$. The units 1 and 17 are their own inverses.
2. The chord from 13 ends at 17, and $13 \cdot 17 = 221 = 11 \cdot 20 + 1$.
3. Each unit modulo 24 has $a^2 \equiv 1$; for 11, $121 = 5 \cdot 24 + 1$. So $11^{1001} = (11^2)^{500} \cdot 11 \equiv 11 \pmod{24}$.
:::

::: answer chk:zn-linear
1. $d = \gcd(15, 35) = 5$ divides 25, so there are five solutions. Divide by 5: $3x \equiv 5 \pmod 7$, and $3^{-1} \equiv 5$, so $x \equiv 25 \equiv 4 \pmod 7$. The solutions are 4, 11, 18, 25 and 32.
2. Exactly when $\gcd(8, 12) = 4$ divides $b$, so for $b \equiv 0$, 4 or 8 modulo 12.
3. Adding gives $2x \equiv 4$, so $x \equiv 2$, and then $y \equiv 1$.
:::

::: answer chk:zn-crt
1. $\rho(7) = (1, 2)$. For $(2, 3)$ we need $x \equiv 2 \pmod 3$ and $x \equiv 3 \pmod 5$, so $x = 8$, as in the row 2 and column 3 of @fig:zn-crt-units.
2. Since $105 = 3 \cdot 5 \cdot 7$ and there are two roots modulo each prime, there are $2^3 = 8$ roots.
3. $g = \gcd(9, 12) = 3$ divides $5 - 2$. Put $x = 2 + 9t$; then $9t \equiv 3 \pmod{12}$, so $3t \equiv 1 \pmod 4$ and $t \equiv 3$. So $x \equiv 29 \pmod{36}$.
:::

::: answer chk:zn-lagrange
1. Modulo 7, $x(x + 1) \equiv 0$ has the two roots 0 and 6. Modulo 6, $x(x + 1)$ is always even, and it is a multiple of 3 when $x \equiv 0$ or $2 \pmod 3$. So there are four roots: 0, 2, 3 and 5.
2. $16! \equiv -1 \equiv 16 \pmod{17}$ by Wilson's theorem. Since $16 \equiv -1$, $15! \equiv (-1)/(-1) = 1$.
3. $x^3 - x = (x - 1) x (x + 1)$ is a product of three consecutive integers, so a multiple of 2 and of 3. Lagrange's theorem needs a prime modulus, and 6 is not prime.
:::

::: answer chk:zn-hensel
1. $f(2) = 5$, so $c = 1$, and $f'(2) = 4 \equiv -1$. So $t \equiv 1$, and the root is 7: $7^2 + 1 = 50$.
2. Modulo 4 the roots are $\pm 1$, and modulo 9 also $\pm 1$. The four pairs give 1, 17, 19 and 35 modulo 36.
3. The derivative $2x$ is 0 at $x = 0$, so the root is not simple. In fact $x^2 \equiv 0 \pmod{p^2}$ has the $p$ roots $0, p, \dots, (p - 1)p$.
:::

::: answer chk:zn-computing
1. $1000 = (1111101000)_2$ has 10 digits, 6 of them 1, so 9 squarings and 5 multiplications.
2. The remainders are $26, 11, 4, 3, 1, 0$ and the coefficients $0, 1, -2, 5, -7, 26$. So $11^{-1} \equiv -7 \equiv 19 \pmod{26}$; check: $11 \cdot 19 = 209 = 8 \cdot 26 + 1$.
3. Start with $x = 1$, $M = 4$. Then $v \equiv (2 - 1) \cdot 4^{-1} \equiv 4 \pmod 5$, so $x = 17$, $M = 20$. Then $v \equiv (3 - 17) \cdot 20^{-1} \equiv 4 \cdot 5 \equiv 2 \pmod 9$, so $x = 17 + 40 = 57$, modulo 180.
:::

## Exercises

::: solution exr:zn-inverses
$7^{-1} \equiv 9 \pmod{31}$, since $63 = 2 \cdot 31 + 1$. $11^{-1} \equiv 19 \pmod{26}$, as in @chk:zn-computing. $9^{-1} \equiv 9 \pmod{40}$, since $81 = 2 \cdot 40 + 1$. And 12 has no inverse modulo 30, since $\gcd(12, 30) = 6$.
:::

::: solution exr:zn-solve-linear
1. $5^{-1} \equiv 7 \pmod{17}$, so $x \equiv 21 \equiv 4$. For $12x \equiv 18 \pmod{30}$, $d = 6$ and $2x \equiv 3 \pmod 5$, so $x \equiv 4 \pmod 5$: the solutions are 4, 9, 14, 19, 24 and 29 (@pit:zn-divide-modulus). For $14x \equiv 9 \pmod{21}$, $d = 7$ does not divide 9, so there is no solution.
2. Let $d = \gcd(a, n)$. Then $n \mid a(b - c)$ if and only if $\frac{n}{d} \mid \frac{a}{d}(b - c)$. Since $\gcd(a/d, n/d) = 1$, this holds if and only if $\frac{n}{d} \mid b - c$ (@lem:div-coprime-divides).
:::

::: solution exr:zn-small-tables
Leave out the row and column of 0, which hold only 0. Modulo 5 the rows of 1, 2, 3, 4 read $1, 2, 3, 4$; $2, 4, 1, 3$; $3, 1, 4, 2$; $4, 3, 2, 1$. All four classes are units, with $2 \cdot 3 = 1$ and $1$ and $4$ their own inverses. Modulo 6 the rows of 1 to 5 read $1, 2, 3, 4, 5$; $2, 4, 0, 2, 4$; $3, 0, 3, 0, 3$; $4, 2, 0, 4, 2$; $5, 4, 3, 2, 1$. The units are 1 and 5, each its own inverse, and 2, 3 and 4 are zero divisors.
:::

::: solution exr:zn-residue-systems
1. Yes: $8k \equiv k \pmod 7$, so the remainders are $0, 1, \dots, 6$.
2. No: the remainders are $1, 4, 2, 2, 4, 1, 0$, and 3, 5 and 6 are missed.
3. Yes: seven numbers whose differences are at most 6 in absolute value, so no two are congruent.
:::

::: solution exr:zn-crt-noncoprime
1. $\gcd(12, 18) = 6$ divides $11 - 5$. Put $x = 5 + 12t$; then $12t \equiv 6 \pmod{18}$, so $2t \equiv 1 \pmod 3$ and $t \equiv 2$. So $x \equiv 29 \pmod{36}$.
2. $\gcd(10, 15) = 5$ divides $8 - 3$. Put $x = 3 + 10t$; then $10t \equiv 5 \pmod{15}$, so $t \equiv 2 \pmod 3$. So $x \equiv 23 \pmod{30}$.
3. $\gcd(6, 4) = 2$ does not divide $2 - 1$: $x$ would be odd and even. No solution.
:::

::: solution exr:zn-square-roots-of-one
1. The roots satisfy $p^k \mid (x - 1)(x + 1)$. The two factors differ by 2, so the odd prime $p$ divides at most one of them, and $p^k$ divides that one. So $x \equiv 1$ or $x \equiv -1$, two different classes.
2. Modulo 2 the root is 1, and modulo 4 the roots are 1 and 3. Let $k \geq 3$. A root $x$ is odd, so $x - 1$ and $x + 1$ are even, and one of them is $2$ times an odd number. So $2^k$ divides the product exactly when $2^{k-1}$ divides the other factor, that is, when $x \equiv \pm 1 \pmod{2^{k-1}}$. This gives the four classes $1$, $-1$, $1 + 2^{k-1}$ and $-1 + 2^{k-1}$ modulo $2^k$.
3. By @prop:zn-root-count, $N(n) = 2^r c$, where $r$ is the number of odd primes that divide $n$. The factor $c$ is 1, 1, 2 or 4 when the exponent of 2 in $n$ is 0, 1, 2 or at least 3. For example $N(60) = 2^2 \cdot 2 = 8$, as in @fig:zn-root-counts.
:::

::: solution exr:zn-wilson-13
$10! \equiv -1 \equiv 10 \pmod{11}$ by Wilson's theorem. Modulo 13, the pairs of @fig:zn-wilson-pairs have product 1, so $12! \equiv 1 \cdot 12 \equiv 12 \equiv -1$. Then $11! \cdot 12 \equiv -1$, and $12 \equiv -1$, so $11! \equiv 1 \pmod{13}$.
:::

::: solution exr:zn-half-factorial
In $(p - 1)! = \prod_{k=1}^{h} k (p - k)$, each $p - k \equiv -k$. So $-1 \equiv (p - 1)! \equiv (-1)^h (h!)^2$, and $(h!)^2 \equiv (-1)^{h+1} = (-1)^{(p+1)/2}$. For $p \equiv 1 \pmod 4$, $(p + 1)/2$ is odd, so $x = h!$ satisfies $x^2 \equiv -1$. For $p = 13$, $6! = 720 \equiv 5$, and indeed $25 = 26 - 1$.
:::

::: solution exr:zn-many-roots
1. The roots are 0, 1, 3 and 4: $3^2 = 9 \equiv 3$ and $4^2 = 16 \equiv 4$. Modulo 6, $x(x - 1) \equiv 0$ can hold with both factors nonzero, since 6 has zero divisors.
2. $2x^2 + 2x = 2x(x + 1)$ is a multiple of 4 for every $x$, since $x(x + 1)$ is even. Its degree modulo 4 is 2. Lagrange's theorem needs a prime modulus, and 4 is not prime.
:::

::: solution exr:zn-idempotents
Modulo 10: 0, 1, 5, 6. Modulo 12: 0, 1, 4, 9. Modulo 30: 0, 1, 6, 10, 15, 16, 21, 25. Modulo a prime power $p^k$, $p^k \mid e(e - 1)$ and $p$ divides at most one of the coprime factors $e$ and $e - 1$, so $e \equiv 0$ or $1$. These are two roots of $x^2 - x$ modulo each of the $r$ prime powers, so $2^r$ roots modulo $n$ by @prop:zn-root-count.
:::

::: solution exr:zn-power-chain
1. $23 = (10111)_2$: 4 squarings and 3 multiplications, 7 products. $1000 = (1111101000)_2$: 9 squarings and 5 multiplications.
2. $x^2$, $x^3 = x^2 x$, $x^5 = x^3 x^2$, $x^{10}$, $x^{20}$ and $x^{23} = x^{20} x^3$.
3. $\varphi(100) = 40$ and $2002 = 40 \cdot 50 + 2$, so $3^{2002} \equiv 3^2 = 9$. Repeated squaring on $2002 = (11111010010)_2$ makes 10 squarings and 6 multiplications and gives 9 again.
:::

::: solution exr:zn-hensel-singular
Modulo 3, $x^3 \equiv x$ by Fermat's theorem, so the only root is 1. Modulo 9, the cubes of 1, 4, 7 are $1, 64, 343$, all $\equiv 1$, and the other classes do not reduce to 1 modulo 3. So the roots are 1, 4 and 7. Modulo 27, $f(1) = 0$ is a multiple of 27, but $f(4) = 63$ and $f(7) = 342$ are not. So the roots are 1, 10 and 19, the lifts of 1. The derivative $3x^2$ is $\equiv 0 \pmod 3$, so the root 1 is not simple, and the classes $a + 3^j t$ are all roots or none.
:::

::: hint exr:zn-wolstenholme
Pair $k$ with $p - k$: $\frac{1}{k} + \frac{1}{p-k} = \frac{p}{k(p - k)}$. So the sum is $p$ times $S = \sum_{k=1}^{(p-1)/2} \frac{1}{k(p - k)}$, and it is enough to show that $p$ divides the numerator of $S$. Modulo $p$, $k(p - k) \equiv -k^2$, so $S \equiv -\frac{1}{2} \sum_{k=1}^{p-1} k^{-2}$. As $k$ runs through the units, so does $k^{-1}$, and $\sum_{k=1}^{p-1} k^2 = (p - 1)p(2p - 1)/6 \equiv 0$ when $p \geq 5$.
:::

::: solution exr:zn-product-of-units
Pair each unit with its inverse. A unit that is not its own inverse sits in a pair with product 1. A unit that is its own inverse is a root of $x^2 \equiv 1$, and each root is a unit. So the product of all units is the product of the roots. Modulo 15 the roots are 1, 4, 11 and 14, with product $616 \equiv 1$. Modulo 18 they are 1 and 17, with product $17 \equiv -1$.
:::

::: hint exr:zn-gauss-product
For $n \geq 3$, a root $x$ of $x^2 \equiv 1$ is never $\equiv -x$, so the roots fall into pairs $\{x, -x\}$ with $x \cdot (-x) = -x^2 \equiv -1$. So the product is $(-1)^{N(n)/2}$. By @exr:zn-square-roots-of-one, $N(n) = 2$ exactly for $n = 4$, $p^k$ and $2p^k$, and otherwise $N(n)$ is a multiple of 4.
:::

::: hint exr:zn-wilson-history
Replace $x$ with $-x$ in @prop:zn-fermat-factor. For odd $p$, $p - 1$ is even, so $(x + 1) \cdots (x + p - 1) \equiv x^{p-1} - 1$ coefficient by coefficient. The coefficient of $x^{p-1-j}$ on the left is $e_j$, so $e_j \equiv 0$ for $1 \leq j \leq p - 2$. Lagrange reached the same congruences in another way, by comparing the coefficients of $(x + 1) P(x + 1)$ and $(x + p) P(x)$ for $P(x) = (x + 1) \cdots (x + p - 1)$ [@weil1984]. Then put $x = 1$: $P(1) = p!$ is a multiple of $p$, so $1 + e_1 + \dots + e_{p-1} \equiv 0$ and $(p - 1)! = e_{p-1} \equiv -1$.
:::

::: solution exr:zn-roots-compute
For each prime power $p^k \leq 200$, count the $x$ with $x^2 \equiv a$ for each $a$ by a loop over $x$. For $n = p_1^{k_1} \cdots p_r^{k_r}$, the count for $a$ is the product of the counts for $a \bmod p_i^{k_i}$, which agrees with a direct loop over all $x$ modulo $n$. The congruence $x^2 \equiv 1$ has the most roots, 16, for $n = 120 = 8 \cdot 3 \cdot 5$ and $n = 168 = 8 \cdot 3 \cdot 7$. The most roots of any $x^2 \equiv a$ are 20, for $n = 200$ and $a = 25$: four roots of $x^2 \equiv 1 \pmod 8$ times the five roots $0, 5, 10, 15, 20$ of $x^2 \equiv 0 \pmod{25}$.
:::
