---
title: Solutions
---

## Check yourself

::: answer chk:ufd-divisibility
1. The associates are $2 - i$, $i(2 - i) = 1 + 2i$, $-2 + i$ and $-1 - 2i$. The one in the quadrant is $1 + 2i$.
2. Yes: $(3 + 5i)/(1 + i) = (3 + 5i)(1 - i)/2 = 4 + i$. No: $N(2 + i) = 5$ does not divide $N(3 + 5i) = 34$.
3. The associates are $c(2x^2 - 4)$ for $c \in \mathbb{Q}$, $c \neq 0$. The monic one is $x^2 - 2$.
4. $1 - i = -i(1 + i)$, and $-i$ is a unit, so the two elements are associates and generate the same ideal (@prop:ufd-associates-ideal).
:::

::: answer chk:ufd-irreducible
1. $5 = (2 + i)(2 - i)$ with two nonunits, so $5$ is not irreducible. $N(1 + 2i) = 5$ is prime, so $1 + 2i$ is irreducible: a factorization would need a factor of norm 1, which is a unit.
2. The map $a + b\sqrt{-5} \mapsto a \bmod 5$ is a ring homomorphism onto $\mathbb{Z}/5$, since $(\sqrt{-5})^2 = -5 \equiv 0$. Its kernel is $(\sqrt{-5})$: if $a = 5c$, then $a + b\sqrt{-5} = \sqrt{-5}\,(b - c\sqrt{-5})$. So the quotient is the field $\mathbb{Z}/5$, the ideal is prime, and $\sqrt{-5}$ is prime, hence irreducible (@prop:ufd-prime-irreducible).
3. If $x = fg$, the degrees give a constant factor $c$, and $c$ divides the coefficient $1$, so $c = \pm 1$ is a unit. So $x$ is irreducible. But $2x = 2 \cdot x$ with two nonunits, since $2$ is not a unit of $\mathbb{Z}[x]$.
4. $a^2 + 5b^2 = 9$ gives $\pm 3$ and $\pm 2 \pm \sqrt{-5}$. Only $\pm 3$ are associates of $3$, since the units are $\pm 1$. So $9 = (2 + \sqrt{-5})(2 - \sqrt{-5})$.
:::

::: answer chk:ufd-euclidean
1. $(7 + 5i)(2 - 3i)/13 = (29 - 11i)/13$, which rounds to $q = 2 - i$. Then $r = 7 + 5i - (2 - i)(2 + 3i) = 7 + 5i - (7 + 4i) = i$, with $N(r) = 1 \leq 13/2$.
2. $5 = 2(3 + i) + (-1 - 2i)$, and $3 + i = (-1 + i)(-1 - 2i)$. So the gcd is $-1 - 2i$, or $1 + 2i$ in the first quadrant.
3. No. $1 = 0 \cdot 2 + 1 = 1 \cdot 2 + (-1)$, and both remainders have norm $1 \leq 4/2$.
4. Divide $1$ by $b$: $1 = qb + r$ with $r = 0$ or $\delta(r) < \delta(b)$. The second case is impossible, since $\delta(b)$ is least. So $qb = 1$.
:::

::: answer chk:ufd-pid
1. $(4, 6) = (2)$, since $2 = 6 - 4$. Since $x^2 - 1 = (x - 1)(x + 1)$ and $x^2 - 3x + 2 = (x - 1)(x - 2)$, the gcd is $x - 1$, and the ideal is $(x - 1)$.
2. By the answer to @chk:ufd-euclidean, the gcd of $5$ and $3 + i$ is $1 + 2i$, so the ideal is $(1 + 2i)$.
3. $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$ is a field with 9 elements (@ex:rquo-two-steps). $\mathbb{Z}[i]/(5)$ is not a field, since $(2 + i)(2 - i) = 0$ there with two nonzero factors.
4. A field $F$ has only the ideals $0 = (0)$ and $F = (1)$, and both are principal. Every nonzero element is a unit, so no element is irreducible.
:::

::: answer chk:ufd-ufd
1. $-360 = (-1) \cdot 2^3 \cdot 3^2 \cdot 5$.
2. Over $\mathbb{Q}$ and over $\mathbb{R}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, since $x^2 + 1$ has no real root. Over $\mathbb{C}$, $x^4 - 1 = (x - 1)(x + 1)(x - i)(x + i)$.
3. $72 = 2^3 \cdot 3^2$ has five prime factors, so a chain has at most five steps: $(72) \subset (36) \subset (18) \subset (9) \subset (3) \subset (1)$.
4. $x^3 - x = x(x - 1)(x + 1)$ and $x^3 + x^2 = x^2(x + 1)$. The least exponents give $\gcd = x(x + 1) = x^2 + x$.
:::

::: answer chk:ufd-gaussian
1. $5 = (2 + i)(2 - i)$, $7$ is a Gaussian prime since $7 \equiv 3 \pmod 4$, and $13 = (3 + 2i)(3 - 2i)$.
2. $N(4 + i) = 17$ is prime, so $4 + i$ is a Gaussian prime. $6 = -i (1 + i)^2 \cdot 3$ is not.
3. $N(3 + 4i) = 25$, and $(2 + i)^2 = 3 + 4i$.
4. $29 = 5^2 + 2^2$, and the primes above $29$ are $5 + 2i$ and $5 - 2i$.
:::

::: answer chk:ufd-failure
1. Send $a + b\sqrt{-5}$ to $a - b \bmod 3$. This is a ring homomorphism onto $\mathbb{F}_3$, since $(-1)^2 = 1 \equiv -5 \pmod 3$. It sends $3$ and $1 + \sqrt{-5}$ to $0$, so its kernel contains $Q$. It does not send $1$ to $0$, so $1 \notin Q$.
2. $-2\omega = -2 \cdot \tfrac{-1 + \sqrt{-3}}{2} = 1 - \sqrt{-3}$.
3. $a^2 + 3b^2 = 1$ forces $b = 0$ and $a = \pm 1$. So the units are $\pm 1$.
4. $x^8 = x^2 \cdot x^2 \cdot x^2 \cdot x^2 = x^2 \cdot x^3 \cdot x^3$. The first product has four factors and the second has three.
:::

## Exercises

::: solution exr:ufd-associates-zi
1. The associates of $3 + 2i$ are $3 + 2i$, $-2 + 3i$, $-3 - 2i$, $2 - 3i$. The associates of $4 - i$ are $4 - i$, $1 + 4i$, $-4 + i$, $-1 - 4i$.
2. None of them. The associates of $3 + i$ are $3 + i$, $-1 + 3i$, $-3 - i$, $1 - 3i$. The four given numbers are the associates of the conjugate $3 - i$.
3. $-(-5 - 2i) = 5 + 2i$.
:::

::: solution exr:ufd-3-prime-zi
By @ex:rquo-two-steps, $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$, and this is a field, since $x^2 + 1$ has no root in $\mathbb{F}_3$. So $(3)$ is a prime ideal, and $3$ is prime. The number $5$ is not prime: it divides $(2 + i)(2 - i) = 5$, but it divides neither factor, since $(2 \pm i)/5 \notin \mathbb{Z}[i]$.
:::

::: solution exr:ufd-gcd-algorithm
$(4 + 7i)(2 + i)/5 = (1 + 18i)/5$ rounds to $4i$, and $4 + 7i = 4i(2 - i) + (-i)$. Then $2 - i = (1 + 2i)(-i) + 0$. So the gcd is $-i$, a unit, and in normal form it is $1$. From the first step, $-i = (4 + 7i) - 4i(2 - i)$. Multiply by $i$: $1 = i(4 + 7i) + 4(2 - i)$. So $s = i$ and $t = 4$, which is the output of `ExtGCD`.
:::

::: solution exr:ufd-sqrt-minus-two
1. Write $a/b = x + y\sqrt{-2}$ with $x, y \in \mathbb{Q}$. Let $m$ and $k$ be integers with $|x - m| \leq \tfrac12$ and $|y - k| \leq \tfrac12$, and $q = m + k\sqrt{-2}$. Then $N(a/b - q) \leq \tfrac14 + 2 \cdot \tfrac14 = \tfrac34$, and $r = a - qb$ has $N(r) = N(b) N(a/b - q) \leq \tfrac34 N(b)$.
2. $3 = (1 + \sqrt{-2})(1 - \sqrt{-2})$ and $11 = (3 + \sqrt{-2})(3 - \sqrt{-2})$, with factors of prime norm $3$ and $11$, which are irreducible (@exr:ufd-norm-prime). Also $2 = -(\sqrt{-2})^2$, so $6 = -(\sqrt{-2})^2 (1 + \sqrt{-2})(1 - \sqrt{-2})$.
3. $a^2 + 2b^2 = 1$ forces $b = 0$ and $a = \pm 1$. Since $-(1 - \sqrt{-2}) \neq 1 + \sqrt{-2}$, the two factors of $3$ are not associates.
:::

::: solution exr:ufd-3-sqrt-minus-five
1. A factorization of $3$ into nonunits would have two factors of norm $3$, but $a^2 + 5b^2 = 3$ has no solution. So $3$ is irreducible. It divides $9 = (2 + \sqrt{-5})(2 - \sqrt{-5})$ but neither factor, since $\tfrac23 \notin \mathbb{Z}$. So $3$ is not prime.
2. The map $a + b\sqrt{-5} \mapsto a + b \bmod 2$ is a ring homomorphism onto $\mathbb{F}_2$, since $1^2 = 1 \equiv -5 \pmod 2$. Its kernel $K$ is the set $a \equiv b \pmod 2$, and it contains $2$ and $1 + \sqrt{-5}$, so $P \subseteq K$. Conversely, if $a \equiv b$, then $a + b\sqrt{-5} = b(1 + \sqrt{-5}) + (a - b)$ with $a - b$ even, so it lies in $P$. In the same way $Q$ is the kernel of $a + b\sqrt{-5} \mapsto a - b \bmod 3$, and $Q' = \{a \equiv -b \pmod 3\}$ is the kernel of $a + b\sqrt{-5} \mapsto a + b \bmod 3$. The quotients are $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_3$.
3. $QQ'$ is generated by $9$, $3(1 - \sqrt{-5})$, $3(1 + \sqrt{-5})$ and $(1 + \sqrt{-5})(1 - \sqrt{-5}) = 6$. All are multiples of $3$, and $3 = 9 - 6 \in QQ'$. So $QQ' = (3)$. Next, $PQ$ is generated by $6$, $2(1 + \sqrt{-5})$, $3(1 + \sqrt{-5})$ and $(1 + \sqrt{-5})^2$. All are multiples of $1 + \sqrt{-5}$, and $1 + \sqrt{-5} = 3(1 + \sqrt{-5}) - 2(1 + \sqrt{-5}) \in PQ$. Last, $PQ'$ is generated by $6$, $2(1 - \sqrt{-5})$, $3(1 + \sqrt{-5}) = (1 - \sqrt{-5})(-2 + \sqrt{-5})$ and $6$. It also contains $3(1 - \sqrt{-5})$, since $1 - \sqrt{-5} \in P$ and $3 \in Q'$. So $1 - \sqrt{-5} = 3(1 - \sqrt{-5}) - 2(1 - \sqrt{-5}) \in PQ'$, and $PQ' = (1 - \sqrt{-5})$.
:::

::: solution exr:ufd-associate-of-prime
1. Since $u$ is a unit, $up$ is nonzero and not a unit exactly when $p$ is. If $up = ab$, then $p = (u^{-1}a)b$, so $u^{-1}a$ or $b$ is a unit, and then $a$ or $b$ is a unit. If $p$ is prime and $up \mid ab$, then $p \mid ab$, so $p \mid a$, say $a = pc$. Then $a = (up)(u^{-1}c)$, so $up \mid a$.
2. Let $p = ac$. Then $p \mid ac$, so $p \mid a$ or $p \mid c$. If $p \mid a$, then $(a) \subseteq (p)$, so $(a) = (p)$. If $c = pd$, then $p = apd$, and cancellation gives $1 = ad$. Then $a$ is a unit and $(a) = R$. So $p$ is irreducible: if $p = ac$ and $a$ is not a unit, then $(a) = (p)$, so $a = pv$, and $p = pvc$ gives $vc = 1$.
:::

::: solution exr:ufd-pid-prime-maximal
Let $I \neq 0$ be a prime ideal. Since $R$ is a PID, $I = (p)$ with $p \neq 0$. Then $p$ is prime (@prop:ufd-prime-ideal), so it is irreducible (@prop:ufd-prime-irreducible), and $(p)$ is maximal (@prop:ufd-pid-irreducible-maximal). In $\mathbb{Z}[x]$ the ideal $(x)$ is prime and not maximal, since $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$ is a domain and not a field.
:::

::: solution exr:ufd-lcm
1. $d \mid a$ and $d \mid b$, since $\min(e_j, f_j) \leq e_j, f_j$. Let $c$ be a common divisor, and factor it. Each irreducible factor of $c$ divides $a$, so it is prime and an associate of some $p_j$. So $c = w \prod p_j^{g_j}$, and since $c$ times a factor of $a/c$ is a factorization of $a$, uniqueness gives $g_j \leq e_j$. In the same way $g_j \leq f_j$. So $g_j \leq \min(e_j, f_j)$, and $c \mid d$.
2. The same argument with the factorization of a common multiple $c$ gives $g_j \geq \max(e_j, f_j)$, so $m \mid c$. And $m$ is a common multiple.
3. $\min(e, f) + \max(e, f) = e + f$, so $dm = \prod p_j^{e_j + f_j} = (uv)^{-1} ab$.
:::

::: solution exr:ufd-norm-prime
1. Let $N(\alpha) = p$. Then $\alpha \neq 0$, and $\alpha$ is not a unit, since units have norm 1 (@prop:idom-units-norm). If $\alpha = \beta\gamma$, then $N(\beta)N(\gamma) = p$, so one factor has norm 1 and is a unit.
2. The element $3$ of $\mathbb{Z}[i]$ is irreducible (@thm:ufd-gaussian-primes), and $N(3) = 9$.
3. A factorization into nonunits would have a factor of norm $2$ or $3$, and $a^2 + 5b^2$ takes neither value.
:::

::: solution exr:ufd-factor-length
1. A nonzero nonunit has norm at least 2, and $a^2 + 5b^2 \neq 2, 3$.
2. If $a$ is irreducible, we are done. Otherwise $a = bc$ with nonunits, and $N(b), N(c) < N(a)$, since both are at least 4. By induction $b$ and $c$ are products of irreducibles, and so is $a$. A product of $n$ irreducibles has norm at least $4^n$, so $n \leq \log_4 N(a)$.
3. $N(6) = 36 < 4^3$, so a factorization of $6$ has two factors, of norms $4$ and $9$ or $6$ and $6$. The elements of norm 4 are $\pm 2$, those of norm 6 are $\pm 1 \pm \sqrt{-5}$, and those of norm 9 are $\pm 3$ and $\pm 2 \pm \sqrt{-5}$. So the factorizations are $2 \cdot 3$ and $(1 + \sqrt{-5})(1 - \sqrt{-5})$. For $9$, $N(9) = 81$, and the only way to write $81$ as a product of norms at least 4 is $9 \cdot 9$. So the factorizations are $3 \cdot 3$ and $(2 + \sqrt{-5})(2 - \sqrt{-5})$.
:::

::: solution exr:ufd-gaussian-primes-quotient
1. The kernel contains $p = \pi\bar\pi$, and it is not $\mathbb{Z}$, since $1 \notin (\pi)$. So it is $p\mathbb{Z}$. Let $\pi = a + bi$. If $p \mid b$, then $p \mid a$ too, since $p \mid a^2 + b^2$, and then $p^2 \mid N(\pi) = p$, which is false. So $b$ has an inverse $b'$ modulo $p$. In the quotient $bi \equiv -a$, so $i \equiv -ab'$, and every class $x + yi$ is the class of the integer $x - yab'$. So the map is onto, and $\mathbb{Z}[i]/(\pi) \cong \mathbb{F}_p$.
2. By @prop:ufd-gaussian-mod-p the quotient is $\mathbb{F}_q[x]/(x^2 + 1)$. By @lem:ufd-minus-one-square, $x^2 + 1$ has no root in $\mathbb{F}_q$, so it is irreducible, and the quotient is a field. Its elements are the $q^2$ classes $a + b\alpha$.
3. By @thm:ufd-gaussian-primes, $\pi$ is an associate of an element of prime norm or of a prime $q \equiv 3 \pmod 4$. Associates generate the same ideal, and their norms are equal.
:::

::: solution exr:ufd-zx-not-pid
1. The divisors of $2$ in $\mathbb{Z}[x]$ are $\pm 1$ and $\pm 2$, and $\pm 2$ do not divide $x$. So the common divisors are the units, and $1$ is a gcd. But $2s + xt$ has the even constant term $2s(0)$, so it is never $1$.
2. $x$ is irreducible by the answer to @chk:ufd-irreducible. The quotient $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$ is a domain and not a field, so $(x)$ is prime and not maximal.
3. By degrees, the divisors of $x$ are the nonzero constants and their products with $x$, and $x \nmid y$. So the common divisors of $x$ and $y$ are units, and $\gcd(x, y) = 1$. If $(x, y) = (d)$, then $d$ divides $x$ and $y$, so $d$ is a unit, and $(x, y)$ is the whole ring. But every element of $(x, y)$ has constant term $0$.
:::

::: solution exr:ufd-semigroup-ring
1. A unit of $R$ is a unit of $\mathbb{Z}[x]$, so it is $\pm 1$. In $\mathbb{Z}[x]$ the divisors of $x^n$ are $\pm x^k$ with $0 \leq k \leq n$. In $R$ the exponent $1$ is missing. So $x^2 = fg$ in $R$ forces $f = \pm 1$ or $g = \pm 1$, and $x^3 = fg$ forces the exponents $0$ and $3$, since $3 = 2 + 1$ would need $x$.
2. By part 1 these are factorizations into irreducibles, with three and two factors.
3. The divisors of $x^n$ in $R$ are $\pm x^k$ with $k \neq 1$ and $n - k \neq 1$. So the common divisors of $x^5$ and $x^6$ are $\pm x^k$ with $k \in \{0, 2, 3\}$. A gcd would be one of these, divisible by both $x^2$ and $x^3$. But $x^3 \nmid x^2$, $x^2 \nmid x^3$ in $R$, and $x^2$, $x^3$ do not divide $1$. So there is no gcd.
:::

::: solution exr:ufd-eisenstein-integers
1. Since $\omega^2 = -1 - \omega$, the product $(a + b\omega)(c + d\omega) = (ac - bd) + (ad + bc - bd)\omega$ lies in $R$. Also $\bar\omega = \omega^2 \in R$, $\omega + \bar\omega = -1$ and $\omega\bar\omega = 1$, so $(a + b\omega)(a + b\bar\omega) = a^2 - ab + b^2$. A unit has norm 1, and $4N = (2a - b)^2 + 3b^2 = 4$ gives $(a, b) = (\pm 1, 0)$, $\pm(0, 1)$ or $\pm(1, 1)$. These are $\pm 1$, $\pm\omega$ and $\pm(1 + \omega) = \mp\omega^2$.
2. The points of $R$ are the vertices of a tiling of the plane by equilateral triangles of side 1. A point of a triangle is at distance at most $1/\sqrt 3 < 1$ from a vertex. So for $b \neq 0$ there is $q \in R$ with $|a/b - q| < 1$, and $r = a - qb$ has $N(r) = N(b)\,|a/b - q|^2 < N(b)$.
3. $(1 - \omega)^2 = 1 - 2\omega + \omega^2 = -3\omega$, so $-\omega^2 (1 - \omega)^2 = 3\omega^3 = 3$. A factor of $2$ would have norm 2, and $(2a - b)^2 + 3b^2 = 8$ has no solution, so $2$ is irreducible, and prime since $R$ is a PID. Last, $(3 + \omega)(3 + \omega^2) = 9 + 3(\omega + \omega^2) + 1 = 7$.
:::

::: solution exr:ufd-sum-two-squares-n
1. $a^2 + b^2 = N(a + bi)$.
2. The norms of the Gaussian primes are $2$, the primes $p \equiv 1 \pmod 4$, and the squares $q^2$ of the primes $q \equiv 3 \pmod 4$. If $n = N(\alpha)$, factor $\alpha$; the norm is multiplicative, so each $q$ divides $n$ to an even power. Conversely, if $n = 2^a \prod p^{b} \prod q^{2c}$, write $p = \pi_p \bar\pi_p$. Then $n = N\bigl((1 + i)^a \prod \pi_p^{b} \prod q^{c}\bigr)$.
3. $65 = (2 + i)(2 - i)(3 + 2i)(3 - 2i)$. The products $(2 + i)(3 + 2i) = 4 + 7i$ and $(2 + i)(3 - 2i) = 8 - i$ give $65 = 4^2 + 7^2 = 8^2 + 1^2$. The other choices give the conjugates and associates of these two.
:::

::: solution exr:ufd-kummer
1. By the solution of @exr:ufd-3-sqrt-minus-five, the three tests describe the kernels $P$, $Q$ and $Q'$ of ring maps onto fields. So each is a prime ideal, and the tests are prime.
2. Such a $\gamma$ would give $(\gamma) = P$, but $P$ is not principal (@sec:ufd-failure).
3. $P^2 = (2)$ and $P^3 = 2P$, which does not contain $2$, since $1 \notin P$. For $Q$, $Q^2 = (2 - \sqrt{-5})$ by part 4. The exponents are: for $2$, $(2, 0, 0)$; for $3$, $(0, 1, 1)$; for $1 + \sqrt{-5}$, $(1, 1, 0)$; for $1 - \sqrt{-5}$, $(1, 0, 1)$, in the order $\mathfrak p$, $\mathfrak q$, $\mathfrak q'$. For example, $1 + \sqrt{-5} \notin Q^2$, since $(1 + \sqrt{-5})/(2 - \sqrt{-5}) = (-3 + 3\sqrt{-5})/9 \notin R$. Both $2 \cdot 3$ and $(1 + \sqrt{-5})(1 - \sqrt{-5})$ give the exponents $(2, 1, 1)$, so both are $\mathfrak p^2 \mathfrak q \mathfrak q'$.
4. $P^2 = (2)$ by @ex:ufd-ideal-factorization. $Q^2$ is generated by $9$, $3(1 + \sqrt{-5})$ and $(1 + \sqrt{-5})^2 = -4 + 2\sqrt{-5}$. These are $(2 - \sqrt{-5})$ times $2 + \sqrt{-5}$, $-1 + \sqrt{-5}$ and $-2$. Conversely $2 - \sqrt{-5} = 9 - 3(1 + \sqrt{-5}) + (1 + \sqrt{-5})^2$. So $Q^2 = (2 - \sqrt{-5})$, and by conjugation $Q'^2 = (2 + \sqrt{-5})$.
:::

::: solution exr:ufd-motzkin
1. $\theta$ is a root of $x^2 - x + 5$, so $\theta + \bar\theta = 1$, $\theta\bar\theta = 5$ and $N(\alpha) = \alpha\bar\alpha$ is multiplicative. Since $4N(a + b\theta) = (2a + b)^2 + 19b^2$, the values $4$, $8$ and $12$ force $b = 0$, and then $4a^2 = 4$, $8$ or $12$. So the units are $\pm 1$, and no element has norm 2 or 3.
2. Divide $a$ by $u$: $a = qu + r$ with $r = 0$ or $\delta(r) < \delta(u)$. In the second case $r$ is not a nonzero nonunit, by the choice of $u$, so $r$ is a unit, $\pm 1$.
3. So $R/(u)$ has at most the classes $0$, $1$ and $-1$, and $1 \neq 0$ there. The class of $2$ is one of the three. It is not $1$, so it is $0$, and $u \mid 2$, or it is $-1$, and $u \mid 3$. By part 1, $2$ and $3$ are irreducible, since a proper factor would have norm 2 or 3. So $u \sim 2$ or $u \sim 3$.
4. $R = \mathbb{Z} \oplus \mathbb{Z}\theta$, and $(2) = 2\mathbb{Z} \oplus 2\mathbb{Z}\theta$. So $R/(2)$ has the 4 classes $a + b\theta$ with $a, b \in \{0, 1\}$. In the same way $R/(3)$ has 9 elements. Both have more than 3 elements, against part 3. So no Euclidean function exists.
:::

::: solution exr:ufd-factor-compute
1. `FactorInt` gives
   - $2025 + 1000i = -(1 + 2i)^2 (2 + i)^2 (81 + 40i)$, with $N(81 + 40i) = 8161$;
   - $10^6 + i = -i\,(3 + 8i)(11 + 4i)(9999 + 100i)$, from $10^{12} + 1 = 73 \cdot 137 \cdot 99990001$;
   - $12345 + 6789i = -i\,(1 + i) \cdot 3 \cdot (926 + 3189i)$, with $N(926 + 3189i) = 11027197$.

   In each case `Product` gives back the number.
2. The counts are $167$, $1232$, $9601$ and $78438$. The values of $x / \ln x$ are about $145$, $1086$, $8686$ and $72382$. The ratio falls from $1.15$ to $1.08$. As for the primes of $\mathbb{Z}$, it tends to 1, but slowly.
3. There are 39175 such primes, and the check passes for all of them. On one core of our test machine it took about one second.
:::
