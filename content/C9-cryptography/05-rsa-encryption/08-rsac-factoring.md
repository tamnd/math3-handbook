---
title: How hard is factoring?
---

Every attack in this chapter so far used a mistake: a small exponent, a missing padding, a leaked $d$. Without a mistake, the best known attack on RSA is to factor $N$. This section shows the main idea of the modern methods on a small number and states their cost. It gives the sizes of the numbers that have been factored, and ends with the reduction that a quantum computer would use.

## Squares from smooth numbers

@sec:rsac-assumption and @sec:rsac-rabin used one fact many times: if $X^2 \equiv Y^2 \pmod N$ and $X \not\equiv \pm Y$, then $\gcd(X - Y, N)$ is a proper divisor of $N$. The sieves make such a pair from many small pieces. A number is $B$-smooth if all its prime factors are at most $B$. For $x$ a little above $\sqrt N$, the number $Q(x) = x^2 - N$ is small, about $2(x - \sqrt N)\sqrt N$, and small numbers are often smooth. Each smooth value is a relation $x^2 \equiv Q(x) \pmod N$ with a known factorization on the right.

Write the exponents of a relation over the primes $p_1, \ldots, p_k$ up to $B$ as a vector modulo 2. If the vectors of some relations add to zero modulo 2, the product of their values $Q(x)$ has even exponents, so it is a square $Y^2$. With $X$ the product of their $x$,
$$ X^2 = \prod x^2 \equiv \prod Q(x) = Y^2 \pmod N . $$ {#eq:rsac-sieve-square}
Such a set exists as soon as there are $k + 1$ relations, since $k + 1$ vectors in $\mathbb{F}_2^k$ are linearly dependent, and Gaussian elimination finds it.

Only primes $p$ with $p = 2$ or $(N/p) = 1$ can divide a value $Q(x)$, since $p \mid x^2 - N$ makes $N$ a square modulo $p$. They form the factor base. For such an odd $p$, the congruence $x^2 \equiv N \pmod p$ has two roots, and $p \mid Q(x)$ exactly when $x$ is congruent to one of them. So the multiples of $p$ among the values sit in two arithmetic progressions with difference $p$, and the algorithm visits only those. This is the sieve.

::: algorithm alg:rsac-quadratic-sieve (The quadratic sieve)
1. input: an odd composite $N$ that is not a prime power, a bound $B$ and a length $z$
2. $s := \lfloor \sqrt N \rfloor$; for $x = s + 1, \ldots, s + z$ put $v[x] := x^2 - N$
3. factor base: the primes $p \le B$ with $p = 2$ or $(N/p) = 1$
4. for each $p$ in the factor base and each root $t$ of $x^2 \equiv N \pmod p$:
5. $\quad$ for each $x \equiv t \pmod p$ in the range: divide $v[x]$ by $p$ as often as possible, and record the exponent
6. relations: the $x$ with $v[x] = 1$, with their vectors of exponents modulo 2
7. find by Gaussian elimination over $\mathbb{F}_2$ a nonempty set $S$ of relations whose vectors add to zero
8. $X := \prod_{x \in S} x \bmod N$ and $Y := \sqrt{\prod_{x \in S} Q(x)} \bmod N$
9. if $X \not\equiv \pm Y \pmod N$: return $\gcd(X - Y, N)$; else try another set $S$, or a larger $z$
:::

Every return is right, by the fact above. The rest is not proved. No theorem says that the range holds enough relations, or that a set $S$ gives $X \not\equiv \pm Y$. In practice each set gives a factor about half of the time, and the algorithm works as expected [@shoup2008, Section 15.4.2]. The **quadratic sieve** is @alg:rsac-quadratic-sieve: factoring by smooth values of $x^2 - N$ near $\sqrt N$, found with a sieve and combined by linear algebra modulo 2. Pomerance introduced it [@shoup2008, Section 15.5], and his own account of the sieves is [@pomerance1996].

::: example ex:rsac-sieve (The sieve on 1005799)
Take $N = 1005799$, $B = 11$ and $s = 1002$. For each of $p = 3, 5, 7, 11$ the symbol $(N/p)$ is 1, so the factor base is $\{2, 3, 5, 7, 11\}$. The values for $x = 1003, \ldots, 1022$ hold three smooth numbers:
$$ Q(1003) = 210 = 2 \cdot 3 \cdot 5 \cdot 7, \quad Q(1006) = 6237 = 3^4 \cdot 7 \cdot 11, \quad Q(1007) = 8250 = 2 \cdot 3 \cdot 5^3 \cdot 11 . $$ {#eq:rsac-sieve-relations}
Their vectors modulo 2 over $(2, 3, 5, 7, 11)$ are $(1,1,1,1,0)$, $(0,0,0,1,1)$ and $(1,1,1,0,1)$, and they add to zero. The product is $2^2 \cdot 3^6 \cdot 5^4 \cdot 7^2 \cdot 11^2 = 103950^2$. So $Y = 103950$ and $X = 1003 \cdot 1006 \cdot 1007 \bmod N = 224136$. Then $\gcd(X - Y, N) = \gcd(120186, N) = 607$ and $N = 607 \cdot 1657$. A value such as $Q(1013) = 20370 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 97$ is not a relation, because of the prime 97. @fig:rsac-sieve shows the values and the exponents.
:::

::: figure fig:rsac-sieve {fig=c9-rsac-sieve width=0.9}
Left: the values $Q(x) = x^2 - 1005799$ for $x = 1003, \ldots, 1022$, on a logarithmic scale. The three values that are 11-smooth, at 1003, 1006 and 1007, are marked. Right: their exponents over the factor base $2, 3, 5, 7, 11$, with the odd entries shaded. Each column has an even number of shaded entries, so the product of the three values is a square.
:::

## The cost

Let $L(N) = \exp\left(\sqrt{\ln N \, \ln \ln N}\right)$. With the bound $B = L(N)^{1/2}$ and a method for sparse linear algebra, the heuristic running time of the quadratic sieve is $L(N)^{1 + o(1)}$ [@shoup2008, Section 15.4.2]. This grows faster than every power of $\ln N$ and slower than every power of $N$. The number field sieve does the same work in rings of algebraic integers, and its heuristic time is
$$ \exp\left( (c + o(1)) (\ln N)^{1/3} (\ln \ln N)^{2/3} \right) $$ {#eq:rsac-nfs-cost}
for a constant $c$ below 2 [@boneh1999]. Shoup's book of 2008 gives $c = 1.902$ for a variant due to Coppersmith and calls the number field sieve the asymptotically fastest known method [@shoup2008, Section 15.5]. All the reports of factored numbers of more than 700 bits below used it.

The list gives the RSA challenge numbers that we use as data points. These are the reports known to us at the date of writing, 26 December 2026.

- RSA-129, of 426 bits, was factored in April 1994 [@atkins1995].
- RSA-768, of 768 bits, was factored on 12 December 2009 [@kleinjung2010].
- RSA-240, of 795 bits, was factored in November 2019, and RSA-250, of 829 bits, in February 2020 [@boudot2020]. RSA-250 is the last of these numbers with a refereed paper.
- RSA-260, of 862 bits, was reported on 9 September 2026 by Eric Lu (web page, not refereed) [@lu2026rsa]. The page says that a new implementation of the general number field sieve for GPUs was used.
- RSA-896, of 896 bits, was reported in September 2026 by Stephen Weis (web page, not refereed) [@weis2026rsa]. The page dates the factorization 19 September 2026 and says that the work used the general number field sieve of CADO-NFS, moved to GPUs.

For the last two, a program checked for this book that the published factors multiply to the number and pass 30 rounds of the test of Miller and Rabin (@alg:prt-miller-rabin). The numbers came from one public list of the challenge numbers, and no second list was checked. @fig:rsac-records shows the list against the years. Advice on key sizes does not rest on these reports but on the standards: the signature standard FIPS 186-5 asks for RSA moduli of at least 2048 bits [@fips1865].

::: figure fig:rsac-records {fig=c9-rsac-records width=0.9}
The bit lengths of the RSA challenge numbers in the list above against the year of their factorization. The filled points have a refereed paper. The open points, RSA-260 and RSA-896, are reports on web pages. The dashed line is the smallest modulus that FIPS 186-5 allows, 2048 bits. The program reads a table that names a source for each point.
:::

## Orders give factors

Shor's quantum algorithm does not sieve. It finds the order of a unit, and a classical argument turns the order into a factor. The argument is the one of @thm:rsac-factor-from-d, with the order in place of $ed - 1$.

::: proposition prop:rsac-order-factoring (A factor from an order)
Let $N$ be odd with at least two distinct prime factors. Let $a$ be a uniform unit modulo $N$, and let $r$ be its order (@def:ord-order). With probability at least $1/2$, the order $r$ is even and $a^{r/2} \not\equiv -1 \pmod N$. In that case $\gcd(a^{r/2} - 1, N)$ is a proper divisor of $N$.
:::

::: proof
Let $y = a^{r/2}$. Then $y^2 = a^r \equiv 1$, and $y \not\equiv 1$ since $r$ is the order. So $N$ divides $(y - 1)(y + 1)$. If $\gcd(y - 1, N) = N$, then $y \equiv 1$, and if it is 1, then $N \mid y + 1$ and $y \equiv -1$. Both are excluded, so the gcd is a proper divisor.

For the probability, write $N = \prod_{i=1}^k p_i^{e_i}$ with $k \ge 2$, and let $a_i = a \bmod p_i^{e_i}$. By @thm:zn-crt-map the $a_i$ are independent uniform units. Let $r_i$ be the order of $a_i$ and $v_i$ the exponent of 2 in $r_i$. Then $r = \operatorname{lcm}(r_1, \ldots, r_k)$, so the exponent of 2 in $r$ is $v = \max_i v_i$. The group of units modulo $p_i^{e_i}$ is cyclic by @prop:ord-lift-prime-power, so $-1$ is its only element of order 2.

We show that $a$ fails exactly when all the $v_i$ are equal. If they are all 0, then $r$ is odd. If they are all equal to $v \ge 1$, then $r/r_i$ is odd, and $a_i^{r/2} = (a_i^{r_i/2})^{r/r_i}$. Here $a_i^{r_i/2}$ has order 2, so it is $-1$, and an odd power of $-1$ is $-1$. So $a^{r/2} \equiv -1$ modulo each $p_i^{e_i}$, and modulo $N$. If the $v_i$ are not all equal, then $v \ge 1$ and $r$ is even. Some $j$ has $v_j < v$, so $r_j$ divides $r/2$ and $a^{r/2} \equiv 1 \pmod{p_j^{e_j}}$. Then $a^{r/2} \not\equiv -1 \pmod N$.

Fix $a_2, \ldots, a_k$. The group of units modulo $p_1^{e_1}$ is cyclic of order $2^s t$ with $t$ odd and $s \ge 1$, with a generator $g$. The power $g^i$ has order $2^s t/\gcd(i, 2^s t)$, so its order has 2-exponent $s$ exactly when $i$ is odd. So half of the units have $v_1 = s$ and half have $v_1 < s$, and $v_1$ takes each value with probability at most $1/2$. So $\Pr[v_1 = v_2] \le 1/2$, and $a$ fails with probability at most $1/2$.
:::

With $k$ distinct prime factors the bound becomes $1 - 2^{1-k}$ (@exr:rsac-order-bound).

::: algorithm alg:rsac-order-factoring (Factoring with an order)
1. input: an odd $N$ with at least two distinct prime factors
2. repeat:
3. $\quad$ draw $a \leftarrow \{2, \ldots, N - 2\}$; if $g := \gcd(a, N) > 1$: return $g$
4. $\quad$ $r :=$ the order of $a$ modulo $N$
5. $\quad$ if $r$ is even and $y := a^{r/2} \bmod N$ is not $N - 1$: return $\gcd(y - 1, N)$
:::

Step 3 leaves out $a = \pm 1$, which always fail, so each round succeeds with probability at least $1/2$ by @prop:rsac-order-factoring. Step 4 is the hard part. Done classically by computing $a, a^2, a^3, \ldots$, it can take about $N$ products. Shor showed that a quantum computer finds the order of a unit modulo $N$ in time polynomial in $\log N$ [@shor1997]. With @alg:rsac-order-factoring, such a computer factors $N$ in polynomial time. For this reason NIST published in August 2024 the standard FIPS 203, a key encapsulation mechanism whose security rests on problems about lattices and not on factoring [@fips203].

::: example ex:rsac-order-factoring (The order of 2 modulo the running modulus)
For $N = 1032247 = 1019 \cdot 1013$ and $a = 2$, the order of 2 is $1018 = 2 \cdot 509$ modulo 1019 and $92 = 2^2 \cdot 23$ modulo 1013. The 2-exponents 1 and 2 differ, so $a = 2$ is good. Its order modulo $N$ is $\operatorname{lcm}(1018, 92) = 46828 = 2^2 \cdot 23 \cdot 509$, and $y = 2^{23414} \bmod N = 687826$, which is $(1, -1)$ in the coordinates modulo $1019$ and $1013$. So $\gcd(y - 1, N) = 1019$ and $\gcd(y + 1, N) = 1013$. The order was found by search, which is fast only for a toy modulus (@exr:rsac-order-compute).
:::

::: pitfall pit:rsac-order-classical (The reduction moves the difficulty)
@prop:rsac-order-factoring does not make factoring easy on a classical computer. It moves all the work into step 4, and the search in step 4 can take about $N$ products, far more than the sieves need. Only a fast method for step 4, such as the quantum algorithm, changes this.
:::

::: check chk:rsac-factoring
1. In @ex:rsac-sieve, why is the prime 13 left out of the factor base?
2. Which of the three relations of @ex:rsac-sieve has the vector $(0, 0, 0, 1, 1)$, and why is the exponent of 3 even there?
3. For $N = 1032247$, would a unit $a$ with order $1018$ modulo 1019 and order $253 = 11 \cdot 23$ modulo 1013 be good?
:::
