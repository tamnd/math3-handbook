---
title: Solutions
---

## Check yourself

::: answer chk:qres-squares
1. Modulo 11: 1, 3, 4, 5, 9. Modulo 19: 1, 4, 5, 6, 7, 9, 11, 16, 17.
2. The residues are the even powers of 3, so 9 and 13 are residues, and 3 and 10 are nonresidues.
3. $10 = 2 \cdot 5$ is a residue times a nonresidue, so it is a nonresidue. $25 = 5^2$ is a residue.
:::

::: answer chk:qres-euler
1. $2^3 = 8 \equiv 1$, $3^3 = 27 \equiv -1$ and $6^3 = 216 \equiv -1$ modulo 7. So $\left(\frac{6}{7}\right) = -1 = 1 \cdot (-1)$.
2. $\left(\frac{10}{13}\right) = (-1)(-1) = 1$. Indeed $6^2 = 36 \equiv 10$.
3. $\left(\frac{50}{13}\right) = \left(\frac{2}{13}\right)\left(\frac{5}{13}\right)^2 = -1$. $\left(\frac{-36}{17}\right) = \left(\frac{-1}{17}\right) = (-1)^8 = 1$.
:::

::: answer chk:qres-minus-one-two
1. $-1$ is a square modulo 37 and 73, the primes $\equiv 1 \pmod 4$. 2 is a square modulo 73 and 79, the primes $\equiv \pm 1 \pmod 8$.
2. The values are 3, 6, 9, 1, 4. Two of them, 6 and 9, exceed $11/2$, so $\mu = 2$ and $\left(\frac{3}{11}\right) = 1$. Indeed $5^2 = 25 \equiv 3$.
3. $8! = 40320 \equiv 13 \pmod{17}$, and $13^2 = 169 \equiv -1$.
:::

::: answer chk:qres-roots
1. $23 \equiv 3 \pmod 4$, so $x = 3^{6} = 729 \equiv 16$. Indeed $16^2 = 256 \equiv 3$. The other root is 7.
2. $16 = 2^4 \cdot 1$, so $s = 4$ and $q = 1$. At most $s - 1 = 3$ rounds.
3. If $z$ is a residue, then $c = z^q$ has $c^{2^{s-1}} = z^{(p-1)/2} \equiv 1$, so the order of $c$ is less than $2^s$. Its powers cannot cancel an error $t$ of order $2^{s-1}$.
:::

::: answer chk:qres-mod-n
1. $D = 9 - 4 = 5 \equiv 4^2$, so there are two solutions: $2x + 3 \equiv \pm 4$ gives $x \equiv 6$ and $x \equiv 2$.
2. 17 and 25, which are $\equiv 1 \pmod 8$. 21 is not.
3. $120 = 8 \cdot 3 \cdot 5$, so there are $4 \cdot 2 \cdot 2 = 16$.
:::

::: answer chk:qres-sums
1. The terms for $x = 0, \dots, 6$ are $1, 1, -1, -1, -1, -1, 1$, with sum $-1$.
2. $11 \equiv 3 \pmod 4$, so there are $11 + 1 = 12$ solutions.
3. $n_{23} = 5$, since 2, 3 and 4 are residues, and $5 < \sqrt{23} + 1 \approx 5.8$. $n_{41} = 3$, far below $\sqrt{41} + 1 \approx 7.4$.
:::

## Exercises

::: solution exr:qres-list
Modulo 11: 1, 3, 4, 5, 9. Modulo 19: 1, 4, 5, 6, 7, 9, 11, 16, 17. Modulo 23: 1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18. The lists have 5, 9 and 11 members. $-1$ is $10$, $18$ and $22$, and none of them is in its list, since all three primes are $\equiv 3 \pmod 4$.
:::

::: solution exr:qres-euler-compute
$3^8 \equiv -1 \pmod{17}$, $5^9 \equiv 1 \pmod{19}$, $6^{11} \equiv 1 \pmod{23}$ and $(-2)^6 = 64 \equiv -1 \pmod{13}$. So the symbols are $-1$, $1$, $1$ and $-1$.
:::

::: solution exr:qres-solve-11
$x = 5^3 = 125 \equiv 4$, and $4^2 = 16 \equiv 5$. The roots are 4 and 7. Since $7^5 \equiv -1 \pmod{11}$, 7 is a nonresidue.
:::

::: solution exr:qres-gauss-count
For $a = 3$ the values $3, 6, 9, 12, 2, 5$ have two above $6.5$, so $\mu = 2$ and $\left(\frac{3}{13}\right) = 1$. For $a = 7$ the values $7, 1, 8, 2, 9, 3$ have three above $6.5$, so $\mu = 3$ and $\left(\frac{7}{13}\right) = -1$.
:::

::: solution exr:qres-three-table
The primes are 11, 13, 23, 37 and 47, all $\equiv \pm 1 \pmod{12}$. The primes 5, 7, 17, 19, 29, 31, 41 and 43 are $\equiv \pm 5 \pmod{12}$ and give $-1$.
:::

::: solution exr:qres-8k7
$P = p_1 \cdots p_r$ is odd, so $P^2 \equiv 1$ and $N \equiv 7 \pmod 8$. If $q \mid N$, then $q$ is odd and $P^2 \equiv 2 \pmod q$, so $q \equiv \pm 1 \pmod 8$ by @thm:qres-supplements. If all $q \equiv 1 \pmod 8$, then $N \equiv 1$, which is false. A prime $q \equiv 7$ that divides $N$ is not a $p_i$, since then $q \mid 2$. Start with $p_1 = 7$ and repeat.
:::

::: solution exr:qres-product
Let $g$ be a primitive root. The residues are $g^{2j}$ for $0 \leq j < (p - 1)/2$, with product $g^{m}$, $m = (p - 1)(p - 3)/4$. Since $g^{(p-1)/2} \equiv -1$, this is $(-1)^{(p-3)/2} = (-1)^{(p+1)/2}$. By Wilson's theorem the product of the nonresidues is $-1/(-1)^{(p+1)/2} = (-1)^{(p-1)/2}$. For $p = 7$: $1 \cdot 2 \cdot 4 \equiv 1$ and $3 \cdot 5 \cdot 6 \equiv -1$. For $p = 13$: $1 \cdot 3 \cdot 4 \cdot 9 \cdot 10 \cdot 12 \equiv -1$ and $2 \cdot 5 \cdot 6 \cdot 7 \cdot 8 \cdot 11 \equiv 1$.
:::

::: solution exr:qres-lift-7
Modulo 7: $x \equiv \pm 3$. Put $x = 3 + 7t$: $9 + 42t \equiv 2 \pmod{49}$ gives $1 + 6t \equiv 0 \pmod 7$, so $t = 1$ and $x = 10$. Put $x = 10 + 49u$: $100 + 980u \equiv 2 \pmod{343}$ gives $2 + 20u \equiv 0 \pmod 7$, so $u = 2$ and $x = 108$. The roots are $\pm 10$ modulo 49 and $108$, $235$ modulo 343.
:::

::: solution exr:qres-quadratic-congruence
$D = 9 - 32 = -23 \equiv 3 \equiv 4^2 \pmod{13}$. Then $4x + 3 \equiv \pm 4$, so $x \equiv 1/4 \equiv 10$ or $x \equiv -7/4 \equiv 8$. For $x^2 \equiv 49 \pmod{120}$: $49 \equiv 1 \pmod 8$ gives 4 roots, and 49 is a residue modulo 3 and 5, so there are $4 \cdot 2 \cdot 2 = 16$.
:::

::: solution exr:qres-three-by-gauss
For $1 \leq k \leq (p - 1)/2$ we have $3k < 3p/2$. If $3k > p$, the remainder $3k - p$ is below $p/2$. So $\mu$ counts the $k$ with $p/2 < 3k < p$, that is $p/6 < k < p/3$, and there are $\lfloor p/3 \rfloor - \lfloor p/6 \rfloor$ of them. With $p = 12m + r$, $\mu \equiv \lfloor r/3 \rfloor - \lfloor r/6 \rfloor \pmod 2$. This is 0, 1, 1, 2 for $r = 1, 5, 7, 11$.
:::

::: solution exr:qres-minus-three
1. If $x$ has order 3, then $x^3 - 1 = (x - 1)(x^2 + x + 1) \equiv 0$ and $x \not\equiv 1$, so $(2x + 1)^2 \equiv -3$. If $y^2 \equiv -3$, put $x = (y - 1)/2$; then $x^2 + x + 1 \equiv 0$, and $x \not\equiv 1$ since $p \neq 3$.
2. A unit of order 3 exists exactly when $3 \mid p - 1$ (@prop:ord-count-of-order-d), that is, when $p \equiv 1 \pmod 6$.
3. Let $p_i \equiv 1 \pmod 6$. $N$ is odd and not divisible by 3, and each prime $q \mid N$ has $\left(\frac{-3}{q}\right) = 1$, so $q \equiv 1 \pmod 6$. No $p_i$ divides $N$.
:::

::: solution exr:qres-consecutive
For $1 \leq a \leq p - 2$, the product $\frac14\bigl(1 + \left(\frac{a}{p}\right)\bigr)\bigl(1 + \left(\frac{a+1}{p}\right)\bigr)$ is 1 when both are residues and 0 otherwise. Expand and sum. $\sum_{a=1}^{p-2} \left(\frac{a}{p}\right) = -\left(\frac{-1}{p}\right)$ and $\sum_{a=1}^{p-2} \left(\frac{a+1}{p}\right) = -1$. Since $4a(a + 1) = (2a + 1)^2 - 1$, @prop:qres-quadratic-sum gives $\sum_{a=0}^{p-1} \left(\frac{a(a+1)}{p}\right) = -1$, and the terms $a = 0$ and $a = p - 1$ are 0. The count is $\bigl(p - 2 - \left(\frac{-1}{p}\right) - 1 - 1\bigr)/4$.
:::

::: solution exr:qres-five-mod-eight
$\bigl(a^{(p-1)/4}\bigr)^2 = a^{(p-1)/2} \equiv 1$, so $a^{(p-1)/4} \equiv \pm 1$. If $+1$: $x^2 = a^{(p+3)/4} = a \cdot a^{(p-1)/4} \equiv a$. If $-1$: $x^2 = 4a^2 (4a)^{(p-5)/4} = a (4a)^{(p-1)/4} = a \cdot 2^{(p-1)/2} a^{(p-1)/4} \equiv a (-1)(-1)$. For $a = 10$, $p = 13$: $10^3 \equiv -1$, so $x = 20 \cdot 40 \equiv 7$, and $7^2 = 49 \equiv 10$.
:::

::: solution exr:qres-mod-n-count
By @prop:qres-mod-n-count with $d = 1$, the number is $N_2 \cdot 2^r$, where $r$ is the number of odd primes of $n$. It is 2 exactly when $N_2 = 1$ and $r = 1$ ($n = p^k$ or $2p^k$) or $N_2 = 2$ and $r = 0$ ($n = 4$). These are the moduli greater than 2 with a primitive root: a cyclic group of even order has exactly two elements with $x^2 = 1$.
:::

::: solution exr:qres-gauss-two
1. If $x^2 \equiv 2$, so is $(p - x)^2$, and one of $x$, $p - x$ is odd. Then $x \geq 3$, and $0 < x^2 - 2 < p^2$.
2. $x$ is odd, so $pm = x^2 - 2 \equiv 7 \pmod 8$. With $p \equiv 3$ this gives $m \equiv 5$, and with $p \equiv 5$ it gives $m \equiv 3$. A product of primes $\equiv \pm 1 \pmod 8$ is $\equiv \pm 1$, so $m$ has a prime factor $q \equiv \pm 3$, and $q \leq m < p$.
3. $q \mid x^2 - 2$, so 2 is a residue modulo $q$, and $q$ is a smaller prime of the excluded kind.
:::

::: solution exr:qres-burgess
1. Such a number is a product of primes below $n_p$, which are residues, so it is a residue by @prop:qres-multiplicative.
2. There are 15343 of them, counting 1. That is about 8.4% of the 183395 residues, so most residues have a prime factor above 41.
3. Every $n \leq x < p$ without a prime factor in $(x^{1/u}, x]$ is a residue, so the nonresidues up to $x$ number about $x \ln u$ at most. The sum is at least $x - 2x \ln u$. Take $x = p^{1/2} (\ln p)^2$: then $(1 - 2\ln u) x > \sqrt p \ln p$ for large $p$, which contradicts the inequality. So $n_p \leq x^{1/u}$, and $u$ close to $\sqrt e$ gives any exponent above $1/(2\sqrt e)$.
:::

::: solution exr:qres-least-nonresidue-compute
The largest value is $n_p = 43$ at $p = 366791$. The records, written $n_p$ at $p$, are 2 at 3, 3 at 7, 5 at 23, 7 at 71, 11 at 311 and 13 at 479. They go on with 17 at 1559, 19 at 5711, 23 at 10559, 29 at 18191, 31 at 31391 and 43 at 366791. Of the 78497 odd primes, 39276 have $n_p = 2$, a fraction of about 0.5003. The mean of $n_p$ is about 3.65. For $p = 366791$, $\sqrt p + 1 \approx 606.6$ and $2 (\ln p)^2 \approx 328$, both far above 43.
:::
